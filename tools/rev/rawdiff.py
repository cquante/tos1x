#!/usr/bin/env python3
"""
Raw byte diff of a region (for data or when disassembly gets out of sync).

usage: rawdiff.py built.img target.img build_from build_to target_from target_to
       (addresses hex)
"""
import sys,difflib
img=open(sys.argv[1],'rb').read()[36:]; o=open(sys.argv[2],'rb').read()
b0,b1,t0,t1=[int(x,16)-0xfc0000 for x in sys.argv[3:7]]
a=img[b0:b1]; b=o[t0:t1]
sm=difflib.SequenceMatcher(None,a,b,autojunk=False)
for op,i1,i2,j1,j2 in sm.get_opcodes():
    if op!='equal' and (i2-i1>2 or j2-j1>2 or op!='replace'):
        print('%-7s build %06x-%06x %-40s | target %06x-%06x %s'%(op,0xfc0000+b0+i1,0xfc0000+b0+i2,a[i1:i2].hex()[:40],0xfc0000+t0+j1,0xfc0000+t0+j2,b[j1:j2].hex()[:40]))
