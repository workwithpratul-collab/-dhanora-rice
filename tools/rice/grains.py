"""Dhanora Rice, second look: a slope of real-looking grains on green cloth. 1 unit = 1 cm.
entries {kind:slope|paddy, rice:ir64|swarna|sona, made:raw|parboiled, broken:0-100, cam:d|p, n, w,h,spp,out}"""
exec(compile(open(D + "/base.py", encoding="utf8").read(), "base", "exec"))
SIZE = {"ir64": (.67, .166), "swarna": (.55, .208), "sona": (.53, .160)}
def grain(seed, kind, left=1., hi=True, husk=False):
    """One milled grain: one edge nearly straight, the other curved, and a slanted cut where the germ sat. left = share of the length that is still there."""
    r = random.Random(seed); L0, W0 = SIZE[kind]; L = L0 * r.uniform(.94, 1.06); W = W0 / 2 * r.uniform(.94, 1.05); n, k = (56, 32) if hi else (10, 6); v, f = [], []
    side = r.choice((-1, 1)); fromgerm = r.random() < .5; bend = r.uniform(.004, .02); sd = r.uniform(0, 90); nt = r.uniform(.45, .75) * (0 if husk else 1); a0, a1 = (-1., 1.) if left >= 1 else ((-1., -1 + 2 * left) if fromgerm else (1 - 2 * left, 1.))
    if husk: L *= 1.32; W *= 1.16
    for i in range(n + 1):
        t = i / n
        if left >= 1: t = .5 - .5 * math.cos(pi * t)
        u = a0 + (a1 - a0) * t; w = max(0., 1 - abs(u) ** (2.7 if u < 0 else 2.25)) ** .5; g = min(1., max(0., (-.60 - u) / .36)); g = g * g * (3 - 2 * g)
        for j in range(k):
            a = 2 * pi * j / k; c, s = math.cos(a), math.sin(a); e = abs(c) ** .9 * (1 if c > 0 else -1); top = c * side > 0
            y = W * w * e * (1.08 if top else .88) * (1 - nt * g if top else 1); z = W * .80 * w * s * (1 - .18 * g)
            q = 1 + .016 * math.cos(4 * a) + .016 * noise.noise((u * 3 + sd, c * 1.7, s * 1.7))
            v.append((L / 2 * u, y * q + side * bend * (1 - u * u), z * q))
    for i in range(n): f += [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for j in range(k)]
    def cap(b, x, sg):
        """A snapped face: uneven, a little hollow, with a sharp rim."""
        e, Q = len(v), 6 if hi else 1; c0 = sum((Vector(v[b + j]) for j in range(k)), Vector()) / k
        for q in range(1, Q + 1):
            t = 1 - q / Q
            for j in range(k): p = c0.lerp(Vector(v[b + j]), t); p.x += sg * (.030 * noise.noise((p.y * 22 + sd, p.z * 22, 2.)) - .008) * min(1, (1 - t) * 3); v.append(tuple(p))
        for q in range(Q):
            A = b if q == 0 else e + (q - 1) * k; B = e + q * k
            f.extend([(A + j, A + (j + 1) % k, B + (j + 1) % k, B + j) if sg > 0 else (A + (j + 1) % k, A + j, B + j, B + (j + 1) % k) for j in range(k)])
    if left < 1: cap(n * k if fromgerm else 0, 0, 1 if fromgerm else -1)
    x0 = (min(p[0] for p in v) + max(p[0] for p in v)) / 2; return [(x - x0, y, z) for x, y, z in v], f
def ricemat(made):
    P = {"raw": dict(clear=(.84, .81, .72), chalk=(.94, .93, .89), rad_=(1., .90, .74), sc=.08, tr=.20, lo=.20, hi=.36, a=.56, b=.80), "parboiled": dict(clear=(.89, .475, .13), chalk=(.93, .655, .30), rad_=(1., .65, .30), sc=.06, tr=.32, lo=.14, hi=.28, a=.62, b=.90)}[made]
    m = bpy.data.materials.new("rice"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; s = n["Principled BSDF"].inputs
    tc = n.new("ShaderNodeTexCoord"); oi = n.new("ShaderNodeObjectInfo"); sv = n.new("ShaderNodeVectorMath"); sv.operation = "SCALE"; sv.inputs[0].default_value = (37, 11, 5); l.new(oi.outputs["Random"], sv.inputs["Scale"]); ad = n.new("ShaderNodeVectorMath"); ad.operation = "ADD"; l.new(tc.outputs["Object"], ad.inputs[0]); l.new(sv.outputs[0], ad.inputs[1])
    def nz(scale, detail, vec=None): t = n.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = scale; t.inputs["Detail"].default_value = detail; l.new(vec or ad.outputs[0], t.inputs[0]); return t.outputs[0]
    def mr(x, a, b, c, d): r = n.new("ShaderNodeMapRange"); [setattr(r.inputs[i], "default_value", q) for i, q in zip((1, 2, 3, 4), (a, b, c, d))]; l.new(x, r.inputs[0]); return r.outputs[0]
    ch = mr(nz(3.6, 4), P["a"], P["b"], 0, 1); mix = n.new("ShaderNodeMix"); mix.data_type = "RGBA"; l.new(ch, mix.inputs[0]); mix.inputs[6].default_value = (*P["clear"], 1); mix.inputs[7].default_value = (*P["chalk"], 1); hv = n.new("ShaderNodeHueSaturation"); l.new(mix.outputs[2], hv.inputs["Color"]); l.new(mr(oi.outputs["Random"], 0, 1, .93, 1.06), hv.inputs["Value"]); l.new(hv.outputs[0], s["Base Color"])
    s["Subsurface Weight"].default_value = 1; s["Subsurface Radius"].default_value = P["rad_"]; s["Subsurface Scale"].default_value = P["sc"]; s["IOR"].default_value = 1.5; l.new(mr(ch, 0, 1, P["tr"], .02), s["Transmission Weight"]); l.new(mr(nz(26, 5), .3, .7, P["lo"], P["hi"]), s["Roughness"])
    st = n.new("ShaderNodeMapping"); st.inputs["Scale"].default_value = (5, 46, 46); l.new(ad.outputs[0], st.inputs[0]); bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .14; bp.inputs["Distance"].default_value = .004; l.new(nz(2.6, 6, st.outputs[0]), bp.inputs["Height"]); l.new(bp.outputs[0], s["Normal"]); return m
def huskmat():
    m = bpy.data.materials.new("husk"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; s = n["Principled BSDF"].inputs; oi = n.new("ShaderNodeObjectInfo"); tc = n.new("ShaderNodeTexCoord"); mp = n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (7, 60, 60); l.new(tc.outputs["Object"], mp.inputs[0]); a = n.new("ShaderNodeTexNoise"); a.inputs["Scale"].default_value = 2.4; a.inputs["Detail"].default_value = 7; l.new(mp.outputs[0], a.inputs[0])
    r = n.new("ShaderNodeValToRGB"); r.color_ramp.elements[0].position = .3; r.color_ramp.elements[0].color = (.44, .23, .06, 1); r.color_ramp.elements[1].position = .72; r.color_ramp.elements[1].color = (.86, .60, .22, 1); l.new(a.outputs[0], r.inputs[0]); hv = n.new("ShaderNodeHueSaturation"); q = n.new("ShaderNodeMapRange"); q.inputs[3].default_value = .8; q.inputs[4].default_value = 1.15; l.new(oi.outputs["Random"], q.inputs[0]); l.new(q.outputs[0], hv.inputs["Value"]); l.new(r.outputs[0], hv.inputs["Color"]); l.new(hv.outputs[0], s["Base Color"]); s["Roughness"].default_value = .55; s["Subsurface Weight"].default_value = .25; s["Subsurface Scale"].default_value = .05; b = n.new("ShaderNodeBump"); b.inputs["Strength"].default_value = .6; b.inputs["Distance"].default_value = .012; l.new(a.outputs[0], b.inputs["Height"]); l.new(b.outputs[0], s["Normal"]); return m
def cloth():
    """Deep green handloom: a real weave, so the light catches threads."""
    m = bpy.data.materials.new("cloth"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; s = n["Principled BSDF"].inputs; g = n.new("ShaderNodeNewGeometry"); sp = n.new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Position"], sp.inputs[0])
    def M_(op, a, b=None): x = n.new("ShaderNodeMath"); x.operation = op; [l.new(q, x.inputs[i]) if hasattr(q, "node") else setattr(x.inputs[i], "default_value", q) for i, q in enumerate((a, b)) if q is not None]; return x.outputs[0]
    F = 2 * pi / .11; wx, wy = M_("SINE", M_("MULTIPLY", sp.outputs[0], F)), M_("SINE", M_("MULTIPLY", sp.outputs[1], F)); hx, hy = M_("SINE", M_("MULTIPLY", sp.outputs[0], F / 2)), M_("SINE", M_("MULTIPLY", sp.outputs[1], F / 2)); wv = M_("ADD", M_("MULTIPLY", M_("ABSOLUTE", hx), M_("ABSOLUTE", hy)), M_("MULTIPLY", M_("MULTIPLY", wx, wy), .18))
    nt = n.new("ShaderNodeTexNoise"); nt.inputs["Scale"].default_value = 1.3; nt.inputs["Detail"].default_value = 8; l.new(g.outputs["Position"], nt.inputs[0]); mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"; l.new(M_("ADD", M_("MULTIPLY", wv, .55), M_("MULTIPLY", nt.outputs[0], .45)), mx.inputs[0]); mx.inputs[6].default_value = (.003, .024, .012, 1); mx.inputs[7].default_value = (.018, .105, .046, 1); l.new(mx.outputs[2], s["Base Color"]); s["Roughness"].default_value = .85; s["Sheen Weight"].default_value = 0; s["Specular IOR Level"].default_value = .1
    b = n.new("ShaderNodeBump"); b.inputs["Strength"].default_value = .8; b.inputs["Distance"].default_value = .02; l.new(wv, b.inputs["Height"]); l.new(b.outputs[0], s["Normal"]); return m
CAM = {"d": ((0, -17.5, 6.4), (0, 1.6, 2.55), 27, False, 17.0), "p": ((0, -17.5, 6.4), (0, 1.4, 4.1), 34, True, 17.0)}
def height(x, y, wide):   # a long low heap with a soft crest; it slopes toward the camera
    d = max(0., 1 - ((x / wide) ** 2)); return max(0., 2.5 * d ** .8 * math.exp(-((y - 2.2) / 2.9) ** 2) - .12 + .16 * noise.noise((x * .5, y * .5, 1)))
def build(q):
    reset(); hk = q["kind"] == "paddy"; kind = q.get("rice", "ir64"); m = huskmat() if hk else ricemat(q.get("made", "raw")); phone = q["cam"] == "p"; wide = q.get("wide", 9. if phone else 15.); br = q.get("broken", 5) / 100
    c = add("cloth", [(-70, -30, 0), (70, -30, 0), (70, 90, 0), (-70, 90, 0)], [(0, 1, 2, 3)], cloth())
    N_ = 60; g = [(-wide * 1.2 + 2.4 * wide * i / N_, -7 + 17 * j / N_, height(-wide * 1.2 + 2.4 * wide * i / N_, -7 + 17 * j / N_, wide) - .42) for j in range(N_ + 1) for i in range(N_ + 1)]; core = add("core", g, [(j * (N_ + 1) + i, j * (N_ + 1) + i + 1, (j + 1) * (N_ + 1) + i + 1, (j + 1) * (N_ + 1) + i) for j in range(N_) for i in range(N_)], mat("dark", (.40, .37, .30) if q.get("made") != "parboiled" and not hk else (.24, .13, .035), .9), True)
    whole = [add(f"w{i}", *grain(i + 1, kind, 1., True, hk), m, True, 1.1, False) for i in range(16)]; piece = [add(f"b{i}", *grain(60 + i, kind, .22 + .045 * i), m, True, .5, False) for i in range(12)]; G = []; HI = {}
    for i, o in enumerate(whole): HI[o.data.name] = add(f"wl{i}", *grain(i + 1, kind, 1., False, hk), m, False, 1., False).data
    for i, o in enumerate(piece): HI[o.data.name] = add(f"bl{i}", *grain(60 + i, kind, .22 + .045 * i, False), m, False, 1., False).data
    share = br / (br + (1 - br) * .47) if br < 1 else 1.   # broken is a share of the weight, so more pieces than that by number
    n = q.get("n", 6200); tries = 0
    while len(G) < n and tries < n * 30:
        tries += 1; x, y = R.uniform(-wide, wide), R.uniform(-4.2, 3.9); h = height(x, y, wide)
        if h < .05 and R.random() > .10 * math.exp(-max(0, abs(x) - wide * .8)) * (1 if y < 2 else .2): continue
        e = .12; nx = -(height(x + e, y, wide) - height(x - e, y, wide)) / (2 * e); ny = -(height(x, y + e, wide) - height(x, y - e, wide)) / (2 * e); up = Vector((nx, ny, 1)).normalized()
        s = R.choice(piece) if (not hk and R.random() < share) else R.choice(whole); o = bpy.data.objects.new("g", s.data); lay = R.choice((-.24, -.12, 0., .10)) if h > .05 else 0
        o.location = (x, y, max(h, 0)) ; o.location = Vector(o.location) + up * (lay + .085); yaw = R.uniform(0, 2 * pi); t = up.to_track_quat("Z", "Y").to_matrix().to_4x4(); tl = .30 if h > .05 else .03
        rot = t @ Matrix.Rotation(yaw, 4, "Z") @ Matrix.Rotation(R.gauss(0, tl), 4, "Y") @ Matrix.Rotation(R.uniform(-.5, .5), 4, "X"); o.rotation_euler = rot.to_euler(); col.objects.link(o); G.append(o)
    key = os.path.join(OUT, "heap-%s-%s-%s-%d.npz" % (kind if not hk else "husk", q.get("broken", 5), q["cam"], len(G)))
    if os.path.exists(key):   # the same heap settles once, then every picture of it uses the same places
        A = np.load(key)["m"]
        for o, a in zip(G, A): o.matrix_world = Matrix(a.tolist())
        P = [Matrix(a.tolist()) for a in A]
    elif q.get("phys", True):
        bpy.ops.rigidbody.world_add(); w = sc.rigidbody_world; w.substeps_per_frame = 4; w.solver_iterations = 8; F = q.get("frames", 24); w.point_cache.frame_start = 1; w.point_cache.frame_end = F; sc.frame_start = 1; sc.frame_end = F; cl = bpy.data.collections.new("rb"); w.collection = cl
        full = [o.data for o in G]
        for o in G: o.data = HI[o.data.name]
        for o in [c, core] + G: cl.objects.link(o)
        bpy.context.view_layer.update()
        if G[0].rigid_body is None:   # one call for all of them; one call each takes minutes
            for o in [c, core] + G: o.select_set(True)
            bpy.context.view_layer.objects.active = G[0]; bpy.ops.rigidbody.objects_add(type="ACTIVE")
        for o in [c, core] + G:
            b = o.rigid_body; act = o not in (c, core); b.type = "ACTIVE" if act else "PASSIVE"; b.collision_shape = "CONVEX_HULL" if act else "MESH"; b.friction = .75; b.restitution = 0; b.collision_margin = 0
            if act: b.linear_damping = .5; b.angular_damping = .6; b.mass = .02
        log("ready to settle")
        for f in range(1, F + 1): sc.frame_set(f)
        dg = bpy.context.evaluated_depsgraph_get(); P = [o.evaluated_get(dg).matrix_world.copy() for o in G]; bpy.ops.rigidbody.world_remove()
        for o, p, d in zip(G, P, full): o.data = d; o.matrix_world = p
        np.savez_compressed(key, m=np.array([[list(r) for r in p] for p in P], np.float32))
    for o, p in zip(G, P if G else []):
        x, y, z = p.translation; o.hide_render = z > max(height(x, y, wide), 0) + .42 or z < -.1
    log("grains", len(G)); hdri("none", 0, 0); sc.world.node_tree.nodes["Background"].inputs[0].default_value = (1, .96, .88, 1); sc.world.node_tree.nodes["Background"].inputs[1].default_value = .10
    area((-10, -11, 12), (0, 0, 1), 5900, (1, .93, .81), 2.2, 2.2, 0); area((-14, 10, 7), (0, 1, 1.4), 2600, (1, .88, .68), 3, 3, 0); area((12, -8, 7), (0, 0, 1), 420, (1, .98, .93), 8, 6, 0)
    w = bpy.data.materials.new("back"); w.use_nodes = True; n, l = w.node_tree.nodes, w.node_tree.links; g = n.new("ShaderNodeNewGeometry"); sp = n.new("ShaderNodeSeparateXYZ"); l.new(g.outputs["Position"], sp.inputs[0]); r = n.new("ShaderNodeMapRange"); r.inputs[1].default_value = -4; r.inputs[2].default_value = 12; l.new(sp.outputs[2], r.inputs[0]); cr = n.new("ShaderNodeValToRGB"); cr.color_ramp.elements[0].color = (.020, .120, .058, 1); cr.color_ramp.elements[1].color = (.006, .046, .024, 1); l.new(r.outputs[0], cr.inputs[0]); e = n.new("ShaderNodeEmission"); l.new(cr.outputs[0], e.inputs[0]); l.new(e.outputs[0], n["Material Output"].inputs[0])
    add("back", [(-90, 12, -20), (90, 12, -20), (90, 12, 60), (-90, 12, 60)], [(0, 1, 2, 3)], w); bk = bpy.data.objects["back"]; bk.visible_diffuse = bk.visible_glossy = bk.visible_transmission = False
    loc, aim, fov, vert, fd = CAM[q["cam"]]; o = camera(loc, aim, fov, vert, q.get("shift", (0, 0))); cd = o.data; cd.dof.use_dof = True; cd.dof.focus_distance = fd; cd.dof.aperture_fstop = q.get("f", .35); cd.lens_unit = "FOV"; shoot(q)
run(build)
