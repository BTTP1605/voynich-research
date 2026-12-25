from pathlib import Path
import re,csv
from collections import Counter
import sys, math
from statistics import mean,median
root=Path(sys.argv[1]);out=Path(__file__).parent
def read(fn,split,alt):
 data=[]
 for line in (root/(fn+'.txt')).read_text(encoding='latin1').splitlines():
  m=re.match(r'<(f[^.>]+)\.([^,>]+),([^>]+)>\s*(.*)',line)
  if not m:continue
  p,l,k,s=m.groups()
  a=re.sub(r'<![^>]*>','',s).replace('<->','.|.').replace('<~>','.? .')
  a=re.sub(r'\[([^:\]]+):([^\]]+)\]',lambda z:z[2 if alt else 1],a)
  a=re.sub(r'<[^>]+>','.',a).translate(str.maketrans('','','{}!')).replace(',','.' if split else '')
  w=re.findall(r'[^.\s]+',a)
  while w and w[-1]=='|':w.pop()
  data.append((p,l,k,w,s))
 return data


C=[['source','split','line','type','index','prev','next']];B=[['source','split','line','type','start','end','n','middle','gap']]
for fn in ['ZL','TT']:
 for split in (True,False):
  D=read(fn,split,False);c=[];b=[]
  for p,l,k,w,s in D:
   for i,t in enumerate(w):
    if t=='cheo':c.append([fn,split,p+'.'+l,k,i+1,w[i-1]if i else '^',w[i+1]if i+1<len(w)else '$'])
    if t in ('oky','oty'):
     for j in range(i+1,len(w)):
      if w[j] in ('oky','oty') and w[j]!=t:
       b.append([fn,split,p+'.'+l,k,t,w[j],j-i-1,' '.join(w[i+1:j]),'|' in w[i+1:j]])
  C.extend(c);B.extend(b)

def load(name):
    with (out / (name+'.csv')).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))

for key, rows in [('cheo', C), ('between', B)]:
    expected = [list(r.values()) for r in load(key)]
    if expected != [list(map(str,row)) for row in rows[1:]]:
        raise ValueError('Mismatch in '+key)
for source in ('ZL','TT'):
    occurrences = [r for r in load('cheo') if r['source']==source and r['split']=='True']
    print(source, len(occurrences), 'cheo tokens on',len({r['line'].split('.')[0] for r in occurrences}), 'sides')
    for r in load('between'):
        if r['source']==source and r['split']=='True' and r['type'][1]=='P':
            print(r['line'], r['start'], r['middle'], r['end'])
for variant in ('cheodaiin','cheo daiin'):
    g = [int(r['gap_px']) for r in load('gaps') if r['ZL']==r['TT']==variant]
    print(variant, len(g), 'median gap',median(g))
means=[]
for branch in ('left','middle','right'):
    r=[v for v in load('rounds') if v['branch']==branch]
    if len(r)!=8 or len({(v['row'],v['side']) for v in r})!=8:
        raise ValueError(branch)
    coords={(v['row'],v['side']):(int(v['x']),int(v['y'])) for v in r}
    m=mean(math.dist(coords[i,'L'],coords[i,'R']) for i in '1234')
    means.append(m)
    print(branch, 'average pair spacing', round(m,2))
print('Center spacing reduction (%)', round(100*(1-means[1]/mean(means[::2])),1))
