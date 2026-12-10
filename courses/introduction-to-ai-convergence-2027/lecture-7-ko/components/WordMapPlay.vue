<script setup lang="ts">
// AI융합개론 W7 · Words as points: nearby words have similar meanings, and directions carry relations.
// The coordinates are placed by hand for illustration; real word vectors have hundreds of dimensions.
import { computed, ref } from 'vue'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

interface Wd { ko: string; en: string; x: number; y: number }
const words: Wd[] = [
  { ko: '고양이', en: 'cat', x: 0.14, y: 0.8 }, { ko: '개', en: 'dog', x: 0.22, y: 0.86 },
  { ko: '호랑이', en: 'tiger', x: 0.1, y: 0.66 }, { ko: '사자', en: 'lion', x: 0.2, y: 0.7 },
  { ko: '커피', en: 'coffee', x: 0.78, y: 0.84 }, { ko: '차', en: 'tea', x: 0.86, y: 0.78 },
  { ko: '주스', en: 'juice', x: 0.74, y: 0.72 }, { ko: '물', en: 'water', x: 0.88, y: 0.66 },
  { ko: '남자', en: 'man', x: 0.2, y: 0.2 }, { ko: '여자', en: 'woman', x: 0.2, y: 0.4 },
  { ko: '왕', en: 'king', x: 0.42, y: 0.16 }, { ko: '여왕', en: 'queen', x: 0.42, y: 0.36 },
  { ko: '한국', en: 'Korea', x: 0.64, y: 0.4 }, { ko: '서울', en: 'Seoul', x: 0.82, y: 0.44 },
  { ko: '일본', en: 'Japan', x: 0.62, y: 0.2 }, { ko: '도쿄', en: 'Tokyo', x: 0.8, y: 0.24 },
]
const name = (w: Wd) => t(w.ko, w.en)
const find = (en: string) => words.findIndex((w) => w.en === en)

const sel = ref<number | null>(null)
const dist = (a: Wd, b: { x: number; y: number }) => Math.hypot(a.x - b.x, a.y - b.y)
const near = computed(() => {
  if (sel.value === null) return []
  const s = words[sel.value]
  return words
    .map((w, i) => ({ i, d: dist(w, s) }))
    .filter((o) => o.i !== sel.value)
    .sort((a, b) => a.d - b.d)
    .slice(0, 3)
})

// analogy a - b + c ≈ ?
const analogies = [
  { a: 'king', b: 'man', c: 'woman' },
  { a: 'Seoul', b: 'Korea', c: 'Japan' },
]
const an = ref<number | null>(null)
const ana = computed(() => {
  if (an.value === null) return null
  const q = analogies[an.value]
  const [a, b, c] = [words[find(q.a)], words[find(q.b)], words[find(q.c)]]
  const target = { x: a.x - b.x + c.x, y: a.y - b.y + c.y }
  const skip = [find(q.a), find(q.b), find(q.c)]
  let best = -1
  words.forEach((w, i) => {
    if (skip.includes(i)) return
    if (best < 0 || dist(w, target) < dist(words[best], target)) best = i
  })
  return { a, b, c, target, best }
})
function pick(i: number) {
  an.value = null
  sel.value = sel.value === i ? null : i
}
function analogy(k: number) {
  sel.value = null
  an.value = an.value === k ? null : k
}

const W = 460
const H = 300
const P = 26
const sx = (x: number) => P + x * (W - 2 * P)
const sy = (y: number) => H - P - y * (H - 2 * P)
const isNear = (i: number) => near.value.some((o) => o.i === i)
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('낱말 지도: 뜻을 위치로', 'A map of words: meaning as position') }}</div>

    <div class="pg-controls">
      <span>{{ t('관계 계산', 'Relation arithmetic') }}:</span>
      <button v-for="(q, k) in analogies" :key="k" class="pg-btn" :class="{ primary: an === k }" @click="analogy(k)">
        {{ name(words[find(q.a)]) }} − {{ name(words[find(q.b)]) }} + {{ name(words[find(q.c)]) }} = ?
      </button>
    </div>

    <div class="pg-scroll">
      <svg :viewBox="`0 0 ${W} ${H}`" class="wm-svg" role="img"
           :aria-label="t('낱말들이 뜻이 비슷한 것끼리 가까이 놓인 2차원 지도', 'A 2-D map on which words with similar meanings sit close together')">
        <defs>
          <marker id="wm-arrow" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M0,0 L10,5 L0,10 z" class="ah" />
          </marker>
        </defs>
        <rect :x="P / 2" :y="P / 2" :width="W - P" :height="H - P" class="box" />
        <template v-if="sel !== null">
          <line v-for="o in near" :key="o.i" :x1="sx(words[sel].x)" :y1="sy(words[sel].y)" :x2="sx(words[o.i].x)" :y2="sy(words[o.i].y)" class="link" />
        </template>
        <template v-if="ana">
          <line :x1="sx(ana.b.x)" :y1="sy(ana.b.y)" :x2="sx(ana.a.x)" :y2="sy(ana.a.y)" class="arrow" marker-end="url(#wm-arrow)" />
          <line :x1="sx(ana.c.x)" :y1="sy(ana.c.y)" :x2="sx(ana.target.x)" :y2="sy(ana.target.y)" class="arrow" marker-end="url(#wm-arrow)" />
        </template>
        <g v-for="(w, i) in words" :key="i" class="wd" @click="pick(i)">
          <circle :cx="sx(w.x)" :cy="sy(w.y)" r="5"
                  :class="['dot', { sel: sel === i, near: isNear(i), ans: ana && ana.best === i }]" />
          <text :x="sx(w.x)" :y="sy(w.y) - 9" text-anchor="middle" :class="['wl', { strong: sel === i || isNear(i) || (ana && ana.best === i) }]">{{ name(w) }}</text>
        </g>
      </svg>
    </div>

    <div class="pg-math">
      <div v-if="sel !== null">
        {{ t('고른 낱말', 'Selected') }}: <b>{{ name(words[sel]) }}</b> · {{ t('가장 가까운 낱말', 'nearest words') }}:
        <span v-for="(o, k) in near" :key="o.i">{{ k ? ', ' : ' ' }}{{ name(words[o.i]) }} ({{ o.d.toFixed(2) }})</span>
      </div>
      <div v-else-if="ana">
        {{ name(ana.a) }} − {{ name(ana.b) }} + {{ name(ana.c) }} ≈ <b>{{ name(words[ana.best]) }}</b>
        <div>{{ t('두 화살표의 방향과 길이가 같습니다. 같은 관계는 같은 방향으로 나타납니다.', 'The two arrows have the same direction and length: the same relation shows up as the same direction.') }}</div>
      </div>
      <div v-else>{{ t('낱말을 누르면 가장 가까운 낱말 세 개를 보여 줍니다.', 'Click a word to see its three nearest words.') }}</div>
    </div>
    <div class="pg-note">
      {{ t('※ 위치는 설명을 위해 손으로 정한 것입니다. 실제 낱말 벡터는 수백 개의 숫자로 이루어지며, 방대한 글에서 학습됩니다.',
           'Note: the positions were placed by hand for illustration. Real word vectors consist of hundreds of numbers and are learned from vast amounts of text.') }}
    </div>
  </div>
</template>

<style scoped>
.wm-svg { width: 100%; max-width: 460px; min-width: 300px; display: block; margin: 4px auto; }
.box { fill: var(--vp-c-bg); stroke: var(--vp-c-divider); }
.wd { cursor: pointer; }
.dot { fill: var(--vp-c-text-3); }
.dot.sel { fill: var(--pg-pos); }
.dot.near { fill: var(--pg-accent); }
.dot.ans { fill: var(--pg-accent); stroke: var(--pg-accent); stroke-width: 4; }
.wl { font-size: 12px; fill: var(--vp-c-text-2); }
.wl.strong { fill: var(--vp-c-text-1); font-weight: 700; }
.link { stroke: var(--pg-accent); stroke-width: 1.5; stroke-dasharray: 3 3; }
.arrow { stroke: var(--pg-grad); stroke-width: 2; }
.ah { fill: var(--pg-grad); }
</style>
