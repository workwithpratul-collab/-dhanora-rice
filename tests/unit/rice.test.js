import { readFileSync } from "node:fs";
import { describe, expect, it } from "vitest";
import { BROKEN, PIECES, PORTS, START, TONNES, WHOLES, VARIANTS, bagsIn, check, order, papers, sample, samples, there, waiting } from "../../src/domain/rice.js";

describe("the sample on the tray", () => {
  it("really holds the share of broken rice it says", () => {
    for (const p of BROKEN) for (let i = 0; i < 20; i++) {
      const s = sample(p);
      expect(Math.abs(s.grams - p / 10)).toBeLessThan(0.02);
      expect(s.pieces).toBe(s.grains.filter((g) => g.broken).length);
      expect(s.grains.every((g) => g.v < VARIANTS && g.broken === g.v >= WHOLES)).toBe(true);
    }
  });
  it("only calls a piece broken when less than three quarters is left", () => expect(Math.max(...PIECES)).toBeLessThan(0.75));
});
it("fills a container by weight", () => { expect([bagsIn(50), bagsIn(25), bagsIn(5)]).toEqual([520, 1040, 5200]); expect((bagsIn(50, 3) * 50) / 1000).toBe(3 * TONNES); });
it("adds the papers a country asks for", () => { expect(papers({ ...START, port: "jeddah" })).toContain("sfda"); expect(papers({ ...START, port: "rotterdam" })).toContain("eic"); expect(papers({ ...START, port: "mombasa" })).toHaveLength(4); });
describe("the board", () => {
  it("puts the biggest unanswered order first", () => { const l = order(samples(1e12)); expect(l.map((x) => x.order.boxes)).toEqual([12, 4, 6, 2]); expect(waiting(l)).toBe(16 * TONNES); });
  it("knows when it is polite to call", () => {
    const at = new Date("2027-01-06T04:30:00Z"); // ten in the morning in India, a Wednesday
    expect(there("jebelali", at, "en")).toMatchObject({ clock: "08:30", open: false });
    expect(there("houston", at, "en").open).toBe(false);
    expect(there("mombasa", new Date("2027-01-06T09:00:00Z"), "en").open).toBe(true);
    for (const p of Object.keys(PORTS)) expect(there(/** @type {any} */ (p), at, "hi").clock.length).toBeGreaterThan(3);
  });
});
it("takes an email or a number, and nothing else", () => {
  expect(check({ who: "Ann", reach: "ann@shop.co" })).toEqual({});
  expect(check({ who: "Ann", reach: "+229 97 00 00 00" })).toEqual({});
  expect(Object.keys(check({ who: "", reach: "hello" }))).toEqual(["who", "reach"]);
});
it("has every phrase in both languages, with the same gaps", () => {
  const W = JSON.parse(readFileSync("src/data/words.json", "utf8")), gaps = (/** @type {string} */ s) => (s.match(/\{\w+\}/g) ?? []).sort();
  for (const [k, v] of Object.entries(W)) { expect(v.en && v.hi, k).toBeTruthy(); expect(gaps(v.hi), k).toEqual(gaps(v.en)); }
});
