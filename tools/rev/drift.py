#!/usr/bin/env python3
"""
Find where the code of a build drifts away from the target.

Walks the text symbols of the build in address order and prints every
place where the difference "target address - build address" changes.

usage: drift.py built.img target.map [max]
"""
import sys,struct,collections
img=open(sys.argv[1],'rb').read()
tlen,dlen,blen,slen=struct.unpack('>4L',img[2:18])
syms=[]; p=36+tlen+dlen; end=p+slen
while p+14<=end:
    name=img[p:p+8].rstrip(b'\0').decode('latin1'); typ,val=struct.unpack('>HL',img[p+8:p+14]); p+=14
    if typ&0x0048==0x0048: name+=img[p:p+14].rstrip(b'\0').decode('latin1'); p+=14
    if typ&0x0200: syms.append((val,name))
tm=collections.defaultdict(list)
for l in open(sys.argv[2]):
    a,n,s=l.split(); tm[n[:8]].append(int(a,16))
mx=int(sys.argv[3]) if len(sys.argv)>3 else 40
bcount=collections.Counter(n[:8] for v,n in set(syms))
last=None; prev=None; out=0
for v,n in sorted(set(syms)):
    if bcount[n[:8]]>1: continue
    t=tm.get(n[:8])
    if not t or len(t)!=1: continue
    d=t[0]-v
    if d!=last:
        print('%-22s build %06x target %06x  delta %+5d   (previous ok: %s)'%(n,v&0xffffff,t[0]&0xffffff,d,prev)); out+=1
        if out>=mx: break
    last=d; prev=n
