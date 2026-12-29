"""Reproduce the f78r audit. Python 3.10+, local IVTFF files only."""
from pathlib import Path
import csv, hashlib, re, sys
from collections import Counter
src, dest = map(Path, sys.argv[1:3])
dest.mkdir(parents=True,exist_ok=True)
def write(name,rows):
    with (dest/name).open('w',encoding='utf8',newline='') as h:
        csv.writer(h,lineterminator='\n').writerows(rows)
def blocks(raw, alt):
    raw=re.sub(r'<![^>]*>','',raw)
    raw=re.sub(r'\[([^:\]]+):([^\]]+)\]', lambda m:m[2 if alt else 1],raw)
    raw=raw.translate(str.maketrans('','','{}!'))
    return re.split(r'<[^>]*>|\s+',raw)
modes=('split','join_weak','ignore_gaps')
summary=[['source','reading','gaps','pattern','hits','folios','locations']]
hits=[['source','reading','gaps','folio','line','class','pattern','form']]
inputs=[['source','sha256','literal_ldlo','data_rows']]
families=[['source','form','tokens','label_tokens']]
checks=[["source","reading","gaps","L_tokens","L_with_ldlo","L_ending_dlo","Xldlo_also_Xy","Xdlo_also_Xy","exact_okchdy","exact_okaral"]]
for tr in ('ZL','TT'):
    data=(src/(tr+'.txt')).read_bytes()
    lines=re.findall(r'^<(f[^.>]+)\.([^,>]+),([^>]+)>[ \t]*(.*)$',data.decode('latin1'),re.M)
    inputs.append([tr,hashlib.sha256(data).hexdigest(),sum(s.count('ldlo') for f,n,t,s in lines),len(lines)])
    fam=Counter();lab=Counter()
    for alt in (0,1):
        for mode in modes:
            labels=[];tokens=Counter()
            stats={p:[] for p in ('ldlo','dldl','okaral','okchdy','dld','ldl','dlo')}
            for f,n,t,s in lines:
                for b in blocks(s,alt):
                    words=b.replace(',','.').split('.') if mode=='split' else b.replace(',','').split('.') if mode=='join_weak' else [b.replace(',','').replace('.','')]
                    for w in words:
                        if w:tokens[w]+=1
                        if w and t[1]=="L":labels.append(w)
                        if not alt and mode=='split' and 'okchd' in w:
                            fam[w]+=1
                            if t[1]=='L':lab[w]+=1
                        for p in stats:
                            for m in re.finditer('(?='+p+')',w):
                                stats[p].append((f,n))
                                if p in ('ldlo','dldl','okaral') or (mode=='split' and p in ('ldl','dld')):
                                    hits.append([tr,alt,mode,f,n,t,p,w if mode!='ignore_gaps' else w[max(0,m.start()-3):m.start()+len(p)+3]])
            if mode!='ignore_gaps':
                pairs=lambda suffix:' '.join(sorted(w for w in tokens if w.endswith(suffix) and w[:-len(suffix)]+'y' in tokens))
                checks.append([tr,alt,mode,len(labels),sum('ldlo' in w for w in labels),sum(w.endswith('dlo') for w in labels),pairs('ldlo'),pairs('dlo'),tokens['okchdy'],tokens['okaral']])
            for p,v in stats.items():
                summary.append([tr,alt,mode,p,len(v),len({f for f,n in v}), ' '.join(f+'.'+n for f,n in v) if len(v)<=10 else ''])
    for w in sorted(fam):families.append([tr,w,fam[w],lab[w]])
write('inputs.csv',inputs);write('summary.csv',summary);write('hits.csv',hits);write('family.csv',families)

write('checks.csv',checks)
