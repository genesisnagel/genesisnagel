'use strict';
// Three Popular Reforms. n citizens, and a reform passes with q yes votes (a strict majority, but
// not everyone). Citizens vote yes exactly when the reform makes them better off than the current law.
// Every `every`-th adopted reform must also win q votes against the original law. 0 means never.

function rule(n, q) {
  if (!Number.isInteger(n) || !Number.isInteger(q) || n < 3 || n > 60 || 2 * q <= n || q >= n) {
    throw new RangeError('Use 3 to 60 citizens and a strict majority short of unanimity.');
  }
  const fewest = Math.ceil(n / (n - q)); // reforms needed before every citizen has lost once
  return {fewest, safeEvery: fewest - 1};
}

// People certain to be better off than at the start, at every moment once a reform has passed.
function guaranteed(n, q, every) {
  rule(n, q);
  if (!Number.isInteger(every) || every < 0 || every > 60) throw new RangeError('Use 0 to 60 for the interval.');
  return every ? Math.max(0, n - every * (n - q)) : 0;
}

// The most damaging route. Small gains go to everyone else while each losing group takes one large loss.
function route(n, q, every = 0) {
  const {fewest} = rule(n, q);
  guaranteed(n, q, every);
  const gifts = every ? every - 1 : 0; // reforms everybody likes, up to the first look-back vote
  const cuts = every || fewest;
  const loss = gifts + cuts + 1;
  let totals = Array(n).fill(0);
  const steps = [];
  for (let number = 1; number <= gifts + cuts; number++) {
    const losers = [];
    if (number > gifts) {
      for (let i = 0; i < n - q; i++) losers.push(((number - gifts - 1) * (n - q) + i) % n);
    }
    totals = totals.map((t, i) => t + (losers.includes(i) ? -loss : 1));
    steps.push({number, checked: every > 0 && number % every === 0, losers, yes: n - losers.length, totals});
  }
  return {steps, ruined: totals.every(t => t < 0)};
}

if (typeof module !== 'undefined') module.exports = {rule, guaranteed, route};
