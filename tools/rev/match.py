#!/usr/bin/env python3
"""
Locate function symbols of reference builds in a target ROM listing.

usage: match.py target.s out.map [K] -- ref1.s ref1.map [ref2.s ref2.map ...]

Each listing is a disassembly in the format of listings/*.s.
Instructions are compared with absolute addresses masked, using a
window of K (default 10) instructions starting at the symbol.
Only unique hits are reported.
"""
import sys,os,collections
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from norm import load
args=sys.argv[1:]; sep=args.index('--')
tgtf,outf=args[0],args[1]; K=int(args[2]) if sep>2 else 10; refs=args[sep+1:]
tgt=load(tgtf); tidx=collections.defaultdict(list)
for i in range(len(tgt)-K): tidx[tuple(x[1] for x in tgt[i:i+K])].append(tgt[i][0])
res={}
for lst,mp in zip(refs[0::2],refs[1::2]):
    ref=load(lst); pos={a:i for i,(a,_) in enumerate(ref)}
    for l in open(mp):
        p=l.split()
        if len(p)<3 or p[1].lower()!='t': continue
        a=int(p[0],16); n=p[2]
        if a not in pos: continue
        hits=tidx.get(tuple(x[1] for x in ref[pos[a]:pos[a]+K]),[])
        if len(hits)==1: res.setdefault(n,{})[os.path.basename(lst)]=hits[0]
with open(outf,'w') as out:
    for n,v in sorted(res.items(),key=lambda kv: min(kv[1].values())):
        out.write('%08x %s %s\n'%(min(v.values()),n,'+'.join(sorted(v))))
print('located %d symbols'%len(res),file=sys.stderr)
