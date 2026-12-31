"""Dhanora Rice, second look: three sacks at one true scale, and a yard where every container of the order can be counted. 1 unit = 1 m.
entries {kind:sacks|yard, cam:d|p, n?, w,h,spp,out}"""
src = open(D + "/sacks.py", encoding="utf8").read(); exec(compile(src[:src.rindex("run(lambda")], "sacks", "exec"))
def cyc(z=6., depth=9., s=1.):
    """One green sweep of studio paper: floor and wall with no corner between them."""
    m = mat("paper", (.016, .115, .055), .95); m.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = .15; P = [(-9 * s, 0), (depth * s, 0)] + [((depth + z * .5 * math.sin(a)) * s, (z * .5 - z * .5 * math.cos(a)) * s) for a in [pi / 2 * i / 24 for i in range(1, 25)]] + [((depth + z * .5) * s, 60 * s)]; X = 60 * s
    add("cyc", [(x, y, zz) for y, zz in P for x in (-X, X)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(P) - 1)], m, True, 3.)
def heavy(o, kg):
    """Rice is heavy: the foot spreads, the shoulders slump, and the sewn edge lies nearly straight."""
    w, h, t, _ = SIZE[kg]; me = o.data = o.data.copy(); P = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", P); P = P.reshape(-1, 3); H = P[:, 2].max(); u = np.clip(P[:, 2] / H, 0, 1)
    P[:, 0] *= 1 + .10 * np.exp(-((u - .16) / .22) ** 2) - .045 * np.exp(-((u - .80) / .14) ** 2); P[:, 1] *= 1.28 - .62 * u ** 1.6; top = u > .86; k = .90 * H; P[:, 2] = np.where(P[:, 2] > k, k + (P[:, 2] - k) * .42, P[:, 2]); P[:, 1] += .030 * h * np.sin(u * 2.4) ** 2 * np.sin(P[:, 0] / w * 5 + kg); me.vertices.foreach_set("co", P.ravel()); me.update(); return o
def sacks(q):
    reset(); SHAPE.clear(); v = q["cam"] == "p"; cyc(s=.55); S = []
    place = {50: ((-.92, .06, 0), 4), 25: ((-.04, .02, 0), -3), 5: ((.62, -.06, 0), -9)} if not v else {50: ((-.25, .34, 0), 5), 25: ((.27, .10, 0), -5), 5: ((-.13, -.30, 0), 6)}
    for i, kg in enumerate((50, 25, 5)):
        o = heavy(filled(kg, i), kg); col.objects.link(o); st = stitch(o, kg); loc, rz = place[kg]
        for x in (o, st):
            if x: x.location = loc; x.rotation_euler = (rad(-6), 0, rad(rz))
        S.append(o)
    five = S[2]
    for (x, y), rz, lay in ((((.95, .07), 12, 0), ((1.26, -.02), -14, 0)) if not v else (((.16, -.27), -11, 0),)): s = inst(five, (x, y, 0), rad(rz)); s.rotation_euler = (rad(-7), 0, rad(rz)); s["more"] = 1
    # a little rice on the floor, so the scale can be felt
    hdri("none", .10, 0, (1, .97, .9)); area((-2.4, -3.0, 3.3), (0, 0, .4), 430, (1, .93, .81), .8, .8, 0); area((3.2, -2.2, 2.0), (0, 0, .4), 95, (.95, 1, .97), 1.6, 2.2, 0); area((-2.6, 2.4, 2.4), (0, .1, .6), 190, (1, .90, .72), .8, 1.4, 0)
    if v: c = camera((0, -6.2, .86), (0, 0, .86), 26.5, True)
    else: c = camera((.13, -6.2, 1.06), (.13, 0, .98), 22.5, True)
    c.data.dof.use_dof = True; c.data.dof.focus_distance = 6.2; c.data.dof.aperture_fstop = 1.8; shoot(q)
    # where every point of each sack is on its flat cloth, so a name can be printed on it
    c.data.dof.use_dof = False
    for x in list(sc.objects):
        if x.type in ("LIGHT",): x.hide_render = True
        if x.type == "MESH" and x not in S:
            b = bpy.data.materials.new("k"); b.use_nodes = True; n = b.node_tree.nodes; e = n.new("ShaderNodeEmission"); e.inputs[0].default_value = (0, 0, 0, 1); b.node_tree.links.new(e.outputs[0], n["Material Output"].inputs[0])
            if x.name.startswith("stitch"): x.hide_render = True
            else: x.data = x.data.copy(); x.data.materials.clear(); x.data.materials.append(b)
    for i, o in enumerate(S):
        m = bpy.data.materials.new("uvm"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; u = n.new("ShaderNodeUVMap"); u.uv_map = "uv"; s = n.new("ShaderNodeSeparateXYZ"); l.new(u.outputs[0], s.inputs[0]); cb = n.new("ShaderNodeCombineXYZ"); l.new(s.outputs[0], cb.inputs[0]); l.new(s.outputs[1], cb.inputs[1]); cb.inputs[2].default_value = (i + 1) / 3; e = n.new("ShaderNodeEmission"); l.new(cb.outputs[0], e.inputs[0]); l.new(e.outputs[0], n["Material Output"].inputs[0]); o.data = o.data.copy(); o.data.materials.clear(); o.data.materials.append(m)
    sc.world = None; e2 = dict(q); e2.update(out=q["out"] + "-uv", spp=1, w=q["w"] * 3 // 4, h=q["h"] * 3 // 4); sc.cycles.pixel_filter_type = "BOX"; sc.cycles.filter_width = .01; shoot(e2)
    a, ch = readexr(os.path.join(OUT, "exr", e2["out"], "x.exr")); r = np.nan_to_num(a[..., [ch.index("a." + k) for k in "RGB"]]); b = np.rint(np.clip(r[..., 2], 0, 1) * 3) / 3; U = np.rint(np.clip(r[..., 0], 0, 1) * 65535).astype(np.uint32); V = np.rint(np.clip(r[..., 1], 0, 1) * 65535).astype(np.uint32)
    f = lambda c: np.stack([c >> 8, c & 255, (b * 255).astype(np.uint32)], 2).astype(np.uint8); write(os.path.join(OUT, q["out"] + "-uv.png"), np.concatenate([f(U), f(V)], 1))
CW, CH_, CL = 2.44, 2.59, 6.06
def parts(open_=False):
    """A twenty-foot box seen from its doors."""
    paint, dark = mat("gold", (.80, .43, .055), .46, .05, bump=.10, bs=9), mat("steel", (.32, .33, .32), .38, .7); seal = mat("seal", (.012, .012, .012), .8); O = []
    def b(x0, x1, y0, y1, z0, z1, m, bev=.008): o = box(x0, x1, y0, y1, z0, z1, m, bev); O.append(o); return o
    hw = CW / 2; 
    for x in (-hw, hw - .13): b(x, x + .13, -.02, .14, 0, CH_, paint)
    b(-hw, hw, -.02, .14, 0, .16, paint); b(-hw, hw, -.02, .14, CH_ - .13, CH_, paint)
    for x in (-hw, hw - .17):
        for z in (0, CH_ - .12): b(x - .004, x + .174, -.035, .15, z, z + .12, dark, .012)
    pts = []; n = 21
    for i in range(n * 4 + 1): r = i % 4; pts.append((.14 + (CL - .2) * i / (n * 4), 0 if r in (0, 1) else .036))
    for sg in (-1, 1): m_ = len(pts); O.append(add("side", [(sg * (hw - .01 - d), y, .1) for y, d in pts] + [(sg * (hw - .01 - d), y, CH_ - .08) for y, d in pts], [(i, i + 1, m_ + i + 1, m_ + i) for i in range(m_ - 1)], paint))
    b(-hw + .02, hw - .02, .1, CL, CH_ - .05, CH_ - .02, paint, 0); b(-hw + .02, hw - .02, .1, CL, .10, .16, mat("ply", (.40, .24, .12), .6), 0); b(-hw + .02, hw - .02, CL - .06, CL, .1, CH_ - .05, paint, 0)
    lw = hw - .135
    for sg in (-1, 1):
        L = []; k = 5; pr = []
        for i in range(k * 4 + 1): r = i % 4; pr.append((.03 + (lw - .06) * i / (k * 4), 0 if r in (0, 1) else .034))
        zz0, zz1 = .17, CH_ - .14; m_ = len(pr); L.append(add("leaf", [(x, d, zz0) for x, d in pr] + [(x, d, zz1) for x, d in pr], [(i, i + 1, m_ + i + 1, m_ + i) for i in range(m_ - 1)], paint)); L.append(add("leafb", [(.0, .05, zz0), (lw, .05, zz0), (lw, .05, zz1), (.0, .05, zz1)], [(0, 1, 2, 3)], paint))
        for x0, x1, z0, z1 in ((0, .05, zz0, zz1), (lw - .05, lw, zz0, zz1), (0, lw, zz0, zz0 + .07), (0, lw, zz1 - .07, zz1)): L.append(box(x0, x1, -.012, .05, z0, z1, paint, .005))
        L.append(box(lw - .004, lw + .01, -.016, .05, zz0, zz1, seal, 0))
        for x in (lw * .30, lw * .74):
            L.append(tube([(x, -.055, .10), (x, -.055, CH_ - .07)], .017, dark, 12))
            for z in (.24, .82, 1.72, CH_ - .24): L.append(box(x - .05, x + .05, -.075, 0, z - .03, z + .03, dark, .008))
            L.append(tube([(x, -.075, 1.10), (x - .30, -.082, 1.08)], .012, dark, 8)); L.append(box(x - .36, x - .24, -.09, -.02, 1.045, 1.115, dark, .006))
        for z in (.42, .98, 1.56, 2.12): L.append(box(-.035, .05, -.04, .03, z - .05, z + .05, paint, .006))
        a = (rad(-112) if open_ else 0); M_ = Matrix.Translation((sg * (hw - .13), -.03 if open_ else 0, 0)) @ Matrix.Rotation(a * -sg, 4, "Z") @ (Matrix.Identity(4) if sg < 0 else Matrix.Scale(-1, 4, (1, 0, 0)))
        for o in L: o.matrix_world = M_ @ o.matrix_world; O.append(o)
    return O
def yard(q):
    reset(); SHAPE.clear(); n = q["n"]; v = q["cam"] == "p"; across = min(n, 5) if not v else (1 if n == 1 else 2 if n <= 4 else 3 if n <= 9 else 4); tiers = math.ceil(n / across); sx = CW + .16
    first = parts(True); shut = parts(False) if n > 1 else []; cx = sorted([(i - (across - 1) / 2) * sx for i in range(across)], key=lambda x: (abs(x), x)); C = [(cx[i % across], (i // across) * (CH_ + .02)) for i in range(n)]
    for o in first: o.matrix_world = Matrix.Translation((C[0][0], 0, 0)) @ o.matrix_world
    for x, z in C[2:]:
        for o in shut: p = bpy.data.objects.new("c", o.data); p.matrix_world = Matrix.Translation((x, R.uniform(-.03, .03) if 0 else 0, z)) @ o.matrix_world; [setattr(p.modifiers.new("b", "BEVEL"), "width", md.width) for md in o.modifiers if md.type == "BEVEL"]; col.objects.link(p)
    if n > 1:
        for o in shut: o.matrix_world = Matrix.Translation((C[1][0], 0, C[1][1])) @ o.matrix_world
    s0 = heavy(filled(50), 50); r = R.uniform; g = SIZE[50]
    for k in range(9):   # weight fills it before space does, so the load stops short of the roof
        for i in range(4):
            for y in range(2): s = inst(s0, (0, 0, 0)); s.matrix_world = Matrix.Translation((C[0][0] + (i - 1.5) * .565 + r(-.012, .012), .34 + y * .92 + r(-.03, .03) + .10 * (k % 2), .17 + .176 * (k + .5))) @ Matrix.Rotation(r(-.04, .04), 4, "Z") @ Matrix.Rotation(rad(-90), 4, "X") @ Matrix.Rotation(pi if (i + k) % 2 else 0, 4, "Z") @ Matrix.Translation((0, 0, -.45))
    H = tiers * (CH_ + .02); W = across * sx; fh = max(H / .41, W * 1.16 / 1.78, 7.0) if not v else max(H / .42, W * 1.22 / .463, 7.4); k = fh / 6
    cyc(s=2.4 * max(1, k * .7)); hdri("none", .12, 0, (1, .97, .9)); area((-7 * k, -9 * k, 9 * k), (0, 0, H * .4), 2700 * k * k, (1, .93, .81), 2.4 * k, 2.4 * k, 0); area((8 * k, -7 * k, 5 * k), (0, 0, H * .4), 760 * k * k, (.95, 1, .97), 5 * k, 5 * k, 0); area((-7 * k, 8 * k, 8 * k), (0, 2, H), 1500 * k * k, (1, .9, .72), 3 * k, 3 * k, 0); point((C[0][0], .5, 2.2), 34, (1, .92, .78), .12, 0)
    base = .12 if not v else .20; d = fh / 2 / math.tan(rad(9)); z = fh * (.5 - base); camera((-d * .13, -d, fh * .30), (0, 0, z), 18, True); shoot(q)
run(lambda q: {"sacks": sacks, "yard": yard}[q["kind"]](q))
