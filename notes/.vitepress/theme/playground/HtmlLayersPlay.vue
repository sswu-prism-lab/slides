<script setup lang="ts">
// AI융합개론 W10 · A web page is made of three layers: structure (HTML), style (CSS), behavior (JavaScript).
import { computed, ref, watch } from 'vue'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const useCss = ref(false)
const useJs = ref(false)

function build(): string {
  const title = t('오늘의 낱말', 'Word of the day')
  const word = t('뉴런 (neuron)', 'neuron (뉴런)')
  const btn = t('뜻 보기', 'Show meaning')
  const meaning = t('신호를 받아 처리하고 전달하는 뇌의 세포', 'a brain cell that receives, processes, and passes on signals')
  const css = useCss.value
    ? `<style>
  body { font-family: sans-serif; background: #f4f1ea; padding: 16px; }
  h1 { color: #2f6f62; }
  button { background: #2f6f62; color: white; border: none;
           padding: 8px 14px; border-radius: 6px; }
</style>
`
    : ''
  const js = useJs.value
    ? `<script>
  document.getElementById("btn").onclick = function () {
    document.getElementById("meaning").textContent = "${meaning}";
  };
<\/script>
`
    : ''
  return `${css}<h1>${title}</h1>
<p>${word}</p>
<button id="btn">${btn}</button>
<p id="meaning"></p>
${js}`
}
const src = ref(build())
watch([useCss, useJs, () => props.lang], () => (src.value = build()))
const doc = computed(() => `<!doctype html><html><head><meta charset="utf-8"></head><body>${src.value}</body></html>`)
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('웹페이지의 세 재료', 'The three ingredients of a web page') }}</div>

    <div class="pg-controls">
      <label><input type="checkbox" checked disabled /> {{ t('구조 (HTML)', 'Structure (HTML)') }}</label>
      <label><input v-model="useCss" type="checkbox" /> {{ t('꾸밈 (CSS)', 'Style (CSS)') }}</label>
      <label><input v-model="useJs" type="checkbox" /> {{ t('동작 (JavaScript)', 'Behavior (JavaScript)') }}</label>
    </div>

    <div class="hl-grid">
      <div>
        <div class="pg-caption">{{ t('코드 (직접 고쳐 볼 수 있습니다)', 'Code (you can edit it)') }}</div>
        <textarea v-model="src" class="hl-code" spellcheck="false" :aria-label="t('웹페이지 코드', 'Web page code')"></textarea>
      </div>
      <div>
        <div class="pg-caption">{{ t('브라우저에 보이는 모습', 'What the browser shows') }}</div>
        <iframe class="hl-view" sandbox="allow-scripts" :srcdoc="doc" :title="t('미리보기', 'Preview')"></iframe>
      </div>
    </div>

    <div class="pg-note">
      {{ t('체크 상자를 켜고 끄면 코드가 다시 만들어집니다. 코드의 글자를 직접 고치면 오른쪽 화면이 바로 바뀝니다. "동작"을 켠 뒤 오른쪽의 버튼을 눌러 보세요.',
           'Ticking a box rebuilds the code. Editing the code changes the view on the right immediately. Turn on "Behavior" and press the button on the right.') }}
    </div>
  </div>
</template>

<style scoped>
.hl-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; margin: 8px 0; }
@media (max-width: 640px) { .hl-grid { grid-template-columns: 1fr; } }
.hl-code {
  width: 100%;
  height: 250px;
  font-family: var(--vp-font-family-mono);
  font-size: 12px;
  line-height: 1.5;
  padding: 8px;
  border: 1px solid var(--vp-c-divider);
  border-radius: 6px;
  background: var(--vp-c-bg);
  color: var(--vp-c-text-1);
  resize: vertical;
  white-space: pre;
  overflow: auto;
}
.hl-view { width: 100%; height: 250px; border: 1px solid var(--vp-c-divider); border-radius: 6px; background: #fff; }
</style>
