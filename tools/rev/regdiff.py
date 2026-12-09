#!/usr/bin/env python3
"""
Show a disassembly diff of a region in build and target.

usage: regdiff.py built.img target.map target.img SYM_FROM SYM_TO [context]

The region starts at symbol SYM_FROM and ends at SYM_TO, both in the
build (symbol table) and in the target (map from match.py).
Absolute addresses are masked for the comparison but shown in the output.
"""
import sys,struct,re,difflib
import capstone
img=open(sys.argv[1],'rb').read(); tgtimg=open(sys.argv[3],'rb').read()
tlen,dlen,blen,slen=struct.unpack('>4L',img[2:18]); base=struct.unpack('>L',img[22:26])[0]
text=img[36:36+tlen+dlen]
syms={}
p=36+tlen+dlen; end=p+slen
while p+14<=end:
    name=img[p:p+8].rstrip(b'\0').decode('latin1'); typ,val=struct.unpack('>HL',img[p+8:p+14]); p+=14
    if typ&0x0048==0x0048: name+=img[p:p+14].rstrip(b'\0').decode('latin1'); p+=14
    if typ&0x0200: syms.setdefault(name,val)
rev={}
for n,v in syms.items(): rev.setdefault(v,n)
tm={}
for l in open(sys.argv[2]):
    a,n,s=l.split(); tm.setdefault(n[:8],int(a,16))
trev={}
for n,v in tm.items(): trev.setdefault(v,n)
f,t=sys.argv[4],sys.argv[5]; ctx=int(sys.argv[6]) if len(sys.argv)>6 else 3
ba,bb=syms[f],syms[t]; ta,tb=tm[f[:8]],tm[t[:8]]
md=capstone.Cs(capstone.CS_ARCH_M68K,capstone.CS_MODE_BIG_ENDIAN|capstone.CS_MODE_M68K_000)
def dis(buf,addr,labels):
    out=[]
    for i in md.disasm(buf,addr):
        lab=labels.get(i.address,'')
        out.append(('%06x %-10s %-8s %s'%(i.address&0xffffff,lab[:10],i.mnemonic,i.op_str),
                    re.sub(r'\$[0-9a-f]{4,8}','A',i.mnemonic+' '+i.op_str)))
    return out
B=dis(text[ba-base:bb-base],ba,rev); T=dis(tgtimg[ta-0xfc0000:tb-0xfc0000],ta,trev)
print('build  %06x-%06x (%d bytes)   target %06x-%06x (%d bytes)'%(ba&0xffffff,bb&0xffffff,bb-ba,ta&0xffffff,tb&0xffffff,tb-ta))
sm=difflib.SequenceMatcher(None,[x[1] for x in B],[x[1] for x in T],autojunk=False)
for g in sm.get_grouped_opcodes(ctx):
    print('@@')
    for op,i1,i2,j1,j2 in g:
        if op=='equal':
            for k in range(i1,i2): print('  '+B[k][0])
        else:
            for k in range(i1,i2): print('- '+B[k][0])
            for k in range(j1,j2): print('+ '+T[k][0])
