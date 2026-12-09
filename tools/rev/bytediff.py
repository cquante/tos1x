#!/usr/bin/env python3
"""
Byte level comparison of a region in build and target, instruction by
instruction. Shows instructions whose encoding differs (other than in
absolute/relative address operands, if -a is not given).

usage: bytediff.py built.img target.map target.img SYM_FROM SYM_TO [-a]
"""
import sys,struct,re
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
tm={}
for l in open(sys.argv[2]):
    a,n,s=l.split(); tm.setdefault(n[:8],int(a,16))
f,t=sys.argv[4],sys.argv[5]; alldiff='-a' in sys.argv
ba,bb=syms[f],syms[t]; ta,tb=tm[f[:8]],tm[t[:8]]
md=capstone.Cs(capstone.CS_ARCH_M68K,capstone.CS_MODE_BIG_ENDIAN|capstone.CS_MODE_M68K_000)
B=list(md.disasm(text[ba-base:bb-base],ba)); T=list(md.disasm(tgtimg[ta-0xfc0000:tb-0xfc0000],ta))
n=0
for x,y in zip(B,T):
    if x.mnemonic!=y.mnemonic:
        print('instruction mismatch at %06x / %06x: %s %s | %s %s'%(x.address&0xffffff,y.address&0xffffff,x.mnemonic,x.op_str,y.mnemonic,y.op_str)); break
    if x.size!=y.size or (alldiff and x.bytes!=y.bytes):
        print('%06x %-24s %-30s | %06x %-24s %s'%(x.address&0xffffff,x.bytes.hex(),x.mnemonic+' '+x.op_str,y.address&0xffffff,y.bytes.hex(),y.mnemonic+' '+y.op_str)); n+=1
print(n,'differences')
