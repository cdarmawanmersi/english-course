<script>
  import { T, Q } from './lib/questions.js';
  import { counts, pick } from './lib/quiz.js';
  import { ui } from './lib/state.svelte.js';
  import Icon from './Icon.svelte';

  let { onStart } = $props();

  const keys = Object.keys(T);
  const chosen = $derived(keys.filter((k) => ui.topics[k]));
  const avail = $derived(Q.filter((q) => ui.topics[q.t]).length);
  const n = $derived(ui.count ? Math.min(ui.count, avail) : avail);
  const setAll = (v) => keys.forEach((k) => (ui.topics[k] = v));
</script>

<section class="narrow">
  <div class="intro">
    <span class="eyebrow">Kuis</span>
    <h2 class="title">Atur <span class="hl">latihanmu</span></h2>
    <p class="muted">Pilih materi, jumlah soal, dan mode. Soal diambil merata dari setiap materi yang dipilih, lalu diacak.</p>
  </div>

  <div class="card stack">
    <fieldset>
      <legend class="label">Materi</legend>
      <div class="row between">
        <span class="muted">{chosen.length} dari {keys.length} materi dipilih</span>
        <span class="row">
          <button type="button" class="link" onclick={() => setAll(true)}>Pilih semua</button>
          <button type="button" class="link" onclick={() => setAll(false)}>Kosongkan</button>
        </span>
      </div>
      <div class="topics">
        {#each keys as k (k)}
          <label class="check topic">
            <input type="checkbox" bind:checked={ui.topics[k]} />
            <span class="box"><Icon name="check" size={13} /></span>
            <span class="code">{T[k][0]}</span>
            <span class="name">{T[k][1]}</span>
            <span class="n">{counts[k]}</span>
          </label>
        {/each}
      </div>
    </fieldset>

    <fieldset>
      <legend class="label">Jumlah soal</legend>
      <div class="row">
        <div class="seg">
          {#each [[10, '10'], [20, '20'], [40, '40'], [0, 'Semua']] as [value, text] (value)}
            <label class="seg-opt"><input type="radio" name="count" {value} bind:group={ui.count} /><span>{text}</span></label>
          {/each}
        </div>
      </div>
    </fieldset>

    <fieldset>
      <legend class="label">Mode</legend>
      <div class="modes">
        <label class="check">
          <input type="radio" name="mode" value="practice" bind:group={ui.mode} />
          <span class="box"><Icon name="check" size={11} /></span>
          <span><b>Latihan</b><small>Jawaban benar dan pembahasan langsung muncul setelah memilih.</small></span>
        </label>
        <label class="check">
          <input type="radio" name="mode" value="exam" bind:group={ui.mode} />
          <span class="box"><Icon name="check" size={11} /></span>
          <span><b>Simulasi ujian</b><small>Tanpa petunjuk. Nilai dan pembahasan muncul di akhir.</small></span>
        </label>
      </div>
    </fieldset>
  </div>

  <div class="startbar">
    <span>
      {#if chosen.length}<b>{n} soal</b> · {ui.mode === 'exam' ? 'Simulasi ujian' : 'Latihan'}{:else}Pilih minimal satu materi.{/if}
    </span>
    <button type="button" class="btn" disabled={!chosen.length} onclick={() => onStart(pick(chosen, ui.count || Infinity), ui.mode)}>
      Mulai kuis →
    </button>
  </div>
</section>
