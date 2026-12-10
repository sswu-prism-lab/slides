<script setup lang="ts">
// AI융합개론 W9 · Temperature reshapes the next-token distribution: p_i ∝ exp(z_i / T).
// The scores are made up for illustration.
import { computed, ref } from 'vue'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const cands = [
  { ko: '김밥', en: 'a sandwich', z: 2.0 },
  { ko: '라면', en: 'noodles', z: 1.6 },
  { ko: '샐러드', en: 'a salad', z: 1.0 },
  { ko: '파스타', en: 'pasta', z: 0.6 },
  { ko: '초밥', en: 'sushi', z: 0.2 },
  { ko: '구름', en: 'a cloud', z: -2.0 },
]
const T = ref(1)
const probs = computed(() => {
  const e = cands.map((c) => Math.exp(c.z / T.value))
  const s = e.reduce((a, b) => a + b, 0)
  return e.map((v) => v / s)
})
const drawn = ref<number[]>([])
function draw(n: number) {
  const out = drawn.value.slice()
  for (let i = 0; i < n; i++) {
    const r = Math.random()
    let acc = 0
    let k = 0
    for (; k < probs.value.length - 1; k++) {
      acc += probs.value[k]
      if (r < acc) break
    }
    out.push(k)
  }
  drawn.value = out.slice(-12)
}
function reset() {
  drawn.value = []
}
const kinds = computed(() => new Set(drawn.value).size)
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('온도: 얼마나 모험할 것인가', 'Temperature: how adventurous to be') }}</div>

    <div class="tp-sentence">{{ t('오늘 점심은', 'For lunch today I will have') }} <span class="tp-blank">?</span></div>

    <div class="pg-controls">
      <label>
        {{ t('온도', 'temperature') }} T
        <input v-model.number="T" type="range" min="0.1" max="2.5" step="0.1" @input="reset" />
        <span class="pg-val">{{ T.toFixed(1) }}</span>
      </label>
      <button class="pg-btn primary" @click="draw(1)">{{ t('1번 뽑기', 'Draw once') }}</button>
      <button class="pg-btn" @click="draw(12)">{{ t('12번 뽑기', 'Draw 12 times') }}</button>
      <button class="pg-btn" @click="reset">{{ t('지우기', 'Clear') }}</button>
    </div>

    <table class="tp">
      <thead>
        <tr>
          <th>{{ t('다음 말 후보', 'candidate') }}</th>
          <th>{{ t('점수', 'score') }} z</th>
          <th>{{ t('확률', 'probability') }}</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(c, k) in cands" :key="k">
          <td>{{ t(c.ko, c.en) }}</td>
          <td class="mono">{{ c.z.toFixed(1) }}</td>
          <td>
            <div class="bar-wrap"><div class="bar" :style="{ width: probs[k] * 100 + '%' }"></div></div>
            <span class="mono">{{ (probs[k] * 100).toFixed(1) }}%</span>
          </td>
        </tr>
      </tbody>
    </table>

    <div class="pg-math">
      <div v-if="!drawn.length">{{ t('버튼을 눌러 다음 말을 뽑아 보세요.', 'Press a button to draw the next word.') }}</div>
      <template v-else>
        <div>{{ t('뽑힌 말', 'Drawn') }}: {{ drawn.map((k) => t(cands[k].ko, cands[k].en)).join(', ') }}</div>
        <div>{{ t('서로 다른 말의 수', 'Different words') }}: {{ kinds }} / {{ drawn.length }}</div>
      </template>
    </div>
    <div class="pg-note">
      {{ t('확률은 점수 z를 온도 T로 나눈 뒤 계산합니다: p ∝ exp(z / T). 온도가 낮으면 점수가 가장 높은 말에 확률이 몰리고, 높으면 고르게 퍼집니다. 점수는 설명을 위해 지어낸 값입니다.',
           'Probabilities are computed after dividing the score z by the temperature T: p ∝ exp(z / T). A low temperature concentrates probability on the top-scoring word; a high one spreads it out. The scores are made up for illustration.') }}
    </div>
  </div>
</template>

<style scoped>
.tp-sentence { font-size: 16px; margin: 10px 0; }
.tp-blank { border-bottom: 2px solid var(--vp-c-brand-1); padding: 0 10px; font-weight: 700; }
.tp { display: table; width: 100%; border-collapse: collapse; font-size: 13px; margin: 6px 0; }
.tp th, .tp td { border: none; border-bottom: 1px solid var(--vp-c-divider); padding: 5px 8px; text-align: left; background: transparent; }
.tp tr { background: transparent; border: none; }
.mono { font-family: var(--vp-font-family-mono); font-variant-numeric: tabular-nums; }
.bar-wrap { display: inline-block; width: 150px; max-width: 34vw; height: 12px; background: var(--vp-c-bg); border: 1px solid var(--vp-c-divider); border-radius: 6px; overflow: hidden; vertical-align: middle; margin-right: 8px; }
.bar { height: 100%; background: var(--vp-c-brand-1); transition: width 0.12s; }
</style>
