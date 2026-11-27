import { Q } from './questions.js';

export const shuffle = (a) => {
  a = a.slice();
  for (let i = a.length - 1; i > 0; i--) {
    const j = (Math.random() * (i + 1)) | 0;
    [a[i], a[j]] = [a[j], a[i]];
  }
  return a;
};

export const counts = Q.reduce((c, q) => ((c[q.t] = (c[q.t] || 0) + 1), c), {});

export const fmt = (s) => `${(s / 60) | 0}:${String(s % 60).padStart(2, '0')}`;

export const level = (p) => (p >= 0.8 ? 'hi' : p < 0.5 ? 'lo' : '');

// Round-robin across topics so a short quiz still covers every chosen meeting.
export function pick(topics, n) {
  const groups = shuffle(topics).map((t) => shuffle(Q.filter((q) => q.t === t)));
  const out = [];
  while (out.length < n && groups.some((g) => g.length))
    for (const g of groups) if (g.length && out.length < n) out.push(g.pop());
  return shuffle(out);
}

export function makeRun(qs, mode) {
  return {
    mode,
    i: 0,
    t0: Date.now(),
    secs: 0,
    items: shuffle(qs).map((q) => {
      const opts = shuffle(q.o);
      return { q, opts, ans: opts.indexOf(q.o[0]), pick: null };
    }),
  };
}

// Right answers per topic for a finished run: { m2: { r, n }, ... }
export function byTopic(items) {
  const by = {};
  for (const x of items) {
    const b = (by[x.q.t] ??= { r: 0, n: 0 });
    b.n++;
    if (x.pick === x.ans) b.r++;
  }
  return by;
}
