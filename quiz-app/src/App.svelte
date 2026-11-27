<script>
  import { MediaQuery } from 'svelte/reactivity';
  import { T, Q } from './lib/questions.js';
  import { pick, makeRun, byTopic } from './lib/quiz.js';
  import { progress, ui, save } from './lib/state.svelte.js';
  import Icon from './Icon.svelte';
  import Learn from './Learn.svelte';
  import Setup from './Setup.svelte';
  import Quiz from './Quiz.svelte';
  import Result from './Result.svelte';

  const prefersDark = new MediaQuery('(prefers-color-scheme: dark)');
  const dark = $derived(progress.theme ? progress.theme === 'dark' : prefersDark.current);

  $effect(() => {
    if (progress.theme) document.documentElement.dataset.theme = progress.theme;
  });
  // Phone browser chrome (status bar / address bar) matches the page background.
  $effect(() => {
    document.querySelector('meta[name="theme-color"]')?.setAttribute('content', dark ? '#0d1222' : '#f4f6fb');
  });
  $effect(save);

  function go(view) {
    ui.view = view;
    scrollTo(0, 0);
  }

  function start(qs, mode) {
    ui.run = makeRun(qs, mode);
    go('quiz');
  }

  function finish() {
    Object.assign(progress.last, byTopic(ui.run.items));
    ui.run.secs = Math.round((Date.now() - ui.run.t0) / 1000);
    go('result');
  }

  function openLesson(t) {
    ui.lesson = t;
    go('learn');
  }
</script>

{#if ui.view !== 'quiz'}
  <header class="topbar">
    <div class="topbar-in">
      <div class="brand">
        <span class="logo" aria-hidden="true">FE</span>
        <span>
          <b>Final Exam Review</b>
          <small>English Course · {Object.keys(T).length} materi · {Q.length} soal</small>
        </span>
      </div>
      <nav class="seg" aria-label="Menu">
        <button type="button" aria-pressed={ui.view === 'learn'} onclick={() => go('learn')}>Belajar</button>
        <button type="button" aria-pressed={ui.view === 'setup' || ui.view === 'result'} onclick={() => go('setup')}>Kuis</button>
      </nav>
      <button
        type="button"
        class="icon-btn"
        title={dark ? 'Mode terang' : 'Mode gelap'}
        aria-label={dark ? 'Ganti ke mode terang' : 'Ganti ke mode gelap'}
        onclick={() => (progress.theme = dark ? 'light' : 'dark')}
      >
        <Icon name={dark ? 'sun' : 'moon'} />
      </button>
    </div>
  </header>

  <!-- Phones: the same two tabs, at the bottom within thumb reach. -->
  <nav class="tabbar" aria-label="Menu">
    <button type="button" aria-pressed={ui.view === 'learn'} onclick={() => go('learn')}>
      <span class="ic"><Icon name="book" size={20} /></span>Belajar
    </button>
    <button type="button" aria-pressed={ui.view === 'setup' || ui.view === 'result'} onclick={() => go('setup')}>
      <span class="ic"><Icon name="pencil" size={20} /></span>Kuis
    </button>
  </nav>
{/if}

<main class="shell" class:with-tabbar={ui.view !== 'quiz'}>
  {#if ui.view === 'learn'}
    <Learn onPractice={(t) => start(pick([t], Infinity), 'practice')} />
  {:else if ui.view === 'setup'}
    <Setup onStart={start} />
  {:else if ui.view === 'quiz'}
    <Quiz onFinish={finish} onQuit={() => go('setup')} />
  {:else}
    <Result onStart={start} {openLesson} onNew={() => go('setup')} />
  {/if}
</main>
