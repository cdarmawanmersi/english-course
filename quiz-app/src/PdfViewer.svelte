<script>
  import Icon from './Icon.svelte';

  // Slide preview in a modal, rendered by the browser's own PDF viewer.
  let { open, href, title, onclose } = $props();

  let dlg = $state();
  $effect(() => {
    if (open && !dlg.open) dlg.showModal();
  });
</script>

<dialog class="pdf" bind:this={dlg} {onclose} aria-label="Slide {title}">
  {#if open}
    <header class="pdf-bar">
      <b>{title}</b>
      <a class="btn ghost small" {href} target="_blank" rel="noopener"><Icon name="external" size={15} />Tab baru</a>
      <button type="button" class="icon-btn" aria-label="Tutup" onclick={() => dlg.close()}><Icon name="x" /></button>
    </header>
    <iframe src={href} title="Slide {title}"></iframe>
  {/if}
</dialog>
