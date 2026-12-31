"""Dhanora Rice: sacks, the container and the ship. 1 unit = 1 m. entries {kind:sack|box|ship, size?, cam:d|p, full?, ids?, w,h,spp,out}"""
exec(compile(open(D + "/base.py", encoding="utf8").read(), "base", "exec"))
SIZE = {5: (.24, .38, .075, "poly"), 25: (.47, .76, .13, "poly"), 50: (.58, .96, .17, "jute")}
def weave(kind, tint=1.):
    """Woven sacking: threads that really go over and under."""
    n0 = "sack" + kind; c = (.80, .78, .73) if kind == "poly" else (.50, .355, .20); m = mat(n0, c, .48 if kind == "poly" else .95); n, l = m.node_tree.nodes, m.node_tree.links; b = n["Principled BSDF"]
    if n.get("wv"): return m
    uv = n.new("ShaderNodeUVMap"); uv.name = "wv"; uv.uv_map = "uv"; sp = n.new("ShaderNodeSeparateXYZ"); l.new(uv.outputs[0], sp.inputs[0]); F = (150 if kind == "poly" else 105); H = []
    def math_(op, a, b_=None):
        q = n.new("ShaderNodeMath"); q.operation = op
        for i, x in enumerate((a, b_)):
            if x is None: continue
            if isinstance(x, (int, float)): q.inputs[i].default_value = x
            else: l.new(x, q.inputs[i])
        return q.outputs[0]
    U = math_("MULTIPLY", sp.outputs[0], F * pi); V = math_("MULTIPLY", sp.outputs[1], F * pi * 1.6); su, sv = math_("SINE", U), math_("SINE", V); chk = math_("MULTIPLY", math_("SINE", math_("MULTIPLY", sp.outputs[0], F * pi)), math_("SINE", math_("MULTIPLY", sp.outputs[1], F * pi * 1.6)))
    th = math_("ADD", math_("MULTIPLY", math_("ABSOLUTE", su), math_("GREATER_THAN", chk, 0)), math_("MULTIPLY", math_("ABSOLUTE", sv), math_("LESS_THAN", chk, 0)))
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 26; nz.inputs["Detail"].default_value = 8; l.new(uv.outputs[0], nz.inputs[0]); mr = n.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = .72 if kind == "jute" else .9; mr.inputs["To Max"].default_value = 1.2 if kind == "jute" else 1.04; l.new(nz.outputs[0], mr.inputs[0]); dk = n.new("ShaderNodeMapRange"); dk.inputs["To Min"].default_value = .55 if kind == "jute" else .82; l.new(th, dk.inputs[0]); f = math_("MULTIPLY", mr.outputs[0], dk.outputs[0]); mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1; mx.inputs[6].default_value = (*c, 1); l.new(f, mx.inputs[7]); l.new(mx.outputs[2], b.inputs["Base Color"])
    bp = n.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = .5 if kind == "jute" else .22; bp.inputs["Distance"].default_value = .0012; l.new(th, bp.inputs["Height"]); l.new(bp.outputs[0], b.inputs["Normal"]); return m
SHAPE = {}
def filled(kg, seed=0, frames=46):
    """Two sheets sewn together and filled: the creases come from the cloth, nobody drew them."""
    if (kg, seed) in SHAPE: return SHAPE[kg, seed]
    w, h, t, kind = SIZE[kg]; nx, ny = 46, int(46 * h / w); v, f, uv = [], [], []; idx = {}
    for s in (0, 1):
        for j in range(ny + 1):
            for i in range(nx + 1):
                e = i in (0, nx) or j in (0, ny)
                if s and e: idx[s, i, j] = idx[0, i, j]; continue
                idx[s, i, j] = len(v); x, z = (i / nx - .5) * w * 1.09, (j / ny - .5) * h * 1.10; v.append((x, (-.004 if s == 0 else .004) * (0 if e else 1) + .0015 * noise.noise((x * 9, z * 9, seed)), z))
    for s in (0, 1):
        for j in range(ny):
            for i in range(nx): q = (idx[s, i, j], idx[s, i + 1, j], idx[s, i + 1, j + 1], idx[s, i, j + 1]); f.append(q if s == 0 else q[::-1]); uv.append([(a / nx, b / ny) for a, b in ((i, j), (i + 1, j), (i + 1, j + 1), (i, j + 1))][:: 1 if s == 0 else -1])
    o = add("cloth", v, f, weave(kind), True, 3.); L = o.data.uv_layers.new(name="uv"); [setattr(L.data[k * 4 + c], "uv", uv[k][c]) for k in range(len(f)) for c in range(4)]
    top = o.vertex_groups.new(name="pin"); md = o.modifiers.new("c", "CLOTH"); c = md.settings; c.quality = 8; c.mass = .12; c.tension_stiffness = c.compression_stiffness = 26; c.shear_stiffness = 14; c.bending_stiffness = .9 if kind == "poly" else 1.6; c.use_pressure = True; c.uniform_pressure_force = 4.6 * (.13 / t) ** .3; c.use_pressure_volume = True; c.target_volume = w * h * t * .80; c.pressure_factor = 1; c.effector_weights.gravity = .22; c.air_damping = 4; md.collision_settings.use_collision = False; md.collision_settings.use_self_collision = False
    sc.frame_start = 1; sc.frame_end = frames; md.point_cache.frame_end = frames
    for i in range(1, frames + 1): sc.frame_set(i)
    me = bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.shade_smooth(); bpy.data.objects.remove(o); P = np.empty(len(me.vertices) * 3, np.float32); me.vertices.foreach_get("co", P); P = P.reshape(-1, 3); P -= (P.max(0) + P.min(0)) / 2; P[:, 2] -= P[:, 2].min(); b0 = .085 * h; P[:, 2] = np.where(P[:, 2] < b0, b0 * .7 + P[:, 2] * .3, P[:, 2]) - b0 * .7; log("sack", kg, "is", P.max(0) - P.min(0)); me.vertices.foreach_set("co", P.ravel()); me.update()
    q = bpy.data.objects.new(f"sack{kg}", me); s = q.modifiers.new("s", "SUBSURF"); s.levels = s.render_levels = 1; SHAPE[kg, seed] = q; return q
def stitch(o, kg):
    """The chain stitch along the top."""
    w, h, t, k = SIZE[kg]; me = o.data; P = [v.co for v in me.vertices]; zt = max(p.z for p in P); m = mat("thread", (.62, .07, .05) if k == "poly" else (.75, .70, .58), .9); parts = []; y0 = sorted(P, key=lambda p: -p.z)[:40]; yy = sum(p.y for p in y0) / 40
    for i in range(int(w / .011)):
        x = -w * .5 + .011 * i; col_ = [p for p in P if abs(p.x - x) < .014]; zl = max((p.z for p in col_), default=0); near = [p for p in col_ if zl - .075 < p.z < zl - .012 and p.y < yy + .02 and abs(x) < w * .46]
        if near: p = min(near, key=lambda q: abs(q.z - (zl - .035))); parts.append(tubev([(x - .004, p.y - .0035, p.z), (x, p.y - .006, p.z + .002), (x + .0045, p.y - .0035, p.z)], .0016, 6))
    return merge("stitch", parts, m) if parts else None
def uvpass(q, o):
    """Where every point of the sack is on the flat cloth, so a name can be printed on it."""
    m = bpy.data.materials.new("uvm"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); u = n.new("ShaderNodeUVMap"); u.uv_map = "uv"; g = n.new("ShaderNodeNewGeometry"); e = n.new("ShaderNodeEmission"); c = n.new("ShaderNodeCombineXYZ"); s = n.new("ShaderNodeSeparateXYZ"); l.new(u.outputs[0], s.inputs[0]); l.new(s.outputs[0], c.inputs[0]); l.new(s.outputs[1], c.inputs[1]); c.inputs[2].default_value = 1; l.new(c.outputs[0], e.inputs[0]); k = n.new("ShaderNodeOutputMaterial"); l.new(e.outputs[0], k.inputs[0])
    keep = {}
    for x in sc.objects:
        if x.type in ("MESH", "CURVE") and x != o: keep[x] = x.hide_render; x.hide_render = True
    old = o.data.materials[0]; o.data.materials[0] = m; w = sc.world; sc.world = None; e2 = dict(q); e2.update(out=q["out"] + "-uv", w=q["w"] // 3, h=q["h"] // 3, spp=32, linear=1); r = shoot(e2); (r.astype(np.float16)).tofile(os.path.join(OUT, q["out"] + "-uv.bin")); o.data.materials[0] = old; sc.world = w; [setattr(x, "hide_render", v) for x, v in keep.items()]
def sack(q):
    reset(); SHAPE.clear(); kg = q["size"]; o = filled(kg); w, h, t, kind = SIZE[kg]; col.objects.link(o); o.rotation_euler = (rad(-5), 0, 0); st = stitch(o, kg); st and setattr(st, "rotation_euler", (rad(-5), 0, 0))
    fl = mat("floor", (.30, .29, .27), .7, tex="concrete_floor_02", ts=.8, tint=.42); add("floor", [(-9, -6, .004), (9, -6, .004), (9, 9, .004), (-9, 9, .004)], [(0, 1, 2, 3)], fl)
    for i in range(46 if kg > 5 else 60):   # the rest of the lot, out of focus behind
        s = inst(o, (R.uniform(-3.4, 3.4), 0, 0)); r = i // 12; s.location = (-3.0 * w * 2.2 + (i % 12) * w * 1.13 + R.uniform(-.02, .02), .75 + h * .2 + R.uniform(-.03, .03), r * t * 1.12 + t * .5); s.rotation_euler = (rad(90) + R.uniform(-.05, .05), R.uniform(-.05, .05), R.uniform(-.06, .06)); s.location.y += h
    hdri("none", .05, 0, (1, 1, 1)); area((-1.6, -1.5, 2.2), (0, 0, h * .5), 74, (1, .94, .84), .9, .9, 0); area((2.4, -.6, 1.2), (0, 0, h * .5), 16, (.72, .84, 1), .6, 1.6, 0); area((.6, 2.6, 2.6), (0, .6, .5), 60, (1, .9, .76), 2, .6, 0)
    v = q["cam"] == "p"; k = h * (2.0 if v else 1.42); c = camera((0, -2.6, h * .55), (0, 0, h * (.50 if not v else .52)), 2 * math.degrees(math.atan(k / 2 / 2.6)), True); c.data.dof.use_dof = True; c.data.dof.focus_distance = 2.55; c.data.dof.aperture_fstop = 1.1; shoot(q); uvpass(q, o)
LOAD = {50: (10, 11, .57, .185), 25: (12, 15, .478, .137), 5: (12, 15, .478, .137)}   # bags along, bags high, length and height of one, seen from the side
def boxroom():
    st = mat("wall", (.60, .60, .57), .5, .1, bump=.05, bs=40); pf = mat("ply", (.55, .36, .20), .5, tex="wood_planks", ts=.7, tint=.6); ex = mat("skin", (.05, .16, .24), .42, .2, bump=.06, bs=30); L, W, H = 5.9, 2.35, 2.39; prof = []
    n = 90
    for i in range(n * 4 + 1): x = -L / 2 + L * i / (n * 4); u = (i * 4 / 14) % 4; d = 0 if u < 1.4 else (u - 1.4) / .6 if u < 2 else 1 if u < 3.4 else 1 - (u - 3.4) / .6; prof.append((x, W + .036 * d))
    add("back", [(x, y, 0) for x, y in prof] + [(x, y, H) for x, y in prof], [(i, i + 1, len(prof) + i + 1, len(prof) + i) for i in range(len(prof) - 1)], st, False)
    box(-L / 2, L / 2, 0, W, -.03, 0, pf, 0); box(-L / 2 - .05, L / 2 + .05, .0, W + .05, H, H + .03, st, 0); box(-L / 2 - .05, -L / 2, 0, W, 0, H, st, 0)
    for z0, z1 in ((-.19, -.03), (H + .0, H + .1)): box(-L / 2 - .08, L / 2 + .08, -.06, .02, z0, z1, ex, .006)
    for x in (-L / 2 - .08, L / 2 - .02): box(x, x + .10, -.06, .04, -.19, H + .1, ex, .006); [box(x - .02, x + .12, -.09, .06, z - .06, z + .06, mat("cast", (.10, .11, .11), .5, .6), .01) for z in (-.16, H + .09)]
    for s in (0, 1): d = box(0, 1.15, 0, .05, .02, H - .02, ex, .004); d.matrix_world = Matrix.Translation((L / 2 + .08, 0 if s == 0 else W, 0)) @ Matrix.Rotation(rad(-28 if s == 0 else 24), 4, "Z")
    return L, W, H
def loadup(kg, ids=False):
    a, b, ln, ht = LOAD[kg]; o = filled(25 if kg == 5 else kg); L = 5.9; order = []; n = a * b
    for i in range(a):
        for k in range(b):
            for y in (1, 0): order.append((i, k, y))
    for num, (i, k, y) in enumerate(order):
        r = R.uniform; s = inst(o, (0, 0, 0)); x = -L / 2 + .03 + ln * (i + .5) * (5.72 / (a * ln)); z = .01 + ht * (k + .5) * .985; g = SIZE[25 if kg == 5 else kg]
        s.matrix_world = Matrix.Translation((x + r(-.012, .012), .56 + 1.08 * y + r(-.015, .015), z + r(-.004, .004))) @ Matrix.Rotation(r(-.03, .03) + (pi if (i + k) % 2 else 0), 4, "Z") @ Matrix.Rotation(r(-.02, .02), 4, "Y") @ Matrix.Rotation(rad(90), 4, "X") @ Matrix.Translation((0, 0, -g[1] * .53)); s["n"] = num
        if ids: m = bpy.data.materials.new("id"); m.use_nodes = True; q = m.node_tree.nodes; e = q.new("ShaderNodeEmission"); e.inputs[0].default_value = ((num + 1) / len(order),) * 3 + (1,); m.node_tree.links.new(e.outputs[0], q["Material Output"].inputs[0]); s.data = s.data.copy(); s.data.materials[0] = m
def cbox(q):
    reset(); SHAPE.clear(); L, W, H = boxroom(); q["full"] and loadup(q["size"], q.get("ids")); v = q["cam"] == "p"
    fl = mat("yardfloor", (.32, .31, .29), .8, tex="concrete_floor_02", ts=.4, tint=.5); add("floor", [(-40, -20, -.19), (40, -20, -.19), (40, 40, -.19), (-40, 40, -.19)], [(0, 1, 2, 3)], fl)
    if not q.get("ids"): hdri("kloofendal_48d_partly_cloudy_puresky", .16, 60, (.9, .96, 1.1)); area((-3, -4.5, 4.5), (0, .4, 1.1), 420, (1, .93, .82), 3, 2, 0); area((3.6, -3.4, 1.4), (0, .4, 1), 120, (.85, .92, 1), 1.2, 2.2, 0); area((0, 1.2, 2.34), (0, 1.2, 0), 50, (1, .95, .88), 4.6, .5, 0)
    else: sc.world = None; [setattr(o, "hide_render", True) for o in sc.objects if "n" not in o]
    d = 9.0; camera((.35 if not v else .1, -d, 1.45), (.35 if not v else .1, 0, 1.12 if not v else 1.0), 45 if not v else 40, False); shoot(q)
def ship(q):
    reset(); v = q["cam"] == "p"; hull = mat("hull", (.012, .030, .055), .38, bump=.05, bs=.6); red = mat("boot", (.30, .035, .025), .5); wh = mat("house", (.80, .80, .77), .45); COL = [(.36, .07, .045), (.04, .12, .22), (.42, .20, .05), (.10, .22, .17), (.45, .44, .41), (.16, .17, .18), (.30, .10, .06)]
    L, B = 178, 28; st = []   # hull from sections
    for i in range(41):
        u = i / 40; x = -L / 2 + L * u; w = B / 2 * min(1, (u / .12) ** .5 if u < .12 else 1) * (1 if u < .74 else max(.02, 1 - ((u - .74) / .26) ** 1.9)); fl = 1 + (.5 * max(0, u - .8) / .2 if u > .8 else 0); up = 12.5 + (4.5 * ((u - .86) / .14) ** 1.4 if u > .86 else 0); st.append([(x + (7 * (u - .9) / .1 if u > .9 else 0) * (z / 14), s * w * (.72 + .28 * min(1, (z + 9) / 9)) * (1 if z < 6 else 1 + (fl - 1) * (z - 6) / 8), min(z, up)) for s, z in ((-1, 16), (-1, 9), (-1, 4), (-1, .9), (-1, -4), (-1, -9), (1, -9), (1, -4), (1, .9), (1, 4), (1, 9), (1, 16))])
    vv = [p for s in st for p in s]; k = 12; ff = [(i * k + j, i * k + j + 1, (i + 1) * k + j + 1, (i + 1) * k + j) for i in range(40) for j in range(k - 1)]; o = add("hull", vv, ff, hull, True, .5); o.data.materials.append(red)
    for p in o.data.polygons:
        if p.center.z < 1.2: p.material_index = 1
    add("deck", [(p[0], p[1], min(12.2, p[2])) for s in st for p in (s[0], s[-1])], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(40)], mat("deckm", (.18, .07, .05), .7))
    X0 = -L / 2 + 14; box(X0, X0 + 13, -12, 12, 12.2, 33, wh, .2); box(X0 - 1.5, X0 + 14.5, -14.6, 14.6, 33, 36.2, wh, .2); box(X0 + 14.3, X0 + 14.6, -14, 14, 34.1, 35.5, mat("win", (.01, .015, .02), .1), 0); [box(X0 + 12.9, X0 + 13.1, -11, 11, z, z + 1, mat("win", (.01, .015, .02), .1), 0) for z in (16, 19, 22, 25, 28)]; box(X0 - 9, X0 - 2, -4, 4, 12, 31, mat("fun", (.55, .10, .05), .4), .3); tube([(X0 + 6, 0, 36), (X0 + 6, 0, 46)], .3, wh, 8)
    cw = 6.06; ch = 2.6; cd = 2.44; mesh = None; n = 0; near = []
    def cont():
        P = []; nn = 26; pts = []
        for i in range(nn * 4 + 1): x = -cw / 2 + .12 + (cw - .24) * i / (nn * 4); r = i % 4; pts.append((x, .0 if r in (0, 1) else .05))
        v_, f_ = [], []; m = len(pts)
        for y0, sg in ((-cd / 2, 1), (cd / 2, -1)): b0 = len(v_); v_ += [(x, y0 + sg * d, .1) for x, d in pts] + [(x, y0 + sg * d, ch - .1) for x, d in pts]; f_ += [((b0 + i, b0 + i + 1, b0 + m + i + 1, b0 + m + i) if sg > 0 else (b0 + i + 1, b0 + i, b0 + m + i, b0 + m + i + 1)) for i in range(m - 1)]
        def bx(x0, x1, y0, y1, z0, z1): b0 = len(v_); v_.extend([(x, y, z) for z in (z0, z1) for y in (y0, y1) for x in (x0, x1)]); f_.extend([tuple(b0 + a for a in q_) for q_ in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5))])
        for z0, z1 in ((0, .13), (ch - .13, ch)): bx(-cw / 2, cw / 2, -cd / 2 - .01, -cd / 2 + .06, z0, z1); bx(-cw / 2, cw / 2, cd / 2 - .06, cd / 2 + .01, z0, z1)
        for x in (-cw / 2, cw / 2 - .12): bx(x, x + .12, -cd / 2, cd / 2, .02, ch - .02)
        bx(-cw / 2 + .05, cw / 2 - .05, -cd / 2 + .06, cd / 2 - .06, ch - .05, ch - .02); return v_, f_
    cv, cf = cont(); cms = [mat(f"c{i}", c, .45, .15) for i, c in enumerate(COL)]; base = [add(f"cb{i}", cv, cf, m, False, .7, False) for i, m in enumerate(cms)]
    for a in range(20):
        x = X0 + 19 + a * 6.5 + (a // 2) * 1.0
        if x > L / 2 - 26: break
        hi = [5, 6, 6, 5, 6, 6, 5, 5, 6, 5, 5, 4, 5, 4, 4, 4, 3, 3, 3, 3][a]
        for r in range(11):
            y = (r - 5) * 2.5; top = hi - (R.random() < .3) - (1 if a > 14 and abs(r - 5) > 3 else 0)
            for z in range(top):
                ob = inst(base[R.randrange(7)], (x, y, 13.2 + z * 2.62)); n += 1
                if r == 0: near.append((a, z, ob))
    pick = sorted(near, key=lambda t: (abs(t[0] - 7) + abs(t[1] - 2) * .9, t[0]))[:20]; log("containers", n)
    if q.get("ids"):
        def em(c): m = bpy.data.materials.new("id"); m.use_nodes = True; w_ = m.node_tree.nodes; e = w_.new("ShaderNodeEmission"); e.inputs[0].default_value = (c, c, c, 1); m.node_tree.links.new(e.outputs[0], w_["Material Output"].inputs[0]); return m
        blk = em(0)
        for x in list(sc.objects):
            if x.type == "MESH":
                x.data = x.data.copy(); [x.data.materials.__setitem__(i, blk) for i in range(len(x.data.materials))]
        for i, (_, _, ob) in enumerate(pick): ob.data.materials[0] = em((i + 1) / 21)
        sc.world = None
    else:
        sea = mat("sea", (.004, .022, .030), .06, bump=0); sea.node_tree.nodes["Principled BSDF"].inputs["IOR"].default_value = 1.33; bpy.ops.mesh.primitive_plane_add(size=1); s = bpy.context.object; oc = s.modifiers.new("o", "OCEAN"); oc.geometry_mode = "GENERATE"; oc.repeat_x = oc.repeat_y = 8; oc.resolution = oc.viewport_resolution = 18; oc.spatial_size = 160; oc.wave_scale = 1.7; oc.choppiness = 1.1; oc.wind_velocity = 11; oc.time = 3.1; oc.wave_alignment = .3; s.location = (-640, -420, 0); s.data.materials.append(sea)
        hdri("qwantani_morning_puresky" if q.get("sky") != "b" else "kloofendal_43d_clear_puresky", .55, 20, (1, .98, .95), (-64, 22, 4.6, (1, .82, .62), .6))
    if v: camera((62, -250, 21), (18, 0, 30), 40, True, (0, 0))
    else: camera((92, -232, 17), (4, 0, 25), 42, False)
    shoot(q)
run(lambda q: {"sack": sack, "box": cbox, "ship": ship}[q["kind"]](q))
