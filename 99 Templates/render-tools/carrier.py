"""Parse KiCad 10 .kicad_pcb text (carrier v3) -> same JSON as boarddb + raster of layers via matplotlib."""
import re, json, math, numpy as np
P='/home/claude/static-test-rig/carrier_v3/kicad/carrier_board.kicad_pcb'
def sexp(s):
    tok=re.findall(r'\(|\)|"(?:[^"\\]|\\.)*"|[^\s()]+',s)
    st=[[]]
    for t in tok:
        if t=='(' : st.append([])
        elif t==')':
            x=st.pop(); st[-1].append(x)
        else: st[-1].append(t[1:-1] if t.startswith('"') else t)
    return st[0][0]
def find(n,k): return [c for c in n if isinstance(c,list) and c and c[0]==k]
def parse():
    t=sexp(open(P,encoding='utf8').read())
    d={'parts':{},'tracks':[],'vias':[],'nets':{},'zones':[],'polys':[],'outline':[],'layers':4}
    nets={}
    for fp in find(t,'footprint'):
        at=find(fp,'at')[0]; x,y=float(at[1]),float(at[2]); rot=float(at[3]) if len(at)>3 else 0
        ref=None;val=''
        for p in find(fp,'property'):
            if p[1]=='Reference': ref=p[2]
            if p[1]=='Value': val=p[2]
        side='B' if find(fp,'layer')[0][1].startswith('B') else 'F'
        pads=[];xs=[];ys=[]
        for pd in find(fp,'pad'):
            pa=find(pd,'at')[0]; px,py=float(pa[1]),float(pa[2])
            r=math.radians(-rot)  # kicad y down
            ax=x+px*math.cos(r)-py*math.sin(r); ay=y+px*math.sin(r)+py*math.cos(r)
            sz=find(pd,'size')[0]; w,h=float(sz[1]),float(sz[2])
            prot=float(pa[3]) if len(pa)>3 else 0
            if int(round((prot)/90))%2==1: w,h=h,w
            net=find(pd,'net'); nn=net[0][-1] if net else ''
            pads.append({'n':pd[1],'net':nn,'x':ax,'y':ay,'w':w,'h':h,'shape':pd[3] if len(pd)>3 else 'rect'})
            xs+= [ax-w/2,ax+w/2]; ys+=[ay-h/2,ay+h/2]
        if ref and pads:
            d['parts'][ref]={'val':val,'fp':fp[1].split(':')[-1],'x':x,'y':y,'side':side,'bbox':[min(xs)-.3,min(ys)-.3,max(xs)+.3,max(ys)+.3],'pads':pads}
    for s in find(t,'segment'):
        a=find(s,'start')[0];b=find(s,'end')[0]
        d['tracks'].append({'x1':float(a[1]),'y1':float(a[2]),'x2':float(b[1]),'y2':float(b[2]),'w':float(find(s,'width')[0][1]),'layer':find(s,'layer')[0][1],'net':(find(s,'net')[0][-1] if find(s,'net') else '')})
    for v in find(t,'via'):
        a=find(v,'at')[0]
        d['vias'].append({'x':float(a[1]),'y':float(a[2]),'d':float(find(v,'size')[0][1]),'drill':float(find(v,'drill')[0][1]),'net':(find(v,'net')[0][-1] if find(v,'net') else '')})
    ex=[]
    for k in ('gr_line','gr_rect','gr_arc'):
        for g in find(t,k):
            if find(g,'layer') and find(g,'layer')[0][1]=='Edge.Cuts':
                for kk in ('start','end','mid'):
                    for q in find(g,kk): ex.append((float(q[1]),float(q[2])))
                d['outline'].append([k]+[[float(q[1]),float(q[2])] for kk in ('start','mid','end') for q in find(g,kk)])
    d['bbox']=[min(e[0] for e in ex),min(e[1] for e in ex),max(e[0] for e in ex),max(e[1] for e in ex)]
    for z in find(t,'zone'):
        lay=find(z,'layer'); net=find(z,'net_name')
        for fpoly in find(z,'filled_polygon'):
            pts=find(fpoly,'pts')[0]
            xy=[(float(q[1]),float(q[2])) for q in find(pts,'xy')]
            L=find(fpoly,'layer')[0][1] if find(fpoly,'layer') else (lay[0][1] if lay else 'F.Cu')
            d['polys'].append({'layer':L,'net':net[0][1] if net else '','pts':xy})
    return d
if __name__=='__main__':
    d=parse(); json.dump(d,open('/home/claude/work/cache/carrier.json','w'))
    print(len(d['parts']),len(d['tracks']),len(d['vias']),len(d['polys']),d['bbox'],sorted(d['parts'])[:40])
