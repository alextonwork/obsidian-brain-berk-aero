"""Dump board data (parts, pads, nets, tracks, vias, outline) to JSON using pcbnew (KiCad 7)."""
import pcbnew, json, sys, re, os
R='/home/claude/'
BOARDS={
 'board1':R+'avionics-board/board1/vtvl_board1/vtvl_board1.kicad_pcb',
 'board3':R+'avionics-board/board3/kicad/vtvl_board3.kicad_pcb',
 'board3b':R+'avionics-board/board3b/kicad/vtvl_board3b.kicad_pcb',
 'lc1':R+'berk-launch-controller/lc1/kicad/launch_controller.kicad_pcb',
}
def prep(key):
    p=BOARDS[key]; t='/tmp/%s_tmp.kicad_pcb'%key
    s=open(p).read(); s=s.replace(' dnp)',')').replace(' dnp ',' ')
    open(t,'w').write(s); return t
def mm(v): return pcbnew.ToMM(v)
def dump(key):
    b=pcbnew.LoadBoard(prep(key))
    d={'parts':{}, 'tracks':[], 'vias':[], 'nets':{}, 'outline':[]}
    for f in b.GetFootprints():
        bb=f.GetBoundingBox(False,False)
        ref=f.GetReference()
        pads=[]
        for p in f.Pads():
            pb=p.GetBoundingBox()
            pads.append({'n':p.GetNumber(),'net':p.GetNetname(),'x':mm(p.GetPosition().x),'y':mm(p.GetPosition().y),'w':mm(pb.GetWidth()),'h':mm(pb.GetHeight())})
        d['parts'][ref]={'val':f.GetValue(),'fp':str(f.GetFPID().GetLibItemName()),'x':mm(f.GetPosition().x),'y':mm(f.GetPosition().y),
          'side':'B' if f.IsFlipped() else 'F','bbox':[mm(bb.GetLeft()),mm(bb.GetTop()),mm(bb.GetRight()),mm(bb.GetBottom())],'pads':pads}
    for t in b.GetTracks():
        if t.Type()==pcbnew.PCB_VIA_T:
            d['vias'].append({'x':mm(t.GetPosition().x),'y':mm(t.GetPosition().y),'net':t.GetNetname(),'d':mm(t.GetWidth()),'drill':mm(t.GetDrillValue())})
        elif t.Type()==pcbnew.PCB_TRACE_T:
            d['tracks'].append({'x1':mm(t.GetStart().x),'y1':mm(t.GetStart().y),'x2':mm(t.GetEnd().x),'y2':mm(t.GetEnd().y),'w':mm(t.GetWidth()),'net':t.GetNetname(),'layer':b.GetLayerName(t.GetLayer())})
    bb=b.GetBoardEdgesBoundingBox()
    d['bbox']=[mm(bb.GetLeft()),mm(bb.GetTop()),mm(bb.GetRight()),mm(bb.GetBottom())]
    d['zones']=[{'net':z.GetNetname(),'layer':b.GetLayerName(z.GetFirstLayer())} for z in b.Zones()]
    d['layers']=b.GetCopperLayerCount()
    return d
if __name__=='__main__':
    for k in BOARDS:
        d=dump(k); json.dump(d,open('/home/claude/work/cache/%s.json'%k,'w'))
        print(k,len(d['parts']),'parts',len(d['tracks']),'tracks',len(d['vias']),'vias',d['bbox'],d['layers'],'layers')
