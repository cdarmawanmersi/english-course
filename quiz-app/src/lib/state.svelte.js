import { T } from './questions.js';

const KEY = 'efq-v1';
const saved = (() => {
  try {
    return JSON.parse(localStorage.getItem(KEY)) || {};
  } catch {
    return {};
  }
})();

// Kept in this browser only: studied lessons, last quiz result per topic, theme.
export const progress = $state({
  studied: saved.studied ?? {},
  last: saved.last ?? {},
  theme: saved.theme ?? null,
});

export function save() {
  try {
    localStorage.setItem(KEY, JSON.stringify(progress));
  } catch {
    // Storage blocked (private window etc.): the app still works, progress just isn't kept.
  }
}

// Session state shared across views. Opens on the first lesson not yet studied.
export const ui = $state({
  view: 'learn',
  lesson: Object.keys(T).find((k) => !progress.studied[k]) ?? 'm2',
  run: null,
  topics: Object.fromEntries(Object.keys(T).map((k) => [k, true])),
  count: 20,
  mode: 'practice',
});
