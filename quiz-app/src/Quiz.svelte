<script>
  import { tick } from 'svelte';
  import { T } from './lib/questions.js';
  import { fmt } from './lib/quiz.js';
  import { ui } from './lib/state.svelte.js';
  import Icon from './Icon.svelte';
  import QText from './QText.svelte';

  let { onFinish, onQuit } = $props();

  const L = 'ABCD';
  const run = $derived(ui.run);
  const practice = $derived(run.mode === 'practice');
  const it = $derived(run.items[run.i]);
  const locked = $derived(practice && it.pick !== null);
  const good = $derived(it.pick === it.ans);
  const right = $derived(run.items.filter((x) => x.pick === x.ans).length);
  const left = $derived(run.items.filter((x) => x.pick === null).length);
  const last = $derived(run.i === run.items.length - 1);

  let now = $state(Date.now());
  $effect(() => {
    const id = setInterval(() => (now = Date.now()), 1000);
    return () => clearInterval(id);
  });

  let nextBtn, fbEl;
  async function choose(k) {
    if (locked) return;
    it.pick = k;
    if (!practice) return;
    // Bring the explanation into view; Enter then continues. On phones the Next button is
    // pinned to the bottom of the screen, so only the explanation needs scrolling to.
    await tick();
    nextBtn.focus({ preventScroll: true });
    const pinned = getComputedStyle(nextBtn.parentElement).position === 'fixed';
    (pinned ? fbEl : nextBtn).scrollIntoView({
      block: 'nearest',
      behavior: matchMedia('(prefers-reduced-motion: reduce)').matches ? 'auto' : 'smooth',
    });
  }

  function next() {
    if (last) return onFinish();
    run.i++;
    scrollTo(0, 0);
  }

  let armed = $state(false);
  let armTimer;
  function quit() {
    if (armed) {
      clearTimeout(armTimer);
      onQuit();
      return;
    }
    armed = true;
    armTimer = setTimeout(() => (armed = false), 3000);
  }

  function onkeydown(e) {
    if (e.ctrlKey || e.metaKey || e.altKey) return;
    const key = e.key.toLowerCase();
    const k = 'abcd'.includes(key) ? 'abcd'.indexOf(key) : '1234'.indexOf(key);
    if (k >= 0 && k < it.opts.length) choose(k);
    else if (e.key === 'Enter' && document.activeElement?.tagName !== 'BUTTON') next();
  }

  const optClass = (k) => (locked ? (k === it.ans ? 'ok' : k === it.pick ? 'no' : 'dim') : k === it.pick ? 'sel' : '');
  const dotClass = (x, k) =>
    [k === run.i && 'cur', x.pick !== null && (practice ? (x.pick === x.ans ? 'ok' : 'no') : 'done')].filter(Boolean).join(' ');
</script>

<svelte:window {onkeydown} />

<section class="quiz">
  <div class="qtop">
    <button type="button" class="btn ghost small" onclick={quit}>
      <Icon name="x" size={16} />{armed ? 'Yakin keluar?' : 'Keluar'}
    </button>
    <div class="progress" role="progressbar" aria-label="Soal terjawab" aria-valuemin="0" aria-valuemax={run.items.length} aria-valuenow={run.items.length - left}>
      <span style:width="{((run.items.length - left) / run.items.length) * 100}%"></span>
    </div>
    <span class="qstat">{fmt(Math.round((now - run.t0) / 1000))}</span>
  </div>

  <div class="card qcard">
    <div class="row between">
      <span class="eyebrow">{T[it.q.t][0]} · {T[it.q.t][1]}</span>
      <span class="qstat">
        Soal {run.i + 1}/{run.items.length}{#if practice}{' · '}<span class="hi">{right} benar</span>{/if}
      </span>
    </div>

    <h2 class="qtext"><QText text={it.q.q} /></h2>

    {#key run.i}
      <div class="opts">
        {#each it.opts as o, k (k)}
          <button type="button" class="opt {optClass(k)}" disabled={locked} onclick={() => choose(k)}>
            <span class="key">{L[k]}</span><span class="t">{o}</span>
          </button>
        {/each}
      </div>
    {/key}

    <p class="fb {good ? 'good' : 'bad'}" aria-live="polite" hidden={!locked} bind:this={fbEl}>
      {#if locked}
        <strong>{good ? 'Benar!' : 'Kurang tepat.'}</strong>
        {#if !good}<span>Jawaban yang benar: <b>{L[it.ans]} · {it.opts[it.ans]}</b></span>{/if}
        <span>{it.q.e}</span>
      {/if}
    </p>

    <div class="qactions">
      <button type="button" class="btn" bind:this={nextBtn} onclick={next}>
        {#if last}{left ? `Selesai (${left} belum dijawab)` : 'Selesai & lihat nilai'}
        {:else}{it.pick === null ? 'Lewati →' : 'Berikutnya →'}{/if}
      </button>
    </div>
  </div>

  <div class="sheet-nav">
    <span class="label">Lembar jawaban</span>
    <div class="strip">
      {#each run.items as x, k (k)}
        <button type="button" class="dot {dotClass(x, k)}" aria-label="Soal {k + 1}" onclick={() => (run.i = k)}>{k + 1}</button>
      {/each}
    </div>
    <p class="keys">Pintasan: <kbd>A</kbd>–<kbd>D</kbd> atau <kbd>1</kbd>–<kbd>4</kbd> untuk memilih, <kbd>Enter</kbd> untuk lanjut.</p>
  </div>
</section>
