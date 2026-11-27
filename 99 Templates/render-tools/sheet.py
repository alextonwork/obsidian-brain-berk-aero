import sys,json,os
from PIL import Image, ImageDraw
A='/mnt/user-data/outputs/assets/'
def frame(p):
    im=Image.open(A+p)
    if p.endswith('.gif'):
        im.seek(im.n_frames*2//3)
    return im.convert('RGB')
def sheets(files,cols=3,rows=4,tw=500,tag='s'):
    per=cols*rows; out=[]
    for k in range(0,len(files),per):
        ch=files[k:k+per]; th=[]
        for f in ch:
            im=frame(f); r=tw/im.width; im=im.resize((tw,int(im.height*r))); th.append((f,im))
        rh=max(i.height for _,i in th)+16
        rhs=[max(i.height for _,i in th[r*cols:(r+1)*cols])+16 for r in range((len(th)+cols-1)//cols)]
        S=Image.new('RGB',(cols*tw,sum(rhs)),(30,30,30)); d=ImageDraw.Draw(S)
        for j,(f,im) in enumerate(th):
            x=(j%cols)*tw; y=sum(rhs[:j//cols]); S.paste(im,(x,y+14)); d.text((x+2,y),f,fill=(255,255,0))
        p='/tmp/%s_%d.png'%(tag,k//per); S.save(p); out.append(p)
    return out
if __name__=='__main__':
    E=json.load(open('/mnt/user-data/outputs/_edits_%s.json'%sys.argv[1]))
    files=sorted({e[0] for n in E['notes'] for e in n['entries']})
    print(sheets(files,tag=sys.argv[1]))
