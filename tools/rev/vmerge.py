#!/usr/bin/env python3
"""
Merge two versions of a source file into one with version conditionals.

usage: vmerge.py [-a] [-o VERSIONS] [-s MACRO=EXP] new.S old.S cond > merged.S

-a: remove apostrophes from all comments (e.g. when the result is itself
    included in a conditional)

new.S is used when <cond> is true (e.g. "TOSVERSION >= 0x104"), old.S
otherwise. old.S is first simplified for the versions it is used for
(-o, default 0x100,0x102): #if blocks that depend only on TOSVERSION
and evaluate the same for all these versions are resolved.

Lines are compared by their code part only (C-style comments and
whitespace ignored); for equal code the line of old.S is kept (its
comments are free of apostrophes, which the Alcyon preprocessor does
not like even in excluded parts). Lines that differ only in the
addressing macros ABSW/ABSW2/HWABS are merged into one line using
helper macros (defined at the top of the output). Other differing
regions are put into #if <cond> / #else / #endif, extended until both
sides have balanced preprocessor conditionals. Comments of new.S in
excluded regions get their apostrophes removed.
"""
import sys,re,difflib

def load(p):
    """returns the file as list of units: single lines, or whole
    multi-line comments (so that no #if is put inside a comment)"""
    b=open(p,'rb').read().decode('latin-1')
    crlf='\r\n' in b
    units=[]; cur=None
    for l in b.replace('\r\n','\n').split('\n'):
        if cur is not None:
            cur.append(l)
            if '*/' in l: units.append('\n'.join(cur)); cur=None
            continue
        code=re.sub(r'/\*.*?\*/','',l)
        if '/*' in code:
            cur=[l]; continue
        units.append(l)
    if cur is not None: units.append('\n'.join(cur))
    return units,crlf

def evalcond(expr,v):
    e=re.sub(r'/\*.*?\*/','',expr)
    if re.search(r'[A-Za-z_][A-Za-z_0-9]*',re.sub(r'TOSVERSION|0x[0-9a-fA-F]+','',e)): return None
    e=e.replace('TOSVERSION',str(v)).replace('&&',' and ').replace('||',' or ')
    e=re.sub(r'!(?!=)',' not ',e)
    try: return bool(eval(e))
    except Exception: return None

def simplify(L,versions,with_index=False):
    out=[]; idx=[]; stack=[]  # each: (mode) mode: None=keep, True/False=resolved branch active
    def active():
        return all(m[1] for m in stack if m[0] is not None)
    for n,l in enumerate(L):
        t=l.strip()
        m=re.match(r'#\s*if\s+(.*)$',t)
        if m and not t.startswith('#ifdef') and not t.startswith('#ifndef'):
            r=set(evalcond(m.group(1),v) for v in versions)
            if len(r)==1 and None not in r:
                stack.append([True,r.pop()]); continue
            stack.append([None,True])
        elif t.startswith('#ifdef') or t.startswith('#ifndef'):
            stack.append([None,True])
        elif re.match(r'#\s*else',t):
            if stack and stack[-1][0] is not None:
                stack[-1][1]=not stack[-1][1]; continue
        elif re.match(r'#\s*endif',t):
            if stack:
                s=stack.pop()
                if s[0] is not None: continue
        if active(): out.append(l); idx.append(n)
    return (out,idx) if with_index else out

def key(l):
    s=re.sub(r'/\*.*?\*/','',l,flags=re.S)
    s=s.split('/*')[0]
    if s.lstrip().startswith('*'): s=''
    return ' '.join(s.split())

ADR=r'\b(ABSW_OLDL|ABSW2|ABSW|HWABS|VECADR)\('
def akey(l): return re.sub(ADR,'ADR(',key(l))

COMBO={('ABSW','ABSW2'):'ABSW_OLDL',('ABSW2','ABSW'):'ABSW_NEWL',('ABSW','HWABS'):'HWABS',('ABSW','VECADR'):'VECADR'}
used=set()
def combine(a,b):
    ta=re.findall(ADR,key(a)); tb=re.findall(ADR,key(b))
    if len(ta)!=len(tb): return None
    names=[]
    for x,y in zip(ta,tb):
        if x==y: names.append(y)
        elif (x,y) in COMBO: names.append(COMBO[(x,y)]); used.add(COMBO[(x,y)])
        else: return None
    it=iter(names)
    code,sep,com=b.partition('/*')
    code=re.sub(ADR,lambda m:next(it)+'(',code)
    return code+sep+com

def balance(lines):
    d=0
    for l in lines:
        t=l.strip()
        if re.match(r'#\s*if',t): d+=1
        elif re.match(r'#\s*endif',t): d-=1
    return d

def noapos(lines):
    out=[]
    for l in lines:
        if "'" in l and '/*' in l:
            c,s,r=l.partition('/*'); l=c+s+r.replace("'",'')
        out.append(l)
    return out

def main():
    args=sys.argv[1:]; versions=[0x100,0x102]
    subst={}
    allnoapos=False
    while args[0] in ('-o','-s','-a'):
        if args[0]=='-a': allnoapos=True; args=args[1:]; continue
        if args[0]=='-o': versions=[int(x,16) for x in args[1].split(',')]
        else:
            m,e=args[1].split('='); subst[m]=e
        args=args[2:]
    A,crlf=load(args[0]); B,_=load(args[1]); cond=args[2]
    B=simplify(B,versions)
    # -s MACRO=EXP: replace uses (not definitions) of MACRO( in old.S
    for m,e in subst.items():
        B=[l if re.match(r'\s*#\s*(define|undef)',l) or l.strip().startswith('/*') else l.replace(m+'(',e+'(') for l in B]
        B=[l for l in B if not re.match(r'\s*#\s*define\s+'+m+r'\(',l)]
    # A as seen by the old versions, with the index of each line in A
    Ao,ix=simplify(A,versions,True)
    def span(k1,k2):
        lo=ix[k1-1]+1 if k1>0 else 0
        hi=ix[k2-1]+1 if k2>0 else 0
        if k2==len(ix): hi=len(A)
        return lo,hi
    ka=[akey(l) for l in Ao]; kb=[akey(l) for l in B]
    sm=difflib.SequenceMatcher(None,ka,kb,autojunk=False)
    ops=sm.get_opcodes()
    out=[]; i=0
    while i<len(ops):
        tag,a1,a2,b1,b2=ops[i]
        if tag=='equal':
            lo,hi=span(a1,a2)
            pairs=dict(zip(ix[a1:a2],B[b1:b2]))
            for n in range(lo,hi):
                x=A[n]
                if n in pairs:
                    y=pairs[n]
                    if key(x)!=key(y):
                        c=combine(x,y); x=c if c is not None else y
                out.append(x)
            i+=1; continue
        j=i
        lo,hi=span(a1,a2)
        while balance(A[lo:hi])!=0 or balance(B[b1:b2])!=0:
            j+=1
            if j>=len(ops): break
            a2=ops[j][2]; b2=ops[j][4]; lo,hi=span(a1,a2)
        i=j+1
        ca=A[lo:hi]; cb=B[b1:b2]
        if all(key(l)=='' for l in ca+cb):
            out+=ca+[l for l in cb if l not in ca]; continue
        if (not ca or all(key(l)=='' for l in ca)) and all(key(l)=='' or key(l).startswith('#') for l in cb) and any(re.match(r'#\s*define',key(l)) for l in cb):
            # only macro definitions: harmless for the new versions
            out+=ca+cb; continue
        if not ca or all(key(l)=='' for l in ca):
            out+=ca+['#if !(%s)'%cond]+cb+['#endif']
        elif not cb:
            out+=['#if %s'%cond]+ca+['#endif']
        else:
            out+=['#if %s'%cond]+ca+['#else']+cb+['#endif']
    # apostrophes in comments break the Alcyon preprocessor in excluded parts
    d=0; res=[]
    for l in out:
        t=l.strip()
        if re.match(r'#\s*if',t): d+=1
        elif re.match(r'#\s*endif',t): d-=1
        res.append(noapos([l])[0] if d>0 or allnoapos else l)
    out=res
    hdr=[]
    # ABSW_OLDL is defined in common/asmdefs.h
    defs={'ABSW_NEWL':('ABSW2','ABSW')}
    for n in sorted(used):
        if n in defs:
            hdr+=['/* %s: like %s for %s, %s otherwise */'%(n,defs[n][0],cond,defs[n][1]),
                  '#if %s'%cond,'#define %s(x) %s(x)'%(n,defs[n][0]),'#else','#define %s(x) %s(x)'%(n,defs[n][1]),'#endif']
    # insert helper macros after the last leading #include
    k=0
    for idx,l in enumerate(out[:40]):
        if l.startswith('#include'): k=idx+1
    out=out[:k]+hdr+out[k:]
    txt='\n'.join(out)
    if crlf: txt=txt.replace('\n','\r\n')
    sys.stdout.buffer.write(txt.encode('latin-1'))
main()
