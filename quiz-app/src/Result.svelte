<script>
  import { T } from './lib/questions.js';
  import { fmt, level, byTopic } from './lib/quiz.js';
  import { ui } from './lib/state.svelte.js';
  import QText from './QText.svelte';

  let { onStart, openLesson, onNew } = $props();

  // A finished run doesn't change, so these are plain values.
  const { items, mode, secs } = ui.run;
  const right = items.filter((x) => x.pick === x.ans).length;
  const score = Math.round((right / items.length) * 100);
  const wrong = items.filter((x) => x.pick !== x.ans);
  const topics = Object.entries(byTopic(items)).sort(([, a], [, b]) => a.r / a.n - b.r / b.n);
  const grade = score >= 85 ? 'hi' : score < 70 ? 'lo' : '';
  const msg =
    score >= 85 ? 'Siap ujian! Pertahankan.'
    : score >= 70 ? 'Hampir siap. Ulangi materi yang nilainya masih rendah.'
    : 'Pelajari lagi materi yang paling atas di tabel, lalu coba sekali lagi.';

  const C = 2 * Math.PI * 64;
</script>

<section class="result">
  <div class="card scorecard">
    <div class="ring {grade}">
      <svg viewBox="0 0 156 156">
        <circle class="track" cx="78" cy="78" r="64" />
        <circle
          class="val"
          cx="78"
          cy="78"
          r="64"
          stroke-dasharray={C}
          stroke-dashoffset={C * (1 - score / 100)}
          transform="rotate(-90 78 78)"
          style:--c={C}
        />
      </svg>
      <div class="ring-num"><b>{score}</b><small>dari 100</small></div>
    </div>
    <div class="score-copy">
      <span class="eyebrow">{mode === 'exam' ? 'Simulasi ujian' : 'Latihan'} selesai</span>
      <h2>{msg}</h2>
      <p class="muted">{right} dari {items.length} soal benar · waktu {fmt(secs)}</p>
      <div class="row">
        {#if wrong.length}
          <button type="button" class="btn" onclick={() => onStart(wrong.map((x) => x.q), mode)}>Ulangi {wrong.length} soal yang salah</button>
        {/if}
        <button type="button" class="btn ghost" onclick={onNew}>Kuis baru</button>
      </div>
    </div>
  </div>

  <div class="card">
    <h3 class="label">Hasil per materi · terlemah di atas</h3>
    <div class="trows">
      {#each topics as [t, { r, n }] (t)}
        <div class="trow">
          <span class="code">{T[t][0]}</span>
          <span>{T[t][1]}</span>
          <span class="bar"><span class={level(r / n)} style:width="{(r / n) * 100}%"></span></span>
          <span class="frac">{r}/{n}</span>
          <button type="button" class="link" onclick={() => openLesson(t)}>Pelajari</button>
        </div>
      {/each}
    </div>
  </div>

  <div class="card">
    <h3 class="label">Pembahasan soal yang salah</h3>
    <ol class="review">
      {#each wrong as x, k (k)}
        <li>
          <p class="rq"><span class="chip">{T[x.q.t][0]}</span><QText text={x.q.q} /></p>
          <p class="ry">Jawabanmu: {#if x.pick === null}<i>tidak dijawab</i>{:else}{x.opts[x.pick]}{/if}</p>
          <p class="rc">Jawaban benar: <b>{x.opts[x.ans]}</b></p>
          <p class="re">{x.q.e}</p>
        </li>
      {:else}
        <li>Semua jawaban benar. Mantap!</li>
      {/each}
    </ol>
  </div>
</section>
