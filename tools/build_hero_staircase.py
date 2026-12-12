import bpy, math, os
from mathutils import Vector

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT_BLEND = os.path.join(ROOT, 'assets', 'hero-staircase.blend')
OUT_GLB = os.path.join(ROOT, 'assets', 'hero-staircase.glb')
OUT_PNG = os.path.join(ROOT, 'assets', 'hero-staircase-preview.png')

def mat(name, color, metallic=0.0, rough=.45):
    m = bpy.data.materials.new(name); m.diffuse_color = (*color, 1)
    m.use_nodes = True
    bs = next(n for n in m.node_tree.nodes if n.type == 'BSDF_PRINCIPLED')
    bs.inputs['Base Color'].default_value = (*color, 1)
    bs.inputs['Metallic'].default_value = metallic
    bs.inputs['Roughness'].default_value = rough
    return m

def cube(name, loc, scale, material, bevel=.03, rot=0):
    bpy.ops.mesh.primitive_cube_add(location=loc, rotation=(0,0,rot))
    o=bpy.context.object; o.name=name; o.scale=scale; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if material: o.data.materials.append(material)
    if bevel:
        mod=o.modifiers.new('Edge_Bevel','BEVEL'); mod.width=bevel; mod.segments=3
    return o

def cyl(name, loc, radius, depth, material, rot=None, vertices=16, bevel=.01):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=loc)
    o=bpy.context.object; o.name=name
    if rot: o.rotation_euler=rot
    if material: o.data.materials.append(material)
    if bevel:
        mod=o.modifiers.new('Edge_Bevel','BEVEL'); mod.width=bevel; mod.segments=2
    return o

def beam_between(name, a, b, radius, material):
    a,b=Vector(a),Vector(b); d=b-a
    mid=(a+b)/2
    o=cyl(name, mid, radius, d.length, material, vertices=12, bevel=radius*.22)
    o.rotation_mode='QUATERNION'; o.rotation_quaternion=Vector((0,0,1)).rotation_difference(d.normalized())
    return o

def curve_tube(name, points, radius, material):
    cu=bpy.data.curves.new(name,'CURVE'); cu.dimensions='3D'; cu.resolution_u=2; cu.bevel_depth=radius; cu.bevel_resolution=4
    sp=cu.splines.new('NURBS'); sp.points.add(len(points)-1)
    for p,co in zip(sp.points, points): p.co=(*co,1)
    sp.order_u=min(3,len(points)); sp.use_endpoint_u=True
    o=bpy.data.objects.new(name,cu); bpy.context.collection.objects.link(o); o.data.materials.append(material); return o

def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene=bpy.context.scene
    scene.unit_settings.system='METRIC'; scene.unit_settings.scale_length=1.0
    scene.render.engine='BLENDER_EEVEE'
    scene.render.resolution_x=900; scene.render.resolution_y=900; scene.render.resolution_percentage=100
    scene.render.image_settings.file_format='PNG'; scene.render.filepath=OUT_PNG
    scene.render.film_transparent=True
    scene.view_settings.look='AgX - Medium High Contrast'
    world=bpy.data.worlds.new('Hero_World'); scene.world=world; world.use_nodes=True
    world.node_tree.nodes['Background'].inputs['Color'].default_value=(.008,.009,.012,1)
    world.node_tree.nodes['Background'].inputs['Strength'].default_value=.22

    stone=mat('M_Stair_Limestone',(0.74,.73,.69),0,.33)
    edge=mat('M_Stair_Edge',(.11,.12,.14),.58,.3)
    # A graphite satin finish keeps the rails legible on a near-black web hero.
    steel=mat('M_Black_Steel',(.12,.14,.17),.68,.28)
    dark=mat('M_Concrete_Dark',(.055,.06,.07),.05,.5)
    blue=mat('M_Electric_Blue',(.035,.27,1),.3,.2)

    col=bpy.data.collections.new('HERO_STAIRCASE'); scene.collection.children.link(col)
    # move newly created objects into hero collection
    def move(o):
        for c in list(o.users_collection): c.objects.unlink(o)
        col.objects.link(o); return o

    turns=2.25; n=44; r=1.38; z0=.28; rise=.085
    route=[]
    for i in range(n):
        a=i/n*math.tau*turns; z=z0+i*rise
        p=Vector((math.cos(a)*r, math.sin(a)*r,z)); tangent=Vector((-math.sin(a),math.cos(a),0))
        route.append((a,p,tangent))
        rot=a+math.pi/2
        step=move(cube(f'Step_{i:02d}',p,(.56,.34,.085),stone,.035,rot))
        # dark nosing gives each tread a readable architectural edge
        nosing=move(cube(f'Step_Nosing_{i:02d}',p+Vector((0,0,.088)),(.57,.025,.018),edge,.008,rot))
        # radial cantilever / bracket, visibly supporting the tread
        inner=Vector((math.cos(a)*.19,math.sin(a)*.19,z-.08))
        outer=Vector((math.cos(a)*r,math.sin(a)*r,z-.08))
        move(beam_between(f'Bracket_{i:02d}',inner,outer,.045,steel))
        # small underside plate
        move(cube(f'Underplate_{i:02d}',p+Vector((0,0,-.13)),(.48,.25,.025),edge,.012,rot))

    # central structural spine: continuous helical steel tube, plus collar rings.
    pts=[(math.cos(i/(n-1)*math.tau*turns)*.20, math.sin(i/(n-1)*math.tau*turns)*.20, z0+i*rise-.12) for i in range(n)]
    move(curve_tube('Central_Helical_Stringer',pts,.115,steel))
    for i in range(0,n,4):
        a,p,_=route[i]; move(cyl(f'Spine_Collar_{i:02d}',(0,0,p.z),.24,.055,edge,vertices=32,bevel=.01))

    # elegant outer handrail following the climb with dense vertical balusters.
    railpts=[]
    for i,(a,p,tan) in enumerate(route):
        railpts.append((math.cos(a)*r,math.sin(a)*r,p.z+.83))
        if i%2==0:
            move(beam_between(f'Baluster_{i:02d}',(p.x,p.y,p.z+.12),(p.x,p.y,p.z+.82),.022,steel))
    move(curve_tube('Outer_Handrail',railpts,.045,steel))
    # inner slim guardrail adds the layered silhouette from the reference.
    innerpts=[]
    for i,(a,p,tan) in enumerate(route):
        inner_r=.48; innerpts.append((math.cos(a)*inner_r,math.sin(a)*inner_r,p.z+.55))
        if i%3==0: move(beam_between(f'Inner_Post_{i:02d}',(math.cos(a)*inner_r,math.sin(a)*inner_r,p.z+.12),(math.cos(a)*inner_r,math.sin(a)*inner_r,p.z+.56),.016,steel))
    move(curve_tube('Inner_Handrail',innerpts,.026,steel))

    # top and bottom landing blocks anchor the sculpture.
    move(cube('Base_Plinth',(0,0,.03),(1.9,1.9,.03),dark,.06))
    top=route[-1][1]; move(cube('Top_Landing',(top.x,top.y,top.z+.02),(.78,.62,.10),stone,.04,route[-1][0]+math.pi/2))

    # restrained blue identity detail, only on one underside bracket.
    a,p,t=route[9]; move(cube('Accent_Bracket',(p.x*.98,p.y*.98,p.z-.20),(.18,.025,.025),blue,.008,a+math.pi/2))

    # presentation camera / lights for QA render
    bpy.ops.object.camera_add(location=(6.7,-7.1,4.8)); cam=bpy.context.object; cam.name='QA_Camera'; scene.camera=cam; cam.data.lens=58
    target=Vector((0,0,1.95)); cam.rotation_euler=(target-cam.location).to_track_quat('-Z','Y').to_euler()
    for name,loc,energy,size,color in [('Key',(-4,-5,8),1100,4,(1,.94,.86)),('Fill',(5,-1,4),700,3,(.72,.82,1)),('Rim',(1,5,5),1200,3,(.3,.55,1))]:
        bpy.ops.object.light_add(type='AREA',location=loc); l=bpy.context.object; l.name=name; l.data.energy=energy; l.data.shape='DISK'; l.data.size=size; l.data.color=color; l.rotation_euler=(target-l.location).to_track_quat('-Z','Y').to_euler()
    bpy.ops.object.light_add(type='AREA',location=(0,0,7)); l=bpy.context.object; l.name='Top_Softbox'; l.data.energy=850; l.data.size=5; l.rotation_euler=(0,0,0)
    # Ground for contact shadows, excluded from glTF via collection.
    bpy.ops.mesh.primitive_plane_add(size=20, location=(0,0,-.02)); ground=bpy.context.object; ground.name='QA_Ground'; ground.data.materials.append(dark)
    # Apply transforms and move only hero meshes to named collection.
    for o in list(col.objects):
        if o.type=='MESH':
            bpy.context.view_layer.objects.active=o; o.select_set(True)
            bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); o.select_set(False)
    bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
    bpy.ops.render.render(write_still=True)
    # export only the hero collection
    bpy.ops.object.select_all(action='DESELECT')
    for o in col.objects: o.select_set(True)
    bpy.context.view_layer.objects.active=next(iter(col.objects))
    bpy.ops.export_scene.gltf(filepath=OUT_GLB, export_format='GLB', use_selection=True, export_apply=True, export_cameras=False, export_lights=False)
    print('HERO_OUTPUT',OUT_BLEND,OUT_GLB,OUT_PNG)

if __name__=='__main__': main()
