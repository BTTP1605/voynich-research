from pathlib import Path
import re, csv, sys, hashlib
from collections import defaultdict, Counter
root=Path(sys.argv[1]) if len(sys.argv)>1 else Path('work')
out=Path(sys.argv[2]) if len(sys.argv)>2 else Path('outputs/BTTP-voynich/voynich-notes/data')
out.mkdir(exist_ok=True,parents=True)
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

def tab(file,rows):
 with open(out/file,'w',encoding='utf-8',newline='')as f:csv.writer(f,lineterminator='\n').writerows(rows)
res=[['source','split_weak','text_rows','dam','dam_end','chol_dam','chol_dam_end','triple','triple_end','repeated_end_triples','same_4_3']]
for fn in ['ZL','TT']:
 for split in [True,False]:
  D=read(fn,split,False);L=[(p,l,w,s)for p,l,k,w,s in D if k[1]=='P' and w]
  ends=defaultdict(list);hits=[];counts=[]
  for n in [1,2,3]:
   t='choky chol dam'.split()[-n:]
   z=[(p,l,j+n==len(w))for p,l,w,s in L for j in range(len(w)) if w[j:j+n]==t]
   counts.extend([len(z),sum(r[-1]for r in z)])
   if split and n==2:print(fn,z)
  for p,l,w,s in L:
   if len(w)>=3 and all(re.fullmatch('[a-z]+',x)for x in w[-3:]):ends[tuple(w[-3:])].append((p,l))
  pos={};B=[]
  for p,l,w,s in L:
   if '<%>' in s:B=[]
   if B and B[-1][0]!=p:B=[]
   if B or '<%>' in s:B.append((p,l))
   if '<$>' in s:
    for j,k in enumerate(B,1):pos[k]=(len(B),j)
    B=[]
  repeated={k:v for k,v in ends.items()if len(set(p for p,l in v))>1}
  matched={k:v for k,v in repeated.items()if len(set(p for p,l in v if pos.get((p,l))==(4,3)))>1}
  res.append([fn,split,len(L),*counts,len(repeated),len(matched) if fn=="ZL" else "NA"])
  print(res[-1],matched)
  if split:
   tab(fn+'-endings.csv',[['ending','folio','line','length','row']]+[[' '.join(k),p,l,*pos.get((p,l),('',''))] for k,v in repeated.items() for p,l in v])
   stats=[]
   for label in ['dam','dar','*m','*r','choky chol dar','choky chol']:
    t=label.split()
    h=[j+len(t)==len(w) for p,l,w,s in L for j in range(len(w)) if (w[j].endswith(label[1:]) and w[j].isalpha() if label.startswith('*') else w[j:j+len(t)]==t)]
    stats.append([label,len(h),sum(h)])
   tab(fn+'-controls.csv',[['form','total','line_final']]+stats)
   print(stats)
   print(fn,'4row',Counter(j for n,j in pos.values()if n==4))
   for word in ['dam','chol','choky']:
    print(word,Counter(w[-1] for p,l,w,s in L if word in w).most_common(4))
   tab(fn+'-matches.csv',[['folio','line','length','row','weak_gap','ends_in_dam']]+[[p,l,*pos.get((p,l),('','')),int('chol,dam'in s),int(w[-1]=='dam')]for p,l,k,w,s in D if any(w[j:j+2]==['choky','chol'] for j in range(len(w)-1))])
tab('summary.csv',res)
tab('inputs.csv',[['name','sha256']]+[[fn,hashlib.sha256((root/fn).read_bytes()).hexdigest()]for fn in ['TT.txt','ZL.txt']])
