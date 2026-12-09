import re,sys
img=bytearray(b'\xff'*0x30000); base=0xfc0000; cov=bytearray(0x30000)
pat=re.compile(r'^\[([0-9a-f]{8})\]\s+((?:[0-9a-f]{4}\s)+)',re.I)
for l in open(sys.argv[1],errors='replace'):
    m=pat.match(l)
    if not m: continue
    a=int(m.group(1),16)-base; h=m.group(2).replace(' ','')
    b=bytes.fromhex(h)
    if 0<=a and a+len(b)<=len(img):
        img[a:a+len(b)]=b; cov[a:a+len(b)]=b'\1'*len(b)
gaps=[];i=0
while i<len(cov):
    if not cov[i]:
        j=i
        while j<len(cov) and not cov[j]: j+=1
        gaps.append((i+base,j-i)); i=j
    else: i+=1
print('covered',sum(cov),'gaps',len(gaps),gaps[:10],file=sys.stderr)
open(sys.argv[2],'wb').write(img)
