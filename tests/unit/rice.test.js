import { describe, expect, test } from "vitest";
import words from "../../src/data/words.json";
import { BAGS, BROKEN, EVERY, KINDS, LANGS, MADE, OURS, PORTS, ROUTES, START, bagsIn, check, clean, distance, extra, guide, order, pack, samples, there, tonnes, unpack, waiting } from "../../src/domain/rice.js";

describe("an order", () => {
  test("a container holds 26 tonnes, whatever the sack", () => {
    for (const kg of Object.keys(BAGS).map(Number)) expect(bagsIn(kg) * kg).toBe(26000);
    expect(tonnes(3)).toBe(78);
  });
  test("goes into an address and comes back the same", () => {
    const o = { ...START, kind: "sona", made: "raw", broken: 100, bag: 5, brand: "राजा ~ 50%", boxes: 20, port: "other", place: "Port d’Éxemple", basis: "cif" };
    expect(unpack(pack(o))).toEqual(o);
  });
  test("a damaged address never breaks the page", () => {
    for (const s of ["", "%", "~~~~", "999~x~y~3~7~moon~fob~<script>", "-1~ir64", "__proto__~constructor~toString"]) {
      const o = unpack(s);
      expect(Object.keys(KINDS)).toContain(o.kind);
      expect(Object.keys(MADE)).toContain(o.made);
      expect(BROKEN).toContain(o.broken);
      expect(o.boxes).toBeGreaterThan(0);
      expect(o.brand).not.toMatch(/[<>]/);
      expect(guide(o).tonne).toBeGreaterThan(200);
    }
  });
  test("a name keeps only what can be printed", () => expect(clean("  A\u0000  <b>B ", 18)).toBe("A bB "));
});
describe("guide prices", () => {
  test("the two published grades sit inside the published range, before the sack", () => {
    expect(guide({ ...START, bag: 25 }).tonne).toBeGreaterThanOrEqual(398);
    expect(guide({ ...START, bag: 25 }).tonne).toBeLessThanOrEqual(404);
    const raw = guide({ ...START, made: "raw", bag: 25 }).tonne;
    expect(raw).toBeGreaterThanOrEqual(400);
    expect(raw).toBeLessThanOrEqual(407);
  });
  test("more broken rice is never dearer", () => {
    for (const kind of Object.keys(KINDS)) {
      const P = BROKEN.map((broken) => guide({ ...START, kind, broken }).tonne);
      expect(P).toEqual(P.toSorted((a, b) => b - a));
    }
  });
});
describe("ports", () => {
  test("each has a route, a place on the map and at least one paper", () => {
    for (const p of Object.keys(PORTS)) {
      expect(ROUTES[p].length).toBeGreaterThan(1);
      expect(extra({ ...START, port: p }).length).toBeGreaterThan(0);
    }
    expect(extra({ ...START, port: "other" })).toEqual([]);
  });
  test("distances are believable", () => {
    expect(distance("jebelali")).toBeGreaterThan(4500);
    expect(distance("jebelali")).toBeLessThan(5800);
    expect(distance("houston")).toBeGreaterThan(distance("rotterdam"));
  });
  test("knows when it is polite to ring", () => {
    expect(there("cotonou", new Date("2026-12-31T10:00:00Z"), "en")).toMatchObject({ clock: "11:00", open: true });
    expect(there("houston", new Date("2026-12-31T10:00:00Z"), "ar")?.open).toBe(false);
    expect(there("other", new Date(), "en")).toBeNull();
  });
});
test("a form needs a name and a real way to answer", () => {
  expect(check({ who: "A", reach: "x" })).toEqual({ who: true, reach: true });
  expect(check({ who: "Test", reach: "+229 01 23 45 67" })).toEqual({});
  expect(check({ who: "Test", reach: "a@b.co" })).toEqual({});
});
test("the biggest unanswered order comes first", () => {
  const L = order(samples(Date.now()));
  expect(L[0].order.boxes).toBe(12);
  expect(waiting(L)).toBe(16 * 26);
});
test("every phrase is there in four languages with the same blanks", () => {
  const W = /** @type {Record<string, Record<string, string>>} */ (words);
  for (const [k, v] of Object.entries(W)) {
    const blanks = (/** @type {string} */ s) => [...s.matchAll(/\{\w+\}/g)].map(String).sort().join();
    for (const l of LANGS) {
      expect(v[l], `${k} ${l}`).toBeTruthy();
      if (!k.startsWith("box.")) expect(blanks(v[l]), `${k} ${l}`).toBe(blanks(v.en));
    }
  }
  for (const a of [...EVERY, ...OURS, ...Object.values(PORTS).flatMap((p) => p.add.map((x) => x.id))]) expect(W[`a.${a}`]).toBeTruthy();
});
