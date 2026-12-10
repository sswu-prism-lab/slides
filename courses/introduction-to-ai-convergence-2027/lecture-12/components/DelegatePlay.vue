<script setup lang="ts">
// AI융합개론 W12 · What to hand over to AI: place a task by the cost of an error and how easily the result can be checked.
// The zones are a discussion aid, not an official standard.
import { computed, ref, watch } from 'vue'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const tasks = [
  { ko: '내가 쓴 글의 맞춤법 고치기', en: 'Fixing the spelling in my own writing' },
  { ko: '한 시간짜리 회의의 회의록 요약', en: 'Summarizing the minutes of a one-hour meeting' },
  { ko: '서술형 시험 답안 채점', en: 'Grading written exam answers' },
  { ko: '장학금 받을 학생 선발', en: 'Selecting students for a scholarship' },
  { ko: '환자에게 약 복용량 안내', en: 'Telling a patient how much medicine to take' },
  { ko: '여행 일정 초안 짜기', en: 'Drafting a travel itinerary' },
]
const ti = ref(0)
const harm = ref(1) // 1 (small) .. 5 (severe)
const check = ref(5) // 1 (hard to check) .. 5 (easy to check)
watch(ti, () => {
  harm.value = 3
  check.value = 3
})

// 0: hand over, 1: hand over and check, 2: AI drafts, a person decides, 3: do not hand over
function zone(h: number, c: number): number {
  if (h <= 2) return c >= 3 ? 0 : 1
  if (h === 3) return c >= 3 ? 1 : 2
  return c >= 4 ? 2 : 3
}
const z = computed(() => zone(harm.value, check.value))
const names = computed(() => [
  t('맡겨도 된다. 가끔 확인한다', 'Hand it over; check now and then'),
  t('맡기고, 결과를 사람이 확인한다', 'Hand it over, and a person checks the result'),
  t('AI는 초안만. 사람이 확인하고 결정한다', 'AI drafts only; a person checks and decides'),
  t('맡기지 않는다. 사람이 한다', 'Do not hand it over; a person does it'),
])
const S = 44
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('무엇을 맡길 것인가', 'What to hand over') }}</div>

    <div class="pg-controls dg-ctl">
      <label>
        {{ t('일', 'Task') }}
        <select v-model.number="ti">
          <option v-for="(k, i) in tasks" :key="i" :value="i">{{ t(k.ko, k.en) }}</option>
        </select>
      </label>
    </div>
    <div class="pg-controls dg-ctl">
      <label>
        {{ t('틀렸을 때의 피해', 'cost of an error') }}
        <input v-model.number="harm" type="range" min="1" max="5" step="1" />
        <span class="pg-val">{{ harm }}</span>
      </label>
      <label>
        {{ t('결과를 확인하기 쉬운 정도', 'ease of checking the result') }}
        <input v-model.number="check" type="range" min="1" max="5" step="1" />
        <span class="pg-val">{{ check }}</span>
      </label>
    </div>

    <div class="pg-scroll">
      <svg :viewBox="`0 0 ${S * 5 + 70} ${S * 5 + 46}`" class="dg-svg" role="img"
           :aria-label="t('피해의 크기와 확인하기 쉬운 정도에 따른 네 구역', 'Four zones by cost of an error and ease of checking')">
        <g v-for="h in 5" :key="h">
          <rect v-for="c in 5" :key="c" :x="50 + (c - 1) * S" :y="6 + (5 - h) * S" :width="S - 2" :height="S - 2" rx="4"
                :class="['cell', 'z' + zone(h, c), { cur: h === harm && c === check }]" />
        </g>
        <circle :cx="50 + (check - 1) * S + S / 2 - 1" :cy="6 + (5 - harm) * S + S / 2 - 1" r="8" class="mark" />
        <text :x="50 + (S * 5) / 2" :y="S * 5 + 38" text-anchor="middle" class="lab">{{ t('확인하기 어렵다 ← → 쉽다', 'hard to check ← → easy') }}</text>
        <text :x="14" :y="6 + (S * 5) / 2" text-anchor="middle" class="lab" :transform="`rotate(-90 14 ${6 + (S * 5) / 2})`">{{ t('피해 작다 ← → 크다', 'small cost ← → large') }}</text>
      </svg>
    </div>

    <div class="pg-math">
      <div>{{ t('이 자리에 놓으면', 'Placed here') }}: <b>{{ names[z] }}</b></div>
    </div>
    <div class="dg-legend">
      <span v-for="(n, k) in names" :key="k"><i :class="'sw z' + k"></i>{{ n }}</span>
    </div>
    <div class="pg-note">
      {{ t('일마다 두 슬라이더를 어디에 둘지 먼저 짝과 이야기해 보세요. 구역은 토론을 돕기 위한 것이며 정해진 기준이 아닙니다. 같은 일도 상황에 따라 자리가 달라집니다.',
           'For each task, first discuss with your partner where to set the two sliders. The zones are an aid to discussion, not a fixed standard. The same task lands in different places in different situations.') }}
    </div>
  </div>
</template>

<style scoped>
.dg-ctl { flex-wrap: wrap; }
.dg-ctl label { display: flex; flex-wrap: wrap; align-items: center; gap: 4px 8px; max-width: 100%; min-width: 0; }
.dg-ctl select { max-width: 100%; min-width: 0; flex: 1 1 180px; }
.dg-ctl input[type="range"] { flex: 1 1 120px; min-width: 0; max-width: 220px; }
.dg-svg { width: 100%; max-width: 300px; display: block; margin: 4px auto; }
.cell { stroke: var(--vp-c-bg-soft); stroke-width: 1; }
.z0 { fill: color-mix(in srgb, var(--pg-accent) 55%, var(--vp-c-bg)); background: color-mix(in srgb, var(--pg-accent) 55%, var(--vp-c-bg)); }
.z1 { fill: color-mix(in srgb, var(--pg-accent) 22%, var(--vp-c-bg)); background: color-mix(in srgb, var(--pg-accent) 22%, var(--vp-c-bg)); }
.z2 { fill: color-mix(in srgb, var(--pg-grad) 35%, var(--vp-c-bg)); background: color-mix(in srgb, var(--pg-grad) 35%, var(--vp-c-bg)); }
.z3 { fill: color-mix(in srgb, var(--pg-pos) 50%, var(--vp-c-bg)); background: color-mix(in srgb, var(--pg-pos) 50%, var(--vp-c-bg)); }
.mark { fill: var(--vp-c-text-1); stroke: var(--vp-c-bg); stroke-width: 2; }
.lab { font-size: 10px; fill: var(--vp-c-text-2); }
.dg-legend { display: flex; flex-direction: column; gap: 3px; font-size: 12px; margin: 6px 0; }
.sw { display: inline-block; width: 12px; height: 12px; border-radius: 3px; margin-right: 6px; vertical-align: -1px; border: 1px solid var(--vp-c-divider); }
</style>
