import json, math, sys, pickle
from shapely.geometry import box, Polygon, Point
land=pickle.load(open('land.pkl','rb'))
land=land.buffer(0.0012,join_style=2).buffer(-0.0012,join_style=2)
W,S_,E_,N,tol,vw=[float(x) for x in sys.argv[1:7]]; out_f=sys.argv[7]
B=box(W,S_,E_,N); BB=box(W-0.1,S_-0.1,E_+0.1,N+0.1)
lat0=(S_+N)/2; k=math.cos(math.radians(lat0)); w=(E_-W)*k; h=N-S_; vh=vw*h/w
pt=lambda x,y: f"{(x-W)*k/w*vw:.1f} {(N-y)/h*vh:.1f}"
def path(geom,minA):
    gs=[geom] if geom.geom_type in('Polygon','LineString') else list(getattr(geom,'geoms',[]))
    ds=[]
    for p in gs:
        if p.geom_type=='Polygon':
            if p.area<minA: continue
            for r in [p.exterior]+[i for i in p.interiors if Polygon(i).area>minA*6]:
                ds.append('M'+'L'.join(pt(x,y) for x,y in r.coords)+'Z')
        elif p.geom_type=='LineString' and p.length>0.008:
            ds.append('M'+'L'.join(pt(x,y) for x,y in p.coords))
        elif p.geom_type=='MultiLineString':
            ds.append(path(p,minA))
    return ''.join(ds)
water=BB.difference(land)
er=water.buffer(-0.006)
comps=list(er.geoms) if er.geom_type=='MultiPolygon' else [er]
gulf=[c for c in comps if c.contains(Point(W+0.01,S_+0.02))][0].buffer(0.006).intersection(water)
out={'vw':vw,'vh':round(vh,1),'land':path(land.intersection(B).simplify(tol),0.000006)}
cg=[land.buffer(d).simplify(0.0006).boundary.intersection(gulf).intersection(B) for d in (0.012,0.03,0.055)]
print([(g.geom_type,round(g.length,3),[x.geom_type for x in getattr(g,"geoms",[])][:5]) for g in cg])
out["contours"]=[path(g,0) for g in cg]
out["shoal"]=path(land.buffer(0.012).union(water.difference(gulf.buffer(-0.004))).simplify(0.0006).intersection(B),0.000006)
def P(lat,lon): return [round((lon-W)*k/w*vw,1), round((N-lat)/h*vh,1)]
out['P']={n:P(*c) for n,c in {'sarasota':(27.3364,-82.5307),'longboat':(27.385,-82.645),'lido':(27.312,-82.577),'siesta':(27.255,-82.545),'gulf':(27.27,-82.68),'bay':(27.385,-82.585),'gulfgate':(27.262,-82.513),'osprey':(27.20,-82.49),'stjohn':(27.325,-82.545)}.items()}
out['lat']=[[round(l,4),P(l,W)[1]] for l in [x/60 for x in range(math.ceil(S_*60),math.floor(N*60)+1)]]
out['lon']=[[round(l,4),P(N,l)[0]] for l in [x/60 for x in range(math.ceil(W*60),math.floor(E_*60)+1)]]
json.dump(out,open(out_f,'w')); print(out_f,vw,round(vh,1),len(out['land']),[len(c) for c in out['contours']])
