#!/usr/bin/env python3
"""
Derive the RAM (bss) layout of a target ROM from a build.

For every function whose instruction sequence matches the target, the
absolute RAM addresses used by build and target are paired up. Result:
per bss symbol of the build its address in the target and the delta.

usage: rammap.py built.img target.s target.map target.img [maxram]
"""
import sys,os,struct,re,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from norm import load
import capstone
img=open(sys.argv[1],'rb').read(); tgtimg=open(sys.argv[4],'rb').read()
maxram=int(sys.argv[5],16) if len(sys.argv)>5 else 0x20000
tlen,dlen,blen,slen=struct.unpack('>4L',img[2:18]); base=struct.unpack('>L',img[22:26])[0]
text=img[36:36+tlen+dlen]
syms={}; bss={}
p=36+tlen+dlen; end=p+slen
while p+14<=end:
    name=img[p:p+8].rstrip(b'\0').decode('latin1'); typ,val=struct.unpack('>HL',img[p+8:p+14]); p+=14
    if typ&0x0048==0x0048: name+=img[p:p+14].rstrip(b'\0').decode('latin1'); p+=14
    if typ&0x0200: syms.setdefault(val,name)
    elif val<maxram and (typ&0x0100 or typ&0x0400==0 and typ&0x0200==0): bss.setdefault(val,name)
tgt=load(sys.argv[2]); tpos={a for a,_ in tgt}
ref={}
for l in open(sys.argv[3]):
    a,n,s=l.split(); ref[n[:8]]=int(a,16)
md=capstone.Cs(capstone.CS_ARCH_M68K,capstone.CS_MODE_BIG_ENDIAN|capstone.CS_MODE_M68K_000)
num=re.compile(r'\$([0-9a-f]+)(?:\.[wl])?(?![0-9a-f(])')
pairs=collections.Counter()
addrs=sorted(syms)
for k,a in enumerate(addrs):
    n=syms[a]; nxt=addrs[k+1] if k+1<len(addrs) else base+tlen
    ta=ref.get(n[:8])
    if ta is None: continue
    bi=list(md.disasm(text[a-base:nxt-base],a))
    ti=list(md.disasm(tgtimg[ta-0xfc0000:ta-0xfc0000+(nxt-a)+64],ta))[:len(bi)]
    if [x.mnemonic for x in bi]!=[x.mnemonic for x in ti]: continue
    for x,y in zip(bi,ti):
        bx=[int(v,16) for v in num.findall(x.op_str) if '(' not in v]
        by=[int(v,16) for v in num.findall(y.op_str)]
        if len(bx)!=len(by): continue
        for u,v in zip(bx,by):
            if 0x400<=u<maxram and 0x400<=v<maxram and '#' not in x.op_str.split('$')[0][-1:]:
                pairs[(u,v)]+=1
# per built address the most frequent target address
best={}
for (u,v),c in pairs.items():
    if u not in best or c>best[u][1]: best[u]=(v,c)
bs=sorted(bss)
import bisect
print('%-8s %-8s %-6s %s'%('build','target','delta','symbol'))
last=None
for u in sorted(best):
    v,c=best[u]; i=bisect.bisect_right(bs,u)-1
    s=bss[bs[i]] if i>=0 else '?'; off=u-bs[i] if i>=0 else 0
    d=v-u
    mark='  <-- delta changes' if last is not None and d!=last else ''
    print('%06x   %06x   %+5x  %s%s (%dx)%s'%(u,v,d,s,'+%x'%off if off else '',c,mark)); last=d
