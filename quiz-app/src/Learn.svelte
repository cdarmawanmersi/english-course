<script>
  import { onMount, tick } from 'svelte';
  import { T } from './lib/questions.js';
  import { counts, level } from './lib/quiz.js';
  import { progress, ui } from './lib/state.svelte.js';
  import Icon from './Icon.svelte';
  import LessonBody from './LessonBody.svelte';
  import PdfViewer from './PdfViewer.svelte';

  let { onPractice } = $props();

  const keys = Object.keys(T);
  const k = $derived(ui.lesson);
  const idx = $derived(keys.indexOf(k));
  const prev = $derived(keys[idx - 1]);
  const next = $derived(keys[idx + 1]);
  const done = $derived(keys.filter((t) => progress.studied[t]).length);
  const upNext = $derived(keys.find((t) => !progress.studied[t]));
  const last = $derived(progress.last[k]);

  // Web copies of the slides (see scripts/compress_slides.py) sit in slides/ next to the built HTML.
  // The deck first, then any answered copies of it.
  const pdfs = $derived([{ ...T[k][3], label: 'Lihat slide lengkap' }, ...(T[k][4] ?? [])]);
  const href = (p) => './slides/' + encodeURIComponent(p.file);
  const mb = (b) => (b < 1e7 ? (b / 1e6).toFixed(1) : Math.round(b / 1e6)) + ' MB';
  let viewing = $state(null);
  function openPdf(e, p) {
    // Phones and browsers without an inline PDF viewer just follow the link (new tab):
    // Chrome on Android can't render it inline, and iOS shows only page one in a frame.
    if (!navigator.pdfViewerEnabled || matchMedia('(pointer: coarse)').matches) return;
    e.preventDefault();
    viewing = p;
  }

  let article;
  // Keep the active meeting chip in view (horizontal row on phones, sidebar on desktop).
  const revealActive = () => document.querySelector('.map-item.active')?.scrollIntoView({ block: 'nearest', inline: 'center' });
  onMount(revealActive);

  async function select(t) {
    ui.lesson = t;
    if (article.getBoundingClientRect().top < 0) article.scrollIntoView({ block: 'start' });
    await tick();
    revealActive();
  }
</script>

<section class="learn">
  <aside class="map">
    <div class="card map-head">
      <div class="row between">
        <span class="label">Progres belajar</span>
        <span class="mono">{done} / {keys.length}</span>
      </div>
      <div class="meter"><span style:width="{(done / keys.length) * 100}%"></span></div>
      {#if upNext}
        <button type="button" class="link next" onclick={() => select(upNext)}>Lanjut: {T[upNext][0]} · {T[upNext][1]} →</button>
      {:else}
        <span class="hi">Semua materi sudah dipelajari. Coba simulasi ujian!</span>
      {/if}
    </div>

    <ol class="map-list" aria-label="Daftar materi">
      {#each keys as t (t)}
        {@const l = progress.last[t]}
        <li>
          <button
            type="button"
            class="map-item"
            class:active={t === k}
            class:done={progress.studied[t]}
            aria-current={t === k ? 'true' : undefined}
            title={T[t][1]}
            onclick={() => select(t)}
          >
            <span class="num">{T[t][0]}</span>
            <span class="nm">{T[t][1]}<small>{T[t][2]}</small></span>
            <span class="st">
              {#if progress.studied[t]}<span class="hi"><Icon name="check" size={14} /></span>
              {:else if l}<span class={level(l.r / l.n)}>{l.r}/{l.n}</span>{/if}
            </span>
          </button>
        </li>
      {/each}
    </ol>
  </aside>

  <article class="card lesson" bind:this={article}>
    <header class="lesson-head">
      <span class="eyebrow">{T[k][0][0] === 'M' ?'Meeting ' + T[k][0].slice(1) : 'Final Exam'} · {T[k][2]}</span>
      <h2 class="title"><span class="hl">{T[k][1]}</span></h2>
      <div class="lesson-meta">
        <span>{counts[k]} soal latihan</span>
        {#if last}<span>Kuis terakhir: <b class={level(last.r / last.n)}>{last.r}/{last.n} benar</b></span>{/if}
        {#if progress.studied[k]}<span class="hi">Sudah dipelajari</span>{/if}
      </div>
      <div class="row">
        {#each pdfs as p (p.file)}
          <a class="btn ghost small" href={href(p)} target="_blank" rel="noopener" onclick={(e) => openPdf(e, p)}>
            <Icon name="file" size={16} />{p.label}
            <span class="muted mono">PDF · {mb(p.bytes)}</span>
          </a>
        {/each}
      </div>
    </header>

    <div class="lesson-body">
      <LessonBody t={k} />
    </div>

    <footer class="lesson-foot">
      <button type="button" class="btn" onclick={() => onPractice(k)}>Latihan {counts[k]} soal →</button>
      <label class="check done">
        <input type="checkbox" bind:checked={progress.studied[k]} />
        <span class="box"><Icon name="check" size={13} /></span>
        Tandai sudah dipelajari
      </label>
    </footer>

    <nav class="pager" aria-label="Materi lain">
      {#if prev}
        <button type="button" class="pg" onclick={() => select(prev)}><small>← Sebelumnya</small>{T[prev][0]} · {T[prev][1]}</button>
      {/if}
      {#if next}
        <button type="button" class="pg next" onclick={() => select(next)}><small>Berikutnya →</small>{T[next][0]} · {T[next][1]}</button>
      {/if}
    </nav>
  </article>
</section>

<PdfViewer
  open={!!viewing}
  href={viewing && href(viewing)}
  title="{T[k][0]} · {T[k][1]}{viewing?.file === pdfs[0].file ? '' : ' · ' + viewing?.label}"
  onclose={() => (viewing = null)}
/>
