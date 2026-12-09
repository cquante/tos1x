#!/usr/bin/env python3
"""
Score the functions of DRI object files against a target listing,
without linking.

usage: objscore.py target.s lo hi file.o [file.o ...]
       lo/hi: address range (hex) of the target listing to search in

For each text symbol of an object file, the instruction sequence up to the
next symbol is compared with the best matching place in the target
(mnemonics + register operands, addresses masked). Prints per function
the similarity (0..1) and per file the weighted average.
"""
import sys,os,struct,re,difflib,collections
import capstone
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
def norm(s):
    s=re.sub(r'\$[0-9a-fA-F]+','A',s); s=re.sub(r'\s+',' ',s.strip()); return s
tgt=[]
# OBJSCORE=s: compare mnemonic and instruction length (finer)
SIZES='s' in os.environ.get('OBJSCORE','')
pat=re.compile(r'^\[([0-9a-f]{8})\]\s+((?:[0-9a-f]{4}\s)+)\s*(.*)$',re.I)
lo,hi=int(sys.argv[2],16),int(sys.argv[3],16)
for l in open(sys.argv[1],errors='replace'):
    m=pat.match(l)
    if not m: continue
    a=int(m.group(1),16)
    if lo<=a<hi:
        ins=m.group(3).split(';')[0].strip().lower()
        mn=ins.split(' ')[0].split('.')[0]
        if SIZES: mn+='/%d'%(len(m.group(2).split())*2)
        tgt.append(mn)
K=4
idx=collections.defaultdict(list)
for i in range(len(tgt)-K): idx[tuple(tgt[i:i+K])].append(i)
md=capstone.Cs(capstone.CS_ARCH_M68K,capstone.CS_MODE_BIG_ENDIAN|capstone.CS_MODE_M68K_000)
# Line-F opcodes are not valid 68000 instructions: do not stop there
md.skipdata=True
md.skipdata_setup=('dc',None,None)
def objfuncs(path):
    d=open(path,'rb').read()
    tlen,dlen,blen,slen=struct.unpack('>4L',d[2:18]); text=d[28:28+tlen]
    p=28+tlen+dlen; end=p+slen; syms=[]
    while p+14<=end:
        name=d[p:p+8].rstrip(b'\0').decode('latin1'); typ,val=struct.unpack('>HL',d[p+8:p+14]); p+=14
        if typ&0x0048==0x0048: name+=d[p:p+14].rstrip(b'\0').decode('latin1'); p+=14
        if typ&0x0200 and typ&0x2000: syms.append((val,name))
    syms=sorted(set(syms)); res=[]
    for k,(v,n) in enumerate(syms):
        e=syms[k+1][0] if k+1<len(syms) else tlen
        ins=[]
        for x in md.disasm(text[v:e],v):
            ins.append(x.mnemonic.split('.')[0]+('/%d'%x.size if SIZES else ''))
        res.append((n,ins))
    return res
tot=0; good=0.0
for path in sys.argv[4:]:
    try: fs=objfuncs(path)
    except Exception as e: print(path,'error',e); continue
    ftot=0; fgood=0.0; lines=[]
    for n,ins in fs:
        if len(ins)<3: continue
        best=0.0
        cands=collections.Counter()
        for j in range(0,max(1,len(ins)-K),max(1,len(ins)//16)):
            for i in idx.get(tuple(ins[j:j+K]),[]): cands[i-j]+=1
        # offsets hit by most windows first (frequent patterns like Line-F calls would flood the list)
        for c,_ in cands.most_common(200):
            if c<0: continue
            seg=tgt[c:c+len(ins)+8]
            r=difflib.SequenceMatcher(None,ins,seg,autojunk=False).ratio()
            best=max(best,r)
        ftot+=len(ins); fgood+=best*len(ins); lines.append((n,len(ins),best))
    print('%-28s %5.1f%%  (%d insn)'%(os.path.basename(path),100*fgood/max(1,ftot),ftot))
    if '-v' in os.environ.get('OBJSCORE',''):
        for n,l,b in lines: print('    %-24s %4d %5.2f'%(n,l,b))
