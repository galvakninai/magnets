# lulaa magnet: scroll sequence renderer (preview quality). Builds the scene once, animates t 0..1, renders N frames.
# Usage: blender -b -P loopseq.py -- <outdir> <stairs|ring|tower> <frames> [samples] [w] [h]
# Timeline: 0-.12 hold (650 white) | .12-.55 decisions: most turn peach (went back), 20 turn sage (kept) | .55-1 the 20 build the ending.
import bpy, math, sys, random, os
from mathutils import Vector

argv = sys.argv[sys.argv.index("--") + 1:]
OUTD, STORY, NF = argv[0], argv[1], int(argv[2])
SAMPLES = int(argv[3]) if len(argv) > 3 else 16
W = int(argv[4]) if len(argv) > 4 else 432; H = int(argv[5]) if len(argv) > 5 else 540
ALPHA = len(argv) > 6 and argv[6] == 'alpha'
ONLY = [int(x) for x in argv[7].split(',')] if len(argv) > 7 else None
os.makedirs(OUTD, exist_ok=True)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "CYCLES"
prefs = bpy.context.preferences.addons["cycles"].preferences
try:
    prefs.compute_device_type = "METAL"; prefs.get_devices()
    for d in prefs.devices: d.use = True
    sc.cycles.device = "GPU"
except Exception as e:
    print("GPU fallback", e)
sc.cycles.samples = SAMPLES; sc.cycles.use_denoising = True
sc.cycles.max_bounces = 8; sc.cycles.transmission_bounces = 8; sc.cycles.glossy_bounces = 4
sc.render.resolution_x = W; sc.render.resolution_y = H
if ALPHA:
    sc.render.film_transparent = True; sc.render.image_settings.file_format = "PNG"; sc.render.image_settings.color_mode = "RGBA"
else:
    sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 86
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Medium High Contrast"; sc.view_settings.exposure = .25


def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c)


def mat(name, color, rough=.5, transm=0, coat=0, coat_r=.1):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*srgb(color), 1)
    b.inputs["Roughness"].default_value = rough
    b.inputs["Transmission Weight"].default_value = transm
    b.inputs["Coat Weight"].default_value = coat
    b.inputs["Coat Roughness"].default_value = coat_r
    return m


WHITE = mat("white", "#FBFBFC", rough=.32, transm=.35, coat=1, coat_r=.04)
KEEP = mat("keep", "#5E9483", rough=.3, transm=.05, coat=1, coat_r=.04)  # v3b: darker, opaque, reads on a phone
BACK = mat("back", "#D9967A", rough=.45, transm=0, coat=.4, coat_r=.2)  # v3b: was #E8BFA9 + transm, rendered ~1.33:1 vs white
STEP = mat("step", "#FAFAFB", rough=.5, coat=.6, coat_r=.15)
CW_ = mat("cardw", "#FBFBFC", rough=.35, coat=1, coat_r=.05)
CB_ = mat("cardb", "#E8BFA9", rough=.4, coat=.8, coat_r=.1)
CK_ = mat("cardk", "#86B8A6", rough=.35, coat=1, coat_r=.05)
TRACK = mat("track", "#FFFFFF", rough=.15, transm=1, coat=1, coat_r=.03)

bpy.ops.mesh.primitive_plane_add(size=1); sw = bpy.context.object
sw.scale = (40, 40, 1); bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
bpy.ops.object.mode_set(mode="EDIT"); bpy.ops.mesh.subdivide(number_cuts=40); bpy.ops.object.mode_set(mode="OBJECT")
for v in sw.data.vertices:
    if v.co.y > 6: v.co.z = (v.co.y - 6) ** 2 * .3
bpy.ops.object.shade_smooth()
sw.data.materials.append(mat("sweep", "#F6F6F7", rough=.85))
if ALPHA: sw.is_shadow_catcher = True
world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1)
world.node_tree.nodes["Background"].inputs[1].default_value = .8


def area(name, loc, size, energy, color=(1, 1, 1), target=(0, 0, .4)):
    l = bpy.data.lights.new(name, "AREA"); l.size = size; l.energy = energy; l.color = color
    o = bpy.data.objects.new(name, l); bpy.context.collection.objects.link(o); o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); return o


area("key", (-6, -5, 8), 4, 2600)
area("rim", (6, 6, 5), 2.5, 1600, (1, .97, .94))
area("top", (0, 0, 10), 8, 500)

bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=1); BEAD = bpy.context.object.data
bpy.ops.object.shade_smooth(); bpy.data.objects.remove(bpy.context.object)
BEAD.materials.append(WHITE)
bpy.ops.mesh.primitive_cube_add(size=1); CUBE = bpy.context.object.data; bpy.data.objects.remove(bpy.context.object)
CUBE.materials.append(STEP)


def obj(mesh, loc, scale, m):
    o = bpy.data.objects.new("o", mesh); bpy.context.collection.objects.link(o)
    o.location = loc; o.scale = scale
    o.material_slots[0].link = "OBJECT"; o.material_slots[0].material = m
    return o


def setm(o, m):
    if o.material_slots[0].material is not m: o.material_slots[0].material = m


rnd = random.Random(7)
N, C, R = 650, 26, 25
S, r0 = .30, .105


def gridpos(i):
    c, r = i % C, i // C
    return Vector(((c - (C - 1) / 2) * S, (r - (R - 1) / 2) * S, 0))


def ease(k): k = max(0, min(1, k)); return k * k * (3 - 2 * k)
def lerp(a, b, k): return a + (b - a) * k


cam_d = bpy.data.cameras.new("cam"); cam_d.lens = 85
cam = bpy.data.objects.new("cam", cam_d); bpy.context.collection.objects.link(cam); sc.camera = cam
cam_d.dof.use_dof = True


def aim(loc, tgt, fstop):
    loc = Vector(loc); t = Vector(tgt); cam.location = loc
    cam.rotation_euler = (t - loc).to_track_quat("-Z", "Y").to_euler()
    cam_d.dof.focus_distance = (t - loc).length; cam_d.dof.aperture_fstop = fstop


def camlerp(A, B, k):
    (la, ta, fa), (lb, tb, fb) = A, B
    aim(Vector(la).lerp(Vector(lb), k), Vector(ta).lerp(Vector(tb), k), lerp(fa, fb, k))


KEEPERS = set()
while len(KEEPERS) < 20: KEEPERS.add(rnd.randrange(N))
KL = sorted(KEEPERS)
delay = [rnd.uniform(.12, .5) for _ in range(N)]
isback = [rnd.random() < .985 for _ in range(N)]  # nearly all non-keepers end peach; a few linger white until the end phase

items = []
if STORY == "stairs":
    steps = []
    for i in range(N):
        p = gridpos(i); o = obj(BEAD, p + Vector((0, 0, r0)), (r0,) * 3, WHITE)
        if i in KEEPERS:
            k = KL.index(i); x = (k - 9.5) * .3; h = .12 + k * .16
            st = obj(CUBE, (x, 0, 0), (.3, .5, .0001), STEP)
            items.append(("k", o, p, Vector((x, 0, h + r0 * 1.75)), st, h))
        else:
            while True:
                q = Vector((rnd.uniform(-6, 6), rnd.uniform(-2.5, 4.5), 0))
                if not (abs(q.y) < .55 and abs(q.x) < 3.4): break
            items.append(("b", o, p, q, None, 0))
    A = ((0, -14.5, 11.5), (0, 0, 0), 8); B = ((-9.5, -15.5, 4.8), (.45, 0, 1.5), 5)
    if W > H: A = ((0, -17.5, 13.5), (0, .2, 0), 8); B = ((-11.5, -19.0, 5.6), (.2, 0, 1.45), 5)

    def frame(t):
        # v3 (15/12): one continuous camera move from the end of the hold to the end (no static-then-jump at t=.5)
        camlerp(A, B, ease((t - .1) / .9))
        for i, (kind, o, p, q, st, h) in enumerate(items):
            d = delay[i]; dec = t > d
            if kind == "k":
                setm(o, KEEP if dec else WHITE)
                rise = ease((t - d) / .12) * .5
                mv = ease((t - .58 - (KL.index(i) / 20) * .2) / .2)
                base = p + Vector((0, 0, r0 + rise))
                o.location = base.lerp(q, mv); s = r0 * lerp(1, 1.75, ease((t - d) / .12)); o.scale = (s, s, s)
                g = ease((t - .55 - (KL.index(i) / 20) * .2) / .2) * h
                st.scale = (.3, .5, max(g, .0001)); st.location = (st.location.x, 0, g / 2); st.hide_render = g < .003
            else:
                setm(o, BACK if dec else WHITE)  # v3: every non-keeper turns peach at its own delay, no mass switch at t=.6
                mv = ease((t - .5 - (i % 41) / 41 * .12) / .32)  # v3: staggered scatter
                o.location = (p + Vector((0, 0, r0 * .9))).lerp(q + Vector((0, 0, r0 * .9)), mv)
                s = r0 * lerp(1, .9, ease((t - d) / .1)); o.scale = (s, s, s)

elif STORY == "ring":
    RR, tube, rot, zc = 2.1, .26, math.radians(62), 2.3

    def tilt(p):
        x, y, z = p; return Vector((x, y * math.cos(rot) - z * math.sin(rot), y * math.sin(rot) + z * math.cos(rot) + zc))
    outs = [i for i in range(N) if (i * 7) % 6 == 0]
    RKL = sorted(rnd.sample(outs, 20)); RKEEP = set(RKL)
    bpy.ops.mesh.primitive_torus_add(major_radius=RR, minor_radius=.05, major_segments=160, minor_segments=12, location=(0, 0, zc))
    track = bpy.context.object; track.rotation_euler = (rot, 0, 0); bpy.ops.object.shade_smooth(); track.data.materials.append(TRACK)
    for i in range(N):
        a = i / N * 2 * math.pi; ph = ((i * 7) % 6) / 6 * 2 * math.pi + a * 3
        p = tilt((( RR + tube * math.cos(ph)) * math.cos(a), (RR + tube * math.cos(ph)) * math.sin(a), tube * math.sin(ph)))
        o = obj(BEAD, p, (.085,) * 3, WHITE)
        if i in RKEEP:
            k = RKL.index(i) / 20 * 2 * math.pi
            items.append(("k", o, p, tilt((RR * math.cos(k), RR * math.sin(k), 0)), None, 0))
        else:
            q = Vector((p.x * rnd.uniform(.9, 1.6) + rnd.uniform(-1, 1), p.y + rnd.uniform(-2, 1.5), .085))
            items.append(("b", o, p, q, None, 0))
    A = ((0, -15.5, 6.5), (0, 0, 1.7), 6)

    def frame(t):
        aim(*A)
        ts = ease((t - .55) / .3); track.scale = (1, 1, 1) if ts > 0 else (1e-4, 1e-4, 1e-4)
        track.hide_render = ts <= 0
        for i, (kind, o, p, q, _, _) in enumerate(items):
            d = delay[i]; dec = t > d
            if kind == "k":
                setm(o, KEEP if dec else WHITE)
                o.location = p.lerp(q, ease((t - .55) / .35)); s = lerp(.085, .15, ease((t - d) / .15)); o.scale = (s, s, s)
            else:
                setm(o, BACK if dec else WHITE)
                k = ease((t - d) / .22)
                pos = p.lerp(q, k); pos.z = lerp(p.z, q.z, k * k)  # falls with gravity
                o.location = pos

else:  # tower
    CW, CH, CT = .2, .15, .025
    USED = []
    for i in range(N):
        p = gridpos(i); o = obj(CUBE, p + Vector((0, 0, CT / 2 + .001)), (CW, CH, CT), CW_)
        if i in KEEPERS:
            k = KL.index(i)
            items.append(("k", o, p, Vector((0, 0, CT + k * (CT * 2 + .012))), None, k))
        else:
            while True:
                q = Vector((rnd.uniform(-5.5, 5.5), rnd.uniform(-2.5, 5), CT / 2 + .001))
                if abs(q.x) < .9 and abs(q.y) < .9: continue
                if all((q.x - a_.x) ** 2 + (q.y - a_.y) ** 2 >= .27 ** 2 for a_ in USED): break
            USED.append(q)
            items.append(("b", o, p, q, None, rnd.uniform(0, 3.14)))
    A = ((0, -14.5, 10.5), (0, 0, 0), 8); B = ((-4.5, -11.5, 4.6), (0, 0, .5), 5)

    def frame(t):
        camlerp(A, B, ease((t - .5) / .45))
        for i, (kind, o, p, q, _, extra) in enumerate(items):
            d = delay[i]; dec = t > d
            if kind == "k":
                setm(o, CK_ if dec else CW_)
                up = ease((t - d) / .12); mv = ease((t - .58 - extra / 20 * .2) / .2)
                stand = p + Vector((0, 0, lerp(CT / 2, CH * 1.3 / 2, up)))
                o.location = stand.lerp(q, mv)
                o.rotation_euler = (math.pi / 2 * up * (1 - mv), 0, extra * .05 * mv)
                s0 = Vector((lerp(CW, CW * 1.3, up), lerp(CH, CH * 1.3, up), CT)); s1 = Vector((CW * 3.2, CH * 3.2, CT * 2))
                o.scale = s0.lerp(s1, mv)
            else:
                setm(o, (CB_ if isback[i] or t > .6 else CW_) if dec else CW_)
                mv = ease((t - .55) / .3)
                mv = ease((t - .55 - (i % 50) / 50 * .12) / .28); hop = math.sin(math.pi * mv) * (.15 + (i % 23) * .045)
                o.location = (p + Vector((0, 0, CT / 2 + .001))).lerp(q, mv) + Vector((0, 0, hop)); o.rotation_euler = (0, 0, extra * mv)

for f in range(NF):
    t = f / (NF - 1)
    frame(t)
    if ONLY and f not in ONLY: continue
    sc.render.filepath = os.path.join(OUTD, f"{f:03d}." + ("png" if ALPHA else "jpg"))
    if os.path.exists(sc.render.filepath): continue
    bpy.ops.render.render(write_still=True)
print("DONE", NF)
