<script>
  // Question text with every ___ drawn as an answer blank.
  let { text } = $props();
</script>

{#each text.split('___') as part, i}{#if i}<span class="blank"></span>{/if}{part}{/each}
