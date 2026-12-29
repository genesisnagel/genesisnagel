const test = require('node:test'), assert = require('node:assert/strict');
const c = require('./coupons.js');
const deal = { percent: 20, voucher: 1000, minimum: 5000 };

test('worked examples', () => {
  assert.equal(c.pay('percent', 6000, deal), 4800);
  assert.equal(c.pay('voucher', 6000, deal), 4000);
  assert.equal(c.pay('percent', 8000, deal), 5400);
  assert.equal(c.pay('voucher', 8000, deal), 5600);
  assert.equal(c.pay('best', 6200, deal), 4160);
  assert.deepEqual(c.filler('best', 6200, deal), { basket: 6250, extra: 50, pay: 4000, maxExtra: 249, saving: 160 });
  assert.equal(c.filler('best', 6000, deal), null);
});

test('with the voucher valid both ways, percent first is never dearer', () => {
  for (let percent = 0; percent <= 90; percent += 5) for (let basket = 0; basket < 900; basket++)
    for (const voucher of [0, 7, 150, 400]) {
      const d = { percent, voucher, minimum: 0 };
      const p = c.pay('percent', basket, d), v = c.pay('voucher', basket, d);
      assert.ok(p <= v);
      // The gap is that percentage of the voucher, to within a cent of rounding.
      if (c.afterPercent(basket, percent) >= voucher) assert.ok(Math.abs(v - p - voucher * percent / 100) <= 1);
    }
});

// Independent calculation with exact BigInt fractions, and a search of every extra cent.
const slow = (order, basket, d) => {
  const cut = n => { const x = BigInt(n) * BigInt(100 - d.percent), q = x / 100n; return Number(x % 100n >= 50n ? q + 1n : q); };
  const take = n => n < d.minimum ? n : n < d.voucher ? 0 : n - d.voucher;
  const a = take(cut(basket)), b = cut(take(basket));
  return order === 'percent' ? a : order === 'voucher' ? b : a < b ? a : b;
};
test('filler advice matches trying every extra cent', () => {
  let cases = 0, advised = 0;
  for (const percent of [0, 1, 10, 20, 33, 50, 75, 90]) for (const voucher of [0, 5, 20, 60]) for (const minimum of [0, 10, 40, 75])
    for (let basket = 0; basket <= 160; basket += 3) for (const order of ['percent', 'voucher', 'best']) {
      const d = { percent, voucher, minimum }, now = slow(order, basket, d);
      let best = null;
      for (let b = basket; b <= 1200; b++) {
        const p = slow(order, b, d);
        if (p < now && (!best || p < best.pay)) best = { basket: b, pay: p };
      }
      const got = c.filler(order, basket, d);
      assert.equal(c.pay(order, basket, d), now);
      if (!best) assert.equal(got, null);
      else {
        advised++;
        assert.deepEqual({ basket: got.basket, pay: got.pay }, best);
        for (let e = got.extra; e <= got.maxExtra; e++) assert.ok(slow(order, basket + e, d) < now);
        assert.ok(slow(order, basket + got.maxExtra + 1, d) >= now);
      }
      cases++;
    }
  assert.ok(cases > 20000 && advised > 1000);
});

test('bad entries are refused', () => {
  assert.equal(c.check(6200, deal), '');
  assert.ok(c.check(NaN, deal)); assert.ok(c.check(-1, deal));
  assert.ok(c.check(100, { ...deal, percent: 91 })); assert.ok(c.check(100, { ...deal, voucher: 1.5 }));
});
