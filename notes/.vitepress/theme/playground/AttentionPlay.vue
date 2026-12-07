<script setup lang="ts">
// AI융합개론 W9 · Attention: a word consults the other words of the sentence to settle its meaning.
// The weights are hand-set for illustration; they are not taken from a real model.
import { computed, ref } from 'vue'

const props = defineProps<{ lang?: string }>()
const en = computed(() => props.lang === 'en')
const t = (ko: string, e: string) => (en.value ? e : ko)

interface Ex { words: string[]; focus: number; w: number[]; meaning: string }
const KO: Ex[] = [
  { words: ['배', '가', '고파서', '밥', '을', '먹었다'], focus: 0, w: [0, 0.04, 0.55, 0.26, 0.03, 0.12], meaning: '몸의 배' },
  { words: ['배', '를', '타고', '섬', '에', '갔다'], focus: 0, w: [0, 0.04, 0.52, 0.3, 0.03, 0.11], meaning: '물 위를 다니는 배' },
  { words: ['배', '를', '깎아', '접시', '에', '담았다'], focus: 0, w: [0, 0.04, 0.56, 0.22, 0.03, 0.15], meaning: '과일 배' },
]
const EN: Ex[] = [
  { words: ['I', 'sat', 'on', 'the', 'river', 'bank'], focus: 5, w: [0.03, 0.2, 0.1, 0.05, 0.62, 0], meaning: 'the side of a river' },
  { words: ['I', 'opened', 'a', 'bank', 'account'], focus: 3, w: [0.04, 0.3, 0.04, 0, 0.62], meaning: 'a place that keeps money' },
  {
    words: ['The', 'animal', 'did', 'not', 'cross', 'the', 'street', 'because', 'it', 'was', 'too', 'tired'],
    focus: 8, w: [0.02, 0.58, 0.02, 0.02, 0.05, 0.01, 0.07, 0.02, 0, 0.02, 0.02, 0.17], meaning: 'the animal',
  },
  {
    words: ['The', 'animal', 'did', 'not', 'cross', 'the', 'street', 'because', 'it', 'was', 'too', 'wide'],
    focus: 8, w: [0.02, 0.08, 0.02, 0.02, 0.05, 0.01, 0.58, 0.02, 0, 0.02, 0.02, 0.16], meaning: 'the street',
  },
]
const list = computed(() => (en.value ? EN : KO))
const idx = ref(0)
const cur = computed(() => list.value[idx.value])
const label = (e: Ex) => e.words.join(' ')
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('어텐션: 어느 낱말을 참고하는가', 'Attention: which words does it consult?') }}</div>

    <div class="pg-controls at-ex">
      <button v-for="(e, k) in list" :key="k" class="pg-btn" :class="{ primary: idx === k }" @click="idx = k">{{ label(e) }}</button>
    </div>

    <div class="at-row">
      <div v-for="(wd, k) in cur.words" :key="k" class="at-cell">
        <div class="at-word" :class="{ focus: k === cur.focus }"
             :style="k === cur.focus ? {} : { background: `color-mix(in srgb, var(--pg-accent) ${Math.round(cur.w[k] * 100)}%, transparent)` }">
          {{ wd }}
        </div>
        <div class="at-w">{{ k === cur.focus ? '▲' : Math.round(cur.w[k] * 100) + '%' }}</div>
      </div>
    </div>

    <div class="pg-math">
      <div>
        {{ t('살펴보는 낱말', 'Word in question') }}: <b>{{ cur.words[cur.focus] }}</b> →
        {{ t('이 문맥에서의 뜻', 'meaning in this context') }}: <b>{{ cur.meaning }}</b>
      </div>
    </div>
    <div class="pg-note">
      {{ t('테두리가 굵은 낱말(▲)이 다른 낱말을 얼마나 참고하는지를 색의 진하기와 숫자로 나타냈습니다. 문장을 바꿔 가며 참고하는 낱말이 어떻게 달라지는지 보세요.',
           'Shading and numbers show how much the outlined word (▲) consults each other word. Switch sentences and see how the consulted words change.') }}
    </div>
    <div class="pg-note">
      {{ t('※ 숫자는 설명을 위해 손으로 정한 값입니다. 실제 모델에서 꺼낸 값이 아닙니다.',
           'Note: the numbers were set by hand for illustration. They were not taken from a real model.') }}
    </div>
  </div>
</template>

<style scoped>
.at-ex .pg-btn { font-weight: 400; }
.at-row { display: flex; flex-wrap: wrap; gap: 6px; margin: 12px 0; }
.at-cell { text-align: center; }
.at-word {
  padding: 5px 9px;
  border-radius: 6px;
  border: 1px solid var(--vp-c-divider);
  font-size: 15px;
  color: var(--vp-c-text-1);
}
.at-word.focus { border: 2.5px solid var(--pg-pos); font-weight: 700; }
.at-w { font-size: 11px; font-family: var(--vp-font-family-mono); color: var(--vp-c-text-2); margin-top: 2px; }
</style>
