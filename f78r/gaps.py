"""Measure longest vertical low-ink strip inside preselected windows."""
import csv,sys
from pathlib import Path
from PIL import Image
base,out=map(Path,sys.argv[1:3])
scans={k:Image.open(base/(str(k)+'.jpg')).convert('L') for k in (1006214,1006229)}
records=[['image','boundary','x0','y0','x1','y1','gray_lt','blank_px','blank_start_x']]
for k,name,x,y,u,v in [
(1006214,'f78r.1 l|d',629,248,664,284),
(1006214,'f78r.1 l|o',690,254,727,281),
(1006229,'f86v6.33 dl|ld',6614,2428,6671,2460),
(1006229,'f86v6.33 ld|lo',6701,2421,6748,2463),
(1006229,'f86v6.33 lo|l',6764,2435,6810,2465),
(1006229,'f86v6.31 okar|al',6564,2308,6600,2332)]:
    im=scans[k]
    for th in [130,140,150]:
        dark=[x-1]+[i for i in range(x,u) if sum(im.getpixel((i,j))<th for j in range(y,v))>=3]+[u]
        width,start=max((b-a-1,a+1) for a,b in zip(dark,dark[1:]))
        records.append([k,name,x,y,u,v,th,width,start])
with (out/'gaps.csv').open('w',newline='',encoding='utf8')as h:
    csv.writer(h,lineterminator='\n').writerows(records)

