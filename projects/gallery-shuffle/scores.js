function score(order) {
  const terms = order.map((weight, i) => weight * (i - 2));
  const sum = terms.reduce((a,b) => a+b, 0);
  const loans = terms.map(t => Math.abs(sum - t));
  return {order, intact: Math.abs(sum), loans, worst: Math.max(...loans)};
}

function survey(left = [1,2,3,4,5], placed = []) {
  if (!left.length) return [score(placed)];
  return left.flatMap(w => survey(left.filter(v => v !== w), [...placed,w]));
}

function winners(rows, key) {
  const best = Math.min(...rows.map(row => row[key]));
  return rows.filter(row => row[key] === best);
}
if (typeof module !== 'undefined') module.exports = {score, survey, winners};
