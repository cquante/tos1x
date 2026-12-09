#!/usr/bin/env python3
"""
Compare a built image (glue/tos1.img or tos2.img, DRI format with symbols)
function by function with the target listing.

usage: cmpfunc.py built.img target.s target.map target.img [-v]
"""
# compare built tos1.img (DRI prg w/ symbols, text at 0xfc0000) function-wise with 1.02 listing
import sys,struct,re,collections
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from norm import load
import capstone
img=open(sys.argv[1],'rb').read()
tlen,dlen,blen,slen=struct.unpack('>4L',img[2:18])
text=img[36:36+tlen+dlen]
syms={}
base0=struct.unpack('>L',img[22:26])[0]
p=36+tlen+dlen; end=p+slen
while p+14<=end:
    name=img[p:p+8].rstrip(b'\0').decode('latin1'); typ,val=struct.unpack('>HL',img[p+8:p+14]); p+=14
    if typ&0x0048==0x0048:  # extended name follows
        name+=img[p:p+14].rstrip(b'\0').decode('latin1'); p+=14
    if typ&0x0200:  # text symbol
        syms.setdefault(val,name)
base=struct.unpack('>L',img[22:26])[0]
md=capstone.Cs(capstone.CS_ARCH_M68K,capstone.CS_MODE_BIG_ENDIAN|capstone.CS_MODE_M68K_000)
def dis(buf,addr,n):
    out=[]
    for i in md.disasm(buf,addr):
        out.append(i.mnemonic.split('.')[0]); 
        if len(out)>=n: break
    return out
# target: mnemonic list per address from 1.02 listing
tgt=load(sys.argv[2]); tpos={a:i for i,(a,_) in enumerate(tgt)}
tm=[x[1].split(' ')[0].split('.')[0] for x in tgt]
ref={}
for l in open(sys.argv[3]):
    a,n,s=l.split(); ref[n[:8]]=int(a,16)
addrs=sorted(syms)
res=[]
for k,a in enumerate(addrs):
    n=syms[a]; nxt=addrs[k+1] if k+1<len(addrs) else base+tlen
    ln=nxt-a
    if n[:8] not in ref or ref[n[:8]] not in tpos: continue
    built=dis(text[a-base:nxt-base],a,10**6)
    ti=tpos[ref[n[:8]]]; orig=tm[ti:ti+len(built)]
    same=sum(x==y for x,y in zip(built,orig))
    res.append((a,n,ref[n[:8]],len(built),same))
tot=sum(r[3] for r in res); ok=sum(r[4] for r in res)
print('Funktionen verglichen: %d, Instruktionen gleich (Mnemonic-Ebene): %.1f%%'%(len(res),100*ok/max(1,tot)))
full=sum(1 for r in res if r[3]==r[4]); print('Funktionen komplett gleich: %d / %d'%(full,len(res)))
if len(sys.argv)>5:
    for r in res:
        if r[3]!=r[4]: print('%06x %-24s orig=%06x  %d/%d'%(r[0]&0xffffff,r[1],r[2]&0xffffff,r[4],r[3]))
# per component, by object of origin in built image (address ranges)
import bisect
comp=[('BIOS',0xfc0000),('escape..bdosmain..neu',0)]
img102=open(sys.argv[4],'rb').read()
b=text; n=min(len(b),len(img102))
first=None if base!=0xfc0000 else next((i for i in range(n) if b[i]!=img102[i]),None)
print('Bytes identisch ab ROM-Anfang bis: %s'%(hex(0xfc0000+first) if first is not None else 'Ende'))
print('Text-Laenge build %x / Original gemstart %x'%(tlen+dlen, 0xfd9b5c-0xfc0000))
