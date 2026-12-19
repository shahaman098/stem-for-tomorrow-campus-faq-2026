// Browser port of app/model.py. tests/test_parity.py checks both give identical decisions.
(function (root) {
  const STOP = new Set(("a an the i we my our me is are am be do does did to of for in on at it this that there " +
    "and or if with can could will would how what when where who which you your have has get").split(" "));
  const tokens = t => (t.toLowerCase().match(/[a-z0-9]+/g) || []).filter(w => !STOP.has(w));
  function features(text) {
    const out = new Set();
    for (const w of tokens(text)) {
      out.add("w:" + w);
      const p = "#" + w + "#";
      for (let i = 0; i < p.length - 3; i++) out.add("c:" + p.slice(i, i + 4));
    }
    return out;
  }
  function decide(text, model) {
    const v = [...features(text)].map(f => [f, Object.hasOwn(model.idf, f) ? model.idf[f] : model.idf.__unknown__]);
    const norm = Math.sqrt(v.reduce((s, [, x]) => s + x * x, 0)) || 1;
    const scores = Object.entries(model.centroids).map(([k, c]) =>
      [k, v.reduce((s, [f, x]) => s + (x / norm) * (Object.hasOwn(c, f) ? c[f] : 0), 0)]).sort((a, b) => b[1] - a[1]);
    const evidence = tokens(text).filter(w => Object.hasOwn(model.centroids[scores[0][0]], "w:" + w));
    const base = { scores, evidence };
    if (model.hazards.some(p => new RegExp(p).test(text.toLowerCase()))) return { ...base, action: "escalate", intents: [] };
    const keep = scores.filter(([, s]) => s >= model.threshold).map(([k]) => k);
    const action = keep.length === 1 ? "answer" : keep.length >= 2 && keep.length <= 3 ? "clarify" : "human";
    return { ...base, action, intents: action === "human" ? [] : keep };
  }
  root.decide = decide;
  if (typeof module !== "undefined") module.exports = { decide };
})(typeof window === "undefined" ? globalThis : window);
