#!/bin/bash
cd /mnt/user-data/outputs && python3 - "$1" <<'P'
import zipfile,sys,os,glob
from PIL import Image
n=sys.argv[1]
for f in glob.glob('pack_%s*.zip'%n): os.remove(f)
import json
E=json.load(open('_edits_%s.json'%n)); files=sorted({e[0] for x in E['notes'] for e in x['entries']}); parts=[[]]; size=0
for f in files:
    p='assets/'+f
    if f.endswith('.png') and not getattr(Image.open(p),'is_animated',False):
        im=Image.open(p)
        if im.mode!='P': im.convert('RGB').quantize(256,method=Image.MEDIANCUT,dither=Image.NONE).save(p,optimize=True)
    s=os.path.getsize(p)
    if size+s>15e6: parts.append([]); size=0
    parts[-1].append(p); size+=s
out=[]
for i,pt in enumerate(parts):
    name='pack_%s_%d.zip'%(n,i); z=zipfile.ZipFile(name,'w',zipfile.ZIP_STORED)
    for p in pt: z.write(p)
    if i==0: z.write('_edits_%s.json'%n)
    z.close(); out.append((name,os.path.getsize(name)))
print(out)
P
