import numpy as np,cv2
from shapely.geometry import Polygon,MultiPolygon,box
from shapely.ops import unary_union
from shapely import affinity
P=Polygon
def ring(a,b): return a.difference(b)
G={}
G['flash']=P([(60,2),(14,58),(46,58),(34,98),(86,40),(54,40),(72,2)])
G['volets']=MultiPolygon([P([(5,20),(33,6),(33,80),(5,94)]),P([(36,6),(64,20),(64,94),(36,80)]),P([(67,20),(95,6),(95,80),(67,94)])])
G['fen2']=unary_union([box(4,10,96,30),ring(box(4,34,96,90),box(20,50,80,74))])
G['plus']=unary_union([box(4,4,47,47),box(4,53,47,96),box(53,53,96,96),P([(66,6),(84,6),(84,18),(96,18),(96,33),(84,33),(84,46),(66,46),(66,33),(54,33),(54,18),(66,18)])])
def field(g,size,scale):
    S=size/100.;off=(100-100*scale)/2;g=affinity.scale(g,scale,scale,origin=(0,0));minx,miny,maxx,maxy=g.bounds;g=affinity.translate(g,50-(minx+maxx)/2,50-(miny+maxy)/2)
    d=np.zeros((size,size),np.float32);st=max(1,size//1000);k=0
    while 1:
        h=g.buffer(-k*st/S,join_style=2,mitre_limit=8)
        if h.is_empty:break
        for q in (h.geoms if hasattr(h,'geoms') else [h]):
            m=np.zeros((size,size),np.uint8);f=lambda c:np.round(np.array(c.coords)*S*16).astype(np.int32)
            cv2.fillPoly(m,[f(q.exterior)]+[f(i) for i in q.interiors],1,cv2.LINE_8,4);d[m>0]=(k+1)*st
        k+=1
    return d
