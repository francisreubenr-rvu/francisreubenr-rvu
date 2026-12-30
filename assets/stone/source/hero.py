from wings import *
def set_hero(w,h,spp):
    stage(w,h,spp,cam=((0,-9.3,.35),(0,0,.90),62)); m=marble(grooves=True); o=build(m)
    area((-4.6,-2.0,5.0),(0,0,1.2),.5,640,(1,.955,.89)); area((4.2,3.6,3.0),(0,0,1.3),.5,230,(.95,.97,1),2.4); area((1.5,-8,1.),(0,0,1),5,22)
    bpy.ops.mesh.primitive_cylinder_add(radius=.022,depth=12,location=(0,.10,1.)); bpy.context.object.data.materials.append(glow())
    L=[]
    for z in (.3,.9,1.5,2.0):
        d=bpy.data.lights.new('p','POINT'); d.color=(1,.125,.006); d.shadow_soft_size=.06; q=bpy.data.objects.new('p',d); bpy.context.scene.collection.objects.link(q); q.location=(0,-.05,z); L.append(q)
    def pose(t):
        # shut at 0, open by .42, rest, shut again; outer feathers trail the inner ones
        def O(s):
            u=(t-.05*s)%1.; return .06+.70*(float(ss(u/.42)) if u<.42 else 1. if u<.54 else 1-float(ss((u-.54)/.42)) if u<.96 else 0.)
        move(o,shape(O,sway=math.sin(TAU*t))); k=(O(.4)-.06)/.7
        for q in L: q.data.energy=8+11*k
    return pose
