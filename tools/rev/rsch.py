#!/usr/bin/env python3
"""
Create a resource header (ORCS style #defines) for a GEM resource file
by transferring the names from the headers of other versions:
trees and their objects are aligned by object type and text,
free strings by text.

usage: rsch.py new.rsc out.h name ref1.rsc ref1.h [ref2.rsc ref2.h ...]
       (the first reference wins when several give a name)
"""
import sys, struct, re, difflib

TYPES = {20: 'BOX', 21: 'TEXT', 22: 'BOXTEXT', 23: 'IMAGE', 24: 'USERDEF',
         25: 'IBOX', 26: 'BUTTON', 27: 'BOXCHAR', 28: 'STRING', 29: 'FTEXT',
         30: 'FBOXTEXT', 31: 'ICON', 32: 'TITLE'}


def cstr(d, o):
    e = d.index(b'\0', o)
    return d[o:e].decode('latin-1')


def parse_rsc(path):
    d = open(path, 'rb').read()
    h = struct.unpack('>18H', d[:36])
    vrsn, o_obj, o_ted, o_ib, o_bb, o_frstr, o_str, o_im, o_frimg, o_tr, nobs, ntree, nted, nib, nbb, nstr, nimg, size = h
    objs = []
    for i in range(nobs):
        o = o_obj + 24 * i
        nx, hd, tl, ty, fl, st, spec, x, y, w, hh = struct.unpack('>hhhHHHLhhhh', d[o:o + 24])
        t = ty & 0xff
        txt = ''
        try:
            if t in (26, 28, 32):
                txt = cstr(d, spec)
            elif t in (21, 22, 29, 30):
                txt = cstr(d, struct.unpack('>L', d[spec:spec + 4])[0])
                if t in (29, 30):
                    # template is more distinctive for editable fields
                    txt += '|' + cstr(d, struct.unpack('>L', d[spec + 4:spec + 8])[0])
            elif t == 27:
                txt = chr(spec >> 24)
            elif t == 31:
                txt = cstr(d, struct.unpack('>L', d[spec + 8:spec + 12])[0])
        except (ValueError, struct.error):
            pass
        objs.append((t, txt, fl))
    trees = []
    starts = [struct.unpack('>L', d[o_tr + 4 * i:o_tr + 4 * i + 4])[0] for i in range(ntree)]
    for s in starts:
        first = (s - o_obj) // 24
        tree = []
        k = first
        while True:
            tree.append(objs[k])
            if objs[k][2] & 0x20:  # LASTOB
                break
            k += 1
        trees.append(tree)
    frstr = []
    for i in range(nstr):
        a = struct.unpack('>L', d[o_frstr + 4 * i:o_frstr + 4 * i + 4])[0]
        frstr.append(cstr(d, a))
    global counts
    counts = dict(NUM_FRSTR=nstr, NUM_UD=0, NUM_IMAGES=nimg, NUM_BB=nbb, NUM_FRIMG=0,
                  NUM_IB=nib, NUM_CIB=0, NUM_TI=nted, NUM_OBS=nobs, NUM_TREE=ntree)
    return trees, frstr


def parse_h(path):
    """returns treenames{idx:name}, objnames{treename:{idx:(name,comment)}}, strnames{idx:(name,comment)}"""
    trees = {}
    objs = {}
    strs = {}
    pat = re.compile(r'^#define\s+(\w+)\s+(\d+)\s*/\*\s*(.*?)\s*\*/')
    for l in open(path, encoding='latin-1'):
        m = pat.match(l)
        if not m:
            continue
        name, idx, com = m.group(1), int(m.group(2)), m.group(3)
        mt = re.match(r'(\w+) in tree (\w+)', com)
        if mt:
            objs.setdefault(mt.group(2), {})[idx] = (name, com)
        elif com in ('Alert string', 'Free string'):
            strs[idx] = (name, com)
        else:
            trees[idx] = (name, com)
    return trees, objs, strs


def sig(o):
    return '%d:%s' % (o[0], o[1])


def tree_score(a, b):
    return difflib.SequenceMatcher(None, [sig(x) for x in a], [sig(x) for x in b], autojunk=False).ratio()


new_rsc, out, rname = sys.argv[1:4]
refs = [(parse_rsc(sys.argv[i]), parse_h(sys.argv[i + 1])) for i in range(4, len(sys.argv), 2)]
ntrees, nstrs = parse_rsc(new_rsc)
newcounts = counts

treenames = {}
objnames = {}
used = set()
for ti, tree in enumerate(ntrees):
    for (rtrees, rstrs), (htrees, hobjs, hstrs) in refs:
        # best matching tree of this reference
        best = max(range(len(rtrees)), key=lambda k: (tree_score(tree, rtrees[k]), k == ti))
        sc = tree_score(tree, rtrees[best])
        if sc < 0.5 or best not in htrees:
            continue
        tname, tcom = htrees[best]
        if ti not in treenames and tname not in used:
            treenames[ti] = (tname, tcom)
            used.add(tname)
        if treenames.get(ti, (None,))[0] != tname:
            continue
        sm = difflib.SequenceMatcher(None, [sig(x) for x in tree], [sig(x) for x in rtrees[best]], autojunk=False)
        names = objnames.setdefault(ti, {})
        taken = set(n for n, c in names.values())
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            if tag == 'equal' or (tag == 'replace' and i2 - i1 == j2 - j1):
                for k in range(i2 - i1):
                    rn = hobjs.get(tname, {}).get(j1 + k)
                    if rn and (i1 + k) not in names and rn[0] not in taken:
                        # replaced objects must at least have the same type
                        if tag == 'equal' or tree[i1 + k][0] == rtrees[best][j1 + k][0]:
                            names[i1 + k] = (rn[0], '%s in tree %s' % (TYPES.get(tree[i1 + k][0], '?'), tname))
                            taken.add(rn[0])

strnames = {}
for (rtrees, rstrs), (htrees, hobjs, hstrs) in refs:
    sm = difflib.SequenceMatcher(None, nstrs, rstrs, autojunk=False)
    taken = set(n for n, c in strnames.values())
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal' or (tag == 'replace' and i2 - i1 == j2 - j1):
            for k in range(i2 - i1):
                rn = hstrs.get(j1 + k)
                if rn and (i1 + k) not in strnames and rn[0] not in taken:
                    strnames[i1 + k] = rn
                    taken.add(rn[0])

with open(out, 'w', encoding='latin-1') as f:
    f.write('/*\n * resource set indices for %s\n *\n * created by tools/rev/rsch.py from the headers of other versions\n */\n\n' % rname)
    f.write('#ifndef RSC_STATIC_FILE\n# define RSC_STATIC_FILE 0\n#endif\n#if !RSC_STATIC_FILE\n')
    for k, v in newcounts.items():
        f.write('#define %s %d\n' % (k, v))
    f.write('#endif\n\n')
    for ti in range(len(ntrees)):
        if ti in treenames:
            tn, tc = treenames[ti]
            f.write('#define %-16s %3d /* %s */\n' % (tn, ti, tc))
        else:
            f.write('/* tree %d: no name found */\n' % ti)
            tn = 'TREE%d' % ti
        for oi in sorted(objnames.get(ti, {})):
            n, c = objnames[ti][oi]
            f.write('#define %-16s %3d /* %s */\n' % (n, oi, c))
        unnamed = [oi for oi, o in enumerate(ntrees[ti]) if oi not in objnames.get(ti, {}) and oi > 0 and o[1].strip()]
        for oi in unnamed:
            f.write('/* %3d %s %r: no name */\n' % (oi, TYPES.get(ntrees[ti][oi][0], '?'), ntrees[ti][oi][1]))
        f.write('\n')
    for si in range(len(nstrs)):
        if si in strnames:
            f.write('#define %-16s %3d /* %s */\n\n' % (strnames[si][0], si, strnames[si][1]))
        else:
            f.write('/* free string %d %r: no name */\n\n' % (si, nstrs[si]))
