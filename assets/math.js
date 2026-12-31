/* Pure teaching calculations, independent of the interface. */
(function (root) {
  'use strict';
  function parseNumbers(text) {
    if (typeof text !== 'string' || !text.trim()) throw new Error('Enter at least one number.');
    const tokens = text.trim().split(/[\s,;]+/);
    if (tokens.length > 200) throw new Error('Use at most 200 values in this teaching lab.');
    const values = tokens.map(function (token) {
      if (!/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:e[+-]?\d+)?$/i.test(token)) throw new Error('Not a valid number: ' + token.slice(0, 30));
      const v = Number(token);
      if (!Number.isFinite(v) || Math.abs(v) > 1e9) throw new Error('Values must be finite and between -1,000,000,000 and 1,000,000,000.');
      return v;
    });
    return values;
  }
  function describe(values) {
    if (!Array.isArray(values) || !values.length || values.some(v => !Number.isFinite(v))) throw new Error('A nonempty array of finite numbers is required.');
    const n = values.length, sorted = values.slice().sort((a, b) => a - b);
    const mean = values.reduce((a, b) => a + b, 0) / n;
    const median = n % 2 ? sorted[(n - 1) / 2] : (sorted[n / 2 - 1] + sorted[n / 2]) / 2;
    const variance = n > 1 ? values.reduce((a, b) => a + (b - mean) ** 2, 0) / (n - 1) : null;
    return {n, mean, median, sd: variance === null ? null : Math.sqrt(variance), min: sorted[0], max: sorted[n - 1]};
  }
  function confusion(tp, fp, fn, tn) {
    if ([tp, fp, fn, tn].some(v => !Number.isSafeInteger(v) || v < 0 || v > 1000000)) throw new Error('Use whole counts from 0 to 1,000,000.');
    const total = tp + fp + fn + tn;
    return {tp, fp, fn, tn, total,
      accuracy: total ? (tp + tn) / total : null,
      precision: tp + fp ? tp / (tp + fp) : null,
      recall: tp + fn ? tp / (tp + fn) : null,
      f1: 2 * tp + fp + fn ? 2 * tp / (2 * tp + fp + fn) : null};
  }
  function rng(seed) {
    let a = seed >>> 0;
    return function () { a += 0x6D2B79F5; let t = a; t = Math.imul(t ^ t >>> 15, t | 1); t ^= t + Math.imul(t ^ t >>> 7, t | 61); return ((t ^ t >>> 14) >>> 0) / 4294967296; };
  }
  function confidence(n, seed, count = 40) {
    if (!Number.isInteger(n) || n < 5 || n > 200 || !Number.isInteger(seed) || seed < 0 || seed > 2147483647) throw new Error('Sample size must be 5-200; seed must be a whole number from 0 to 2,147,483,647.');
    const random = rng(seed), mu = 70, sigma = 12, z = 1.959963984540054, se = sigma / Math.sqrt(n);
    const normal = () => Math.sqrt(-2 * Math.log(Math.max(random(), Number.EPSILON))) * Math.cos(2 * Math.PI * random());
    const intervals = Array.from({length: count}, (_, i) => { let sum = 0; for (let k = 0; k < n; k++) sum += mu + sigma * normal(); const mean = sum / n, low = mean - z * se, high = mean + z * se; return {i: i + 1, mean, low, high, covers: low <= mu && mu <= high}; });
    return {mu, sigma, n, se, halfWidth: z * se, intervals, covered: intervals.filter(x => x.covers).length};
  }
  function compare(aPre, aPost, bPre, bPost) {
    if ([aPre, aPost, bPre, bPost].some(v => !Number.isFinite(v) || v < 0 || v > 100)) throw new Error('Practice scores must be between 0 and 100.');
    return {postDifference: bPost - aPost, aGain: aPost - aPre, bGain: bPost - bPre, gainDifference: (bPost - bPre) - (aPost - aPre)};
  }
  const API = {parseNumbers, describe, confusion, confidence, compare};
  root.ThesisMath = API;
  if (typeof module !== 'undefined' && module.exports) module.exports = API;
})(typeof window === 'undefined' ? globalThis : window);
