from build import *
def read(path):
    return cq.importers.importStep(str(path)).val()
old=read('cad/rev5/out/front-drive-compound-gear-test.step')
part=read(D/'compound-wide-10T.step')
keep=cq.Solid.makeBox(20,22,20,(X+5.4,Y-11,0))
for a,b in [(old,part),(part,old)]:
    assert a.intersect(keep).cut(b).Volume()<1e-5
print('Spur and journal unchanged')
plate=read('print/split/chassis.step')
cover=read('cad/rev7/cleanup-v10/front-drive-one-piece-cover-v8-flange-relief.step').translate((0,0,3))
for (x,r),(end,R) in zip([(x,r) for x,_,r,*a in PIN],[(x,r) for x,_,r,*a in PIN[1:]]):
    cone=cq.Solid.makeCone(r,R,end-x,(X+x,Y,13),(1,0,0))
    for label,item in [('plate',plate),('cover',cover)]:
        assert cone.intersect(item).Volume()<1e-5
        print(label,x,'minimum distance',cone.distance(item),'overlap',cone.intersect(item).Volume(),flush=True)
    for dz in [0,1,2,3,4,5,6,7,8]:
        assert cone.translate((0,0,dz)).intersect(plate).Volume()<1e-5
for (y,_,r,*a),(end,_,R,*b) in zip(RING,RING[1:]):
    for offset in [-.2,0,.2]:
        cone=cq.Solid.makeCone(r,R,end-y,(X,Y+y+offset,13),(0,1,0))
        for label,item in [('plate',plate),('cover',cover)]:
            assert cone.intersect(item).Volume()<1e-5
            print('ring',label,y,offset,cone.distance(item),cone.intersect(item).Volume(),flush=True)
