"""Shared Blender stage: Cycles on the CPU, stone and steel materials, hard light, transparent film."""
import bpy, math, numpy as np, sys, os, time
from mathutils import Vector
TAU = 2*math.pi

def stage(w, h, spp=32, cam=((0,-9,1.2),(0,0,1.0),60), transparent=True, exposure=0.0):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene; s.render.engine = 'CYCLES'; c = s.cycles
    c.device = 'CPU'; c.samples = spp; c.use_adaptive_sampling = True; c.adaptive_threshold = .03
    c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'
    c.max_bounces = 5; c.diffuse_bounces = 3; c.glossy_bounces = 3; c.transmission_bounces = 4; c.caustics_reflective = False; c.caustics_refractive = False
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100
    s.render.film_transparent = transparent; s.render.image_settings.file_format = 'PNG'
    s.render.image_settings.color_mode = 'RGBA'; s.render.image_settings.compression = 15
    s.view_settings.view_transform = 'Standard'; s.view_settings.exposure = exposure
    s.render.use_persistent_data = True
    wd = bpy.data.worlds.new('w'); s.world = wd; wd.use_nodes = True
    wd.node_tree.nodes['Background'].inputs[0].default_value = (.5,.53,.6,1); wd.node_tree.nodes['Background'].inputs[1].default_value = .04
    cd = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cd); s.collection.objects.link(co); s.camera = co
    co.location = cam[0]; aim(co, cam[1]); cd.lens = cam[2]
    return s

def aim(o, t): o.rotation_euler = (Vector(t)-Vector(o.location)).to_track_quat('-Z','Y').to_euler()

def area(loc, tgt, size, power, col=(1,1,1), sy=None):
    d = bpy.data.lights.new('a','AREA'); d.energy = power; d.color = col; d.size = size
    if sy: d.shape = 'RECTANGLE'; d.size_y = sy
    o = bpy.data.objects.new('a', d); bpy.context.scene.collection.objects.link(o); o.location = loc; aim(o, tgt); return o

def spot(loc, tgt, power, angle=40, blend=.4, rad=.15, col=(1,1,1)):
    d = bpy.data.lights.new('s','SPOT'); d.energy = power; d.color = col; d.spot_size = math.radians(angle); d.spot_blend = blend; d.shadow_soft_size = rad
    o = bpy.data.objects.new('s', d); bpy.context.scene.collection.objects.link(o); o.location = loc; aim(o, tgt); return o

def mat(name): m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree; return m, n, n.nodes['Principled BSDF']

def marble(base=(.74,.70,.64), vein=(.30,.27,.25), scale=1.3, rough=.5, sss=.0, bump=.25, grooves=False, chisel=0.):
    m, n, b = mat('marble'); N, L = n.nodes, n.links
    tc = N.new('ShaderNodeTexCoord'); no = N.new('ShaderNodeTexNoise'); no.inputs['Scale'].default_value = scale; no.inputs['Detail'].default_value = 9; no.inputs['Distortion'].default_value = .7
    at = N.new('ShaderNodeAttribute'); at.attribute_name = 'rest'
    L.new(at.outputs['Vector'], no.inputs['Vector'])
    r = N.new('ShaderNodeValToRGB'); e = r.color_ramp.elements; e[0].position = .475; e[0].color = (*base,1); e[1].position = .525; e[1].color = (*base,1)
    k = e.new(.5); k.color = (*vein,1); L.new(no.outputs['Fac'], r.inputs[0])
    mx = N.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[0].default_value = .30; mx.inputs[6].default_value = (*base,1); L.new(r.outputs[0], mx.inputs[7])
    L.new(mx.outputs[2], b.inputs['Base Color']); b.inputs['Roughness'].default_value = rough
    b.inputs['Subsurface Weight'].default_value = sss; b.inputs['Subsurface Radius'].default_value = (.12,.09,.07); b.inputs['Subsurface Scale'].default_value = .4
    fine = N.new('ShaderNodeTexNoise'); fine.inputs['Scale'].default_value = 38; fine.inputs['Detail'].default_value = 6; L.new(at.outputs['Vector'], fine.inputs['Vector'])
    bp = N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .012; L.new(fine.outputs['Fac'], bp.inputs['Height'])
    if grooves:
        ga = N.new('ShaderNodeAttribute'); ga.attribute_name = 'barb'; se = N.new('ShaderNodeSeparateXYZ'); L.new(ga.outputs['Vector'], se.inputs[0])
        def ma(op, a, b_): q = N.new('ShaderNodeMath'); q.operation = op; [L.new(v, q.inputs[i]) if hasattr(v,'links') else setattr(q.inputs[i],'default_value',v) for i,v in enumerate((a,b_))]; return q.outputs[0]
        wob = ma('MULTIPLY', no.outputs['Fac'], 5.); ph = ma('ADD', ma('MULTIPLY', ma('SUBTRACT', se.outputs[1], ma('MULTIPLY', se.outputs[0], 1.5)), 150.), wob); sn = ma('SINE', ph, 0.)
        hv = ma('MULTIPLY', ma('ADD', sn, 1.), ma('ADD', ma('MULTIPLY', fine.outputs['Fac'], .5), .15))
        b2 = N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value = .5; b2.inputs['Distance'].default_value = .006
        L.new(hv, b2.inputs['Height']); L.new(bp.outputs[0], b2.inputs['Normal']); L.new(b2.outputs[0], b.inputs['Normal'])
    elif chisel:
        vo = N.new('ShaderNodeTexVoronoi'); vo.inputs['Scale'].default_value = 7.5; mp = N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1.5,1.5,.62); mp.inputs['Rotation'].default_value = (0,.5,0); L.new(at.outputs['Vector'], mp.inputs[0]); L.new(mp.outputs[0], vo.inputs['Vector'])
        b3 = N.new('ShaderNodeBump'); b3.inputs['Strength'].default_value = chisel; b3.inputs['Distance'].default_value = .05; L.new(vo.outputs['Distance'], b3.inputs['Height']); L.new(bp.outputs[0], b3.inputs['Normal']); L.new(b3.outputs[0], b.inputs['Normal'])
    else: L.new(bp.outputs[0], b.inputs['Normal'])
    return m

def glow(col=(1,.07,.0), power=1.0):
    m, n, b = mat('glow'); b.inputs['Base Color'].default_value = (0,0,0,1); b.inputs['Emission Color'].default_value = (*col,1); b.inputs['Emission Strength'].default_value = power; return m

def solid(col, rough=.4, metal=0., coat=0.):
    m, n, b = mat('solid'); b.inputs['Base Color'].default_value = (*col,1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat; return m

def mesh(name, V, F, m, smooth=True, rest=None):
    me = bpy.data.meshes.new(name); V = np.asarray(V, float); F = np.asarray(F)
    me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel())
    k = F.shape[1]; me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel()); me.polygons.add(len(F))
    me.polygons.foreach_set('loop_start', np.arange(len(F))*k)
    me.polygons.foreach_set('use_smooth', np.full(len(F), smooth))
    me.update(calc_edges=True); me.validate()
    a = me.attributes.new('rest','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector', (V if rest is None else rest).ravel())
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); me.materials.append(m); return o

def move(o, V): o.data.vertices.foreach_set('co', np.asarray(V,float).ravel()); o.data.update()

def shot(path):
    bpy.context.scene.render.filepath = path; t = time.time(); bpy.ops.render.render(write_still=True); return time.time()-t
