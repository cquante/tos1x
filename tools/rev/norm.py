import re,sys
pat=re.compile(r'^\[([0-9a-f]{8})\]\s+(?:[0-9a-f]{4}\s)+\s*(.*)$',re.I)
def load(f):
    out=[]
    for l in open(f,errors='replace'):
        m=pat.match(l)
        if not m: continue
        ins=m.group(2).split(';')[0].strip()
        ins=re.sub(r'\$[0-9A-Fa-f]{5,8}','A',ins)  # absolute addrs
        ins=re.sub(r'\s+',' ',ins)
        out.append((int(m.group(1),16),ins))
    return out
