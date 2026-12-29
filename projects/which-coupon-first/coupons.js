/* Which Coupon First? All money is in whole cents. */
const couponDeal = (() => {
  // Price left after a percentage off, rounded to the nearest cent, half a cent up.
  const afterPercent = (total, percent) => Math.floor((total * (100 - percent) + 50) / 100);
  // The voucher works only if the running total reaches its minimum.
  const afterVoucher = (total, voucher, minimum) => total >= minimum ? Math.max(0, total - voucher) : total;

  function pay(order, basket, d) {
    if (order === 'percent') return afterVoucher(afterPercent(basket, d.percent), d.voucher, d.minimum);
    if (order === 'voucher') return afterPercent(afterVoucher(basket, d.voucher, d.minimum), d.percent);
    return Math.min(pay('percent', basket, d), pay('voucher', basket, d));
  }

  // The smallest basket at which the voucher starts to work in each order.
  function threshold(order, d) {
    if (order === 'voucher') return d.minimum;
    let b = Math.max(0, Math.floor((d.minimum * 100 - 50) / (100 - d.percent)) - 1);
    while (afterPercent(b, d.percent) < d.minimum) b++;
    return b;
  }

  // Between thresholds the bill never falls as the basket grows,
  // so those are the only baskets where adding an item can pay off.
  function filler(order, basket, d) {
    const now = pay(order, basket, d);
    const orders = order === 'best' ? ['voucher', 'percent'] : [order];
    let found = null;
    for (const o of orders) {
      const b = threshold(o, d);
      if (b <= basket) continue;
      const p = pay(order, b, d);
      if (p < now && (!found || p < found.pay)) found = { basket: b, extra: b - basket, pay: p };
    }
    if (!found) return null;
    let last = found.basket;
    while (pay(order, last + 1, d) < now) last++;
    return { ...found, maxExtra: last - basket, saving: now - found.pay };
  }

  function check(basket, d) {
    const whole = (n, lo, hi) => Number.isInteger(n) && n >= lo && n <= hi;
    if (!whole(basket, 0, 1000000)) return 'Enter a basket from 0 to 10,000.';
    if (!whole(d.percent, 0, 90)) return 'Enter a whole percentage from 0 to 90.';
    if (!whole(d.voucher, 0, 100000)) return 'Enter a voucher from 0 to 1,000.';
    if (!whole(d.minimum, 0, 1000000)) return 'Enter a minimum spend from 0 to 10,000.';
    return '';
  }
  return { afterPercent, afterVoucher, pay, threshold, filler, check };
})();
if (typeof module !== 'undefined') module.exports = couponDeal;
