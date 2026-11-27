import { defineConfig } from 'vite';
import { svelte } from '@sveltejs/vite-plugin-svelte';
import { viteSingleFile } from 'vite-plugin-singlefile';

// Single-file build so the quiz opens by double-click (file://), no server needed.
export default defineConfig({
  plugins: [svelte(), viteSingleFile()],
});
