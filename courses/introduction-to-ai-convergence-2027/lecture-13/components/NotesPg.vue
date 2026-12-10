<script setup>
// Wraps a playground component written for the lecture-notes site so that it
// renders on a slide: supplies the CSS variables it expects and scales it to fit.
import './npg.css'
defineProps({ zoom: { type: Number, default: 0.8 } })
</script>

<template>
  <div class="npg" :style="{ zoom }"><slot /></div>
</template>

<style>
.npg {
  --vp-c-divider: #d6d8e4; --vp-c-bg: #ffffff; --vp-c-bg-soft: #f6f6fa; --vp-c-bg-alt: #f1f2f8;
  --vp-c-text-1: #1f2340; --vp-c-text-2: #5b6078; --vp-c-text-3: #9aa0b4;
  --vp-c-brand-1: #5c60a8; --vp-c-brand-2: #6b74b3; --vp-c-brand-3: #6b74b3; --vp-c-brand-soft: rgba(92, 96, 168, 0.14);
  --vp-c-default-soft: rgba(142, 150, 170, 0.14);
  --vp-font-family-mono: 'JetBrains Mono', Consolas, monospace; --vp-font-family-base: inherit;
  text-align: left; color: #1f2340;
}
.npg .pg { margin: 0; }
.npg table { width: auto; margin: 6px 0; }
</style>
