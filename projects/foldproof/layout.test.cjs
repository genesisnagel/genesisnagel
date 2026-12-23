// Test the actual code embedded in the standalone file.
const test = require("node:test");
const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");
const html = fs.readFileSync(__dirname + "/index.html", "utf8");
const source = html.match(/<script id="layout">([\s\S]*?)<\/script>/)[1];
const layout = vm.runInNewContext(source + "\nplan");
const plan = (...args) => structuredClone(layout(...args));

test("six pages, including two trailing blanks", () => {
  assert.deepEqual(plan(6, "left"), [
    [[null, 1], [2, null]], [[6, 3], [4, 5]]
  ]);
  assert.deepEqual(plan(6, "right"), [
    [[1, null], [null, 2]], [[3, 6], [5, 4]]
  ]);
});

test("eight pages fill both sheets", () => {
  assert.deepEqual(plan(8, "left"), [
    [[8, 1], [2, 7]], [[6, 3], [4, 5]]
  ]);
});

test("ten-page example has page nine on the second sheet", () => {
  const sheets = plan(10, "left");
  assert.equal(sheets.length, 3);
  assert.equal(sheets[1][1][1], 9);
  assert.equal(sheets.flat(2).filter(x => x === null).length, 2);
});

test("walk the folded leaves in reading order for both bindings", () => {
  for (let count = 1; count <= 128; count++) {
    for (const binding of ["left", "right"]) {
      const sheets = plan(count, binding);
      assert.equal(sheets.length, Math.ceil(count / 4));
      const start = binding === "left" ? 1 : 0;
      const pages = [];
      // From cover to center, then back out through the opposite halves.
      for (const [front, back] of sheets) pages.push(front[start], back[1-start]);
      for (const [front, back] of sheets.reverse()) pages.push(back[start], front[1-start]);
      pages.forEach((p, i) => assert.equal(p, i < count ? i+1 : null));
    }
  }
});

test("reject unsupported values", () => {
  for (const n of [-1, 0, 2.5, 129, Infinity, NaN, "6"]) {
    assert.throws(() => plan(n, "left"), /Invalid booklet/);
  }
  assert.throws(() => plan(8, "top"), /Invalid booklet/);
});
