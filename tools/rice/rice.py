"""Dhanora Rice: grains. 1 unit = 1 cm. entries {kind:still|pour|maps, cam:d|p, w,h,spp,out, frames?, f?}"""
exec(compile(open(D + "/base.py", encoding="utf8").read(), "base", "exec"))
def grain(seed, broken=0, hi=True):
    """One milled grain: a little curved, flatter on one side, with the notch where the germ was. broken = share that is left."""
    r = random.Random(seed); L = r.uniform(.60, .68); W = r.uniform(.098, .108); n, k = (72, 40) if hi else (18, 10); v, f = [], []; bend = r.uniform(-.018, .018); tw = r.uniform(-.2, .2); sd = r.uniform(0, 90)
    cut = -1 + 2 * broken if broken else 1
    for i in range(n + 1):
        u = -1 + (cut + 1) * i / n; w = max(0, 1 - abs(u) ** 2.55) ** .5
        if broken and i == n: w *= .93
        for j in range(k):
            a = 2 * pi * j / k + tw * u; c, s = math.cos(a), math.sin(a); y = W * w * c; z = W * .80 * w * s * (.94 if s < 0 else 1)
            y *= 1 + .018 * math.cos(6 * a + 1.); z *= 1 + .02 * math.cos(6 * a)   # faint ridges left by the husk
            x = L / 2 * u; g = math.exp(-(((u + .97) / .16) ** 2)) * max(0, math.cos(a - .9)) * .05   # germ notch
            d = 1 + .022 * noise.noise((x * 9 + sd, y * 14, z * 14)); v.append((x + g, (y * d + bend * (1 - u * u) - g * .6 * c), z * d - g * .5 * s))
    for i in range(n): f += [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for j in range(k)]
    if broken:   # the snapped face is rough
        e = len(v); base = n * k; R2 = 7
        for q in range(1, R2 + 1):
            t = 1 - q / R2
            for j in range(k): p = Vector(v[base + j]); c0 = Vector((L / 2 * cut, 0, 0)); p2 = c0.lerp(p, t); p2.x += .018 * noise.noise((p2.y * 38 + sd, p2.z * 38, 2.)) * (1 - t * .6) + .012 * (1 - t); v.append(tuple(p2))
        for q in range(R2):
            A = base if q == 0 else e + (q - 1) * k; B = e + q * k; f += [(A + j, A + (j + 1) % k, B + (j + 1) % k, B + j) for j in range(k)]
    f.append(tuple(range(k))[::-1]); return v, f
def ricemat():
    m = bpy.data.materials.new("rice"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = n["Principled BSDF"]; s = b.inputs
    tc = n.new("ShaderNodeTexCoord"); oi = n.new("ShaderNodeObjectInfo"); mp = n.new("ShaderNodeVectorMath"); mp.operation = "ADD"; l.new(tc.outputs["Object"], mp.inputs[0]); sc_ = n.new("ShaderNodeVectorMath"); sc_.operation = "SCALE"; sc_.inputs[0].default_value = (37, 11, 5); l.new(oi.outputs["Random"], sc_.inputs["Scale"]); l.new(sc_.outputs[0], mp.inputs[1])
    a = n.new("ShaderNodeTexNoise"); a.inputs["Scale"].default_value = 4.2; a.inputs["Detail"].default_value = 5; l.new(mp.outputs[0], a.inputs[0]); chalk = n.new("ShaderNodeMapRange"); chalk.inputs["From Min"].default_value = .50; chalk.inputs["From Max"].default_value = .68; l.new(a.outputs[0], chalk.inputs[0])
    mix = n.new("ShaderNodeMix"); mix.data_type = "RGBA"; l.new(chalk.outputs[0], mix.inputs[0]); mix.inputs[6].default_value = (.86, .82, .72, 1); mix.inputs[7].default_value = (.96, .955, .93, 1); hv = n.new("ShaderNodeHueSaturation"); vr = n.new("ShaderNodeMapRange"); vr.inputs["To Min"].default_value = .90; vr.inputs["To Max"].default_value = 1.05; l.new(oi.outputs["Random"], vr.inputs[0]); l.new(vr.outputs[0], hv.inputs["Value"]); l.new(mix.outputs[2], hv.inputs["Color"]); l.new(hv.outputs[0], s["Base Color"])
    s["Subsurface Weight"].default_value = 1; s["Subsurface Radius"].default_value = (1.0, .80, .52); s["Subsurface Scale"].default_value = .10; s["IOR"].default_value = 1.45
    tr = n.new("ShaderNodeMapRange"); tr.inputs["To Min"].default_value = .22; tr.inputs["To Max"].default_value = .02; l.new(chalk.outputs[0], tr.inputs[0]); l.new(tr.outputs[0], s["Transmission Weight"])
    ro = n.new("ShaderNodeTexNoise"); ro.inputs["Scale"].default_value = 40; ro.inputs["Detail"].default_value = 6; l.new(mp.outputs[0], ro.inputs[0]); rr = n.new("ShaderNodeMapRange"); rr.inputs["To Min"].default_value = .40; rr.inputs["To Max"].default_value = .62; l.new(ro.outputs[0], rr.inputs[0]); l.new(rr.outputs[0], s["Roughness"])
    st = n.new("ShaderNodeMapping"); st.inputs["Scale"].default_value = (6, 60, 60); l.new(mp.outputs[0], st.inputs[0]); sn = n.new("ShaderNodeTexNoise"); sn.inputs["Scale"].default_value = 3; sn.inputs["Detail"].default_value = 8; l.new(st.outputs[0], sn.inputs[0]); bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .22; bp.inputs["Distance"].default_value = .004; l.new(sn.outputs[0], bp.inputs["Height"]); l.new(bp.outputs[0], s["Normal"]); return m
def tray():
    m = mat("tray", (.0025, .0027, .003), .55, bump=.12, bs=22); m.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = .12; add("tray", [(-60, -20, 0), (60, -20, 0), (60, 90, 0), (-60, 90, 0)], [(0, 1, 2, 3)], m); return m
CAM = {"d": ((.10, -2.0, .40), (.02, .16, .35), 36, False, 2.0), "p": ((.04, -2.15, .52), (0, .22, .47), 58, True, 2.15)}
def lights():
    hdri("none", .0, 0); area((-2.6, 1.6, 2.0), (0, .1, .1), 130, (1, .95, .87), 1.3, 1.3, 0); area((2.3, 1.9, .9), (0, 0, .1), 34, (.75, .87, 1), .7, 1.6, 0); area((-.6, -2.4, 2.8), (0, .3, 0), 30, (1, .97, .92), 2.2, 1.2, 0); area((0, 5.4, 2.6), (0, 1.6, 0), 60, (1, .93, .84), 5, 1.2, 0)
def cam(k):
    loc, aim, fov, vert, fd = CAM[k]; o = camera(loc, aim, fov, vert); c = o.data; c.dof.use_dof = True; c.dof.focus_distance = fd; c.dof.aperture_fstop = 1.5; c.lens_unit = "FOV"; c.dof.aperture_blades = 0; return o
HI = {}
def scene(k, n, fall=False):
    reset(); HI.clear(); m = ricemat(); tray(); lights(); kinds = []
    for i in range(14): o = add(f"k{i}", *grain(i + 1), m, True, 3., False); o["low"] = add(f"kl{i}", *grain(i + 1, 0, False), m, False, 3., False); kinds.append(o)
    br = []
    for i, q in enumerate((.3, .45, .55, .65)): o = add(f"b{i}", *grain(50 + i, q), m, True, .6, False); o["low"] = add(f"bl{i}", *grain(50 + i, q, False), m, False, .6, False); br.append(o)
    hero = add("hero", *grain(7), m, True, 3.); hero.location = (0, 0, .083); hero.rotation_euler = (rad(8), 0, rad(9)); G = []
    for i in range(n):
        s = br[i % 4] if R.random() < .05 else kinds[R.randrange(14)]; o = bpy.data.objects.new("g", s["low"].data if fall else s.data); HI[o.name] = s.data; col.objects.link(o)
        for _ in range(60):
            y = R.uniform(.42, 5.6) if R.random() < .84 else R.uniform(-.35, .5); x = R.uniform(-1, 1) * (1.3 + max(0, y) * .62)
            if not (abs(x) < .78 and y < .42): break
        o.location = (x, y, R.uniform(1.0, 5.5) + .3 * y); o.rotation_euler = (R.uniform(0, 6.3), R.uniform(-.7, .7), R.uniform(0, 6.3)); G.append(o)
    return hero, G
def physics(hero, G, frames, sub=4):
    """Real falling and settling, worked out once, then written down as plain movement."""
    bpy.ops.rigidbody.world_add(); w = sc.rigidbody_world; w.substeps_per_frame = 8; w.solver_iterations = 14; w.point_cache.frame_start = 1; w.point_cache.frame_end = frames + 1; sc.frame_start = 1; sc.frame_end = frames + 1
    coll = bpy.data.collections.new("rb"); w.collection = coll
    def body(o, kind, shape, **k):
        coll.objects.link(o); b = o.rigid_body
        if b is None: bpy.context.view_layer.objects.active = o; o.select_set(True); bpy.ops.rigidbody.object_add(); o.select_set(False); b = o.rigid_body
        b.type = kind; b.collision_shape = shape; [setattr(b, a, c) for a, c in k.items()]
    body(bpy.data.objects["tray"], "PASSIVE", "MESH", friction=.6, restitution=.12, collision_margin=0); low = add("herolow", *grain(7, 0, False), bpy.data.materials["rice"]); low.matrix_world = hero.matrix_world.copy(); low.location, low.rotation_euler = hero.location, hero.rotation_euler; body(low, "PASSIVE", "CONVEX_HULL", friction=.5, collision_margin=0); low.hide_render = True
    for o in G: body(o, "ACTIVE", "CONVEX_HULL", mass=.02, friction=.42, restitution=.16, linear_damping=.05, angular_damping=.14, collision_margin=0)
    P = []
    for f in range(1, frames + 2): sc.frame_set(f); dg = bpy.context.evaluated_depsgraph_get(); P.append([o.evaluated_get(dg).matrix_world.copy() for o in G])
    bpy.ops.rigidbody.world_remove()
    for o in G: o.data = HI[o.name]
    log("physics", frames, "moved", round((P[0][0].translation - P[-1][0].translation).length, 2)); return P
def build(q):
    k = q["kind"]
    if k == "still": hero, G = scene(q["cam"], q.get("n", 0)); cam(q["cam"]); shoot(q); return
    if k == "maps":   # every grain lying flat, seen from straight above: its colour, and which way its surface faces
        reset(); m = ricemat(); G = []; C, W_, H_ = 6, .80, .30
        for i in range(30):
            v, f = grain(100 + i) if i < 14 else grain(200 + i, (.24, .30, .36, .42, .47, .52, .57, .62)[(i - 14) % 8]); o = add(f"m{i}", v, f, m, True, .6 if i >= 14 else 3.); x = [p[0] for p in v]; o.location = ((i % C - (C - 1) / 2) * W_ - (max(x) + min(x)) / 2, ((29 - i) // C - 2) * H_, .1); o.rotation_euler = (R.uniform(-.5, .5), 0, 0); G.append(o)
        hdri("none", 0, 0); sc.world.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1); sc.world.node_tree.nodes["Background"].inputs[1].default_value = .9
        c = camera((0, 0, 6), (0, .0001, 0), 40); c.rotation_euler = (0, 0, 0); c.data.type = "ORTHO"; c.data.ortho_scale = C * W_; shoot(q)
        nm = bpy.data.materials.new("nm"); nm.use_nodes = True; n, l = nm.node_tree.nodes, nm.node_tree.links; g = n.new("ShaderNodeNewGeometry"); a = n.new("ShaderNodeVectorMath"); a.operation = "MULTIPLY_ADD"; a.inputs[1].default_value = (.5, .5, .5); a.inputs[2].default_value = (.5, .5, .5); l.new(g.outputs["Normal"], a.inputs[0]); e = n.new("ShaderNodeEmission"); l.new(a.outputs[0], e.inputs[0]); l.new(e.outputs[0], n["Material Output"].inputs[0])
        for o in G: o.data.materials[0] = nm
        sc.world = None; e2 = dict(q); e2["out"] += "-n"; c = shoot(e2); write(os.path.join(OUT, e2["out"] + "-raw.png"), np.clip(c * 255 + .5, 0, 255).astype(np.uint8)); return
    if k == "pour":
        N = q["frames"]; hero, G = scene(q["cam"], q.get("n", 620), True); cam(q["cam"]); P = physics(hero, G, N); sc.render.use_motion_blur = False
        for f in q.get("only", range(N + 1)):
            for o, m in zip(G, P[f]): o.matrix_world = m
            for o in G: o.hide_render = o.location.z > 5 + .4 * o.location.y
            e = dict(q); e["out"] = f"{q['out']}-{f:03d}"
            if q.get("resume") and os.path.exists(os.path.join(OUT, e["out"] + ".webp")): continue
            shoot(e)
run(build)
