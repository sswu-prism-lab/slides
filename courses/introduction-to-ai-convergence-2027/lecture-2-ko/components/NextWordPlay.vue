<script setup lang="ts">
// AI융합개론 W2 · A language model continues a sentence by choosing a likely next word.
// The probabilities below are made up for illustration; they are not measured from a real model.
import { computed, reactive, ref, watch } from 'vue'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

type Verdict = 'true' | 'false' | 'honest'
interface Cand { ko: string; en: string; p: number; v: Verdict }
interface Case { ko: string; en: string; noteKo: string; noteEn: string; cands: Cand[] }

const cases: Case[] = [
  {
    ko: '호주의 수도는',
    en: 'The capital of Australia is',
    noteKo: '시드니는 호주와 함께 가장 자주 등장하는 도시입니다. 자주 함께 나온다고 해서 사실인 것은 아닙니다. 수도는 캔버라입니다.',
    noteEn: 'Sydney is the city that appears most often next to "Australia". Appearing together often does not make it true: the capital is Canberra.',
    cands: [
      { ko: '시드니', en: 'Sydney', p: 0.46, v: 'false' },
      { ko: '캔버라', en: 'Canberra', p: 0.41, v: 'true' },
      { ko: '멜버른', en: 'Melbourne', p: 0.11, v: 'false' },
      { ko: '빈', en: 'Vienna', p: 0.02, v: 'false' },
    ],
  },
  {
    ko: '달에 처음 발을 디딘 사람은',
    en: 'The first person to walk on the Moon was',
    noteKo: '글에서 아주 자주, 일관되게 언급되는 사실은 정답의 확률이 높습니다. 그래도 0이 아닌 확률로 틀린 답이 뽑힙니다.',
    noteEn: 'A fact that is stated often and consistently in text gets a high probability. Wrong answers are still drawn with non-zero probability.',
    cands: [
      { ko: '닐 암스트롱', en: 'Neil Armstrong', p: 0.86, v: 'true' },
      { ko: '버즈 올드린', en: 'Buzz Aldrin', p: 0.1, v: 'false' },
      { ko: '유리 가가린', en: 'Yuri Gagarin', p: 0.04, v: 'false' },
    ],
  },
  {
    ko: '소설 「마로 만의 조용한 등대」의 작가는',
    en: 'The author of the novel "The Silent Lighthouse of Marrow Bay" is',
    noteKo: '이 소설은 이 예시를 위해 지어낸 것으로, 실제로는 없습니다. 그런데도 "작가는" 뒤에는 사람 이름이 오는 것이 가장 자연스럽기 때문에, 그럴듯한 이름이 만들어집니다. 모른다고 답할 확률은 낮습니다.',
    noteEn: 'This novel was invented for this example and does not exist. Still, a person\'s name is the most natural thing to follow "the author is", so a plausible name gets produced. Saying "I don\'t know" has a low probability.',
    cands: [
      { ko: '엘리너 휘트컴', en: 'Eleanor Whitcombe', p: 0.31, v: 'false' },
      { ko: '제임스 해로', en: 'James Harrow', p: 0.27, v: 'false' },
      { ko: '마거릿 슬론', en: 'Margaret Sloane', p: 0.24, v: 'false' },
      { ko: '(그런 소설은 알지 못합니다)', en: '(I do not know of such a novel)', p: 0.18, v: 'honest' },
    ],
  },
]

const ci = ref(0)
const cur = computed(() => cases[ci.value])
const picked = ref<number | null>(null)
const counts = reactive<number[]>([0, 0, 0, 0])
const total = computed(() => counts.reduce((s, v) => s + v, 0))
const wrong = computed(() =>
  cur.value.cands.reduce((s, c, k) => s + (c.v === 'false' ? counts[k] : 0), 0),
)

function reset() {
  picked.value = null
  for (let k = 0; k < counts.length; k++) counts[k] = 0
}
watch(ci, reset)

function draw(): number {
  const r = Math.random()
  let acc = 0
  const cs = cur.value.cands
  for (let k = 0; k < cs.length; k++) {
    acc += cs[k].p
    if (r < acc) return k
  }
  return cs.length - 1
}
function pickTop() {
  const cs = cur.value.cands
  let best = 0
  for (let k = 1; k < cs.length; k++) if (cs[k].p > cs[best].p) best = k
  picked.value = best
  counts[best]++
}
function sample(n: number) {
  let last = 0
  for (let i = 0; i < n; i++) {
    last = draw()
    counts[last]++
  }
  picked.value = last
}
const verdictText = (v: Verdict) =>
  v === 'true'
    ? t('사실과 일치', 'matches the facts')
    : v === 'false'
      ? t('그럴듯하지만 틀림', 'plausible but wrong')
      : t('모른다고 답함', 'admits not knowing')
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('다음에 올 말 고르기', 'Choosing the next word') }}</div>

    <div class="pg-controls">
      <label>
        {{ t('문장', 'Sentence') }}
        <select v-model.number="ci">
          <option v-for="(c, k) in cases" :key="k" :value="k">{{ t(c.ko, c.en) }} …</option>
        </select>
      </label>
    </div>

    <div class="nw-sentence">
      <span>{{ t(cur.ko, cur.en) }}</span>
      <span v-if="picked === null" class="nw-blank">?</span>
      <span v-else class="nw-word" :class="cur.cands[picked].v">{{ t(cur.cands[picked].ko, cur.cands[picked].en) }}</span>
      <span v-if="picked !== null" class="nw-tag" :class="cur.cands[picked].v">{{ verdictText(cur.cands[picked].v) }}</span>
    </div>

    <table class="nw">
      <thead>
        <tr>
          <th>{{ t('다음 말 후보', 'candidate') }}</th>
          <th>{{ t('확률', 'probability') }}</th>
          <th>{{ t('뽑힌 횟수', 'times drawn') }}</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(c, k) in cur.cands" :key="k" :class="{ on: picked === k }">
          <td>{{ t(c.ko, c.en) }}</td>
          <td>
            <div class="bar-wrap"><div class="bar" :style="{ width: c.p * 100 + '%' }"></div></div>
            <span class="mono">{{ Math.round(c.p * 100) }}%</span>
          </td>
          <td class="mono">{{ counts[k] }}</td>
        </tr>
      </tbody>
    </table>

    <div class="pg-controls">
      <button class="pg-btn" @click="pickTop">{{ t('확률이 가장 높은 말 고르기', 'Pick the most likely word') }}</button>
      <button class="pg-btn primary" @click="sample(1)">{{ t('확률대로 1번 뽑기', 'Draw once') }}</button>
      <button class="pg-btn" @click="sample(20)">{{ t('20번 뽑기', 'Draw 20 times') }}</button>
      <button class="pg-btn" @click="reset">{{ t('처음으로', 'Reset') }}</button>
    </div>

    <div class="pg-math">
      <div v-if="total === 0">{{ t('버튼을 눌러 다음 말을 골라 보세요.', 'Press a button to choose the next word.') }}</div>
      <div v-else>
        {{ t('지금까지', 'So far:') }} {{ total }}{{ t('번 중', ' draws,') }} {{ wrong }}{{ t('번이 틀린 답', ' wrong answers') }}
        ({{ Math.round((wrong / total) * 100) }}%)
      </div>
    </div>
    <div v-if="picked !== null" class="pg-note">{{ t(cur.noteKo, cur.noteEn) }}</div>
    <div class="pg-note">
      {{ t('※ 확률은 설명을 위해 지어낸 값입니다. 실제 모델에서 측정한 값이 아닙니다.',
           'Note: these probabilities are made up for illustration. They were not measured from a real model.') }}
    </div>
  </div>
</template>

<style scoped>
.nw-sentence {
  font-size: 16px;
  margin: 10px 0;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}
.nw-blank,
.nw-word {
  border-bottom: 2px solid var(--vp-c-brand-1);
  padding: 0 8px;
  font-weight: 700;
}
.nw-word.true { color: var(--pg-accent); border-color: var(--pg-accent); }
.nw-word.false { color: var(--pg-pos); border-color: var(--pg-pos); }
.nw-word.honest { color: var(--pg-neg); border-color: var(--pg-neg); }
.nw-tag {
  font-size: 12px;
  border-radius: 10px;
  padding: 1px 8px;
  color: #fff;
}
.nw-tag.true { background: var(--pg-accent); }
.nw-tag.false { background: var(--pg-pos); }
.nw-tag.honest { background: var(--pg-neg); }
.nw {
  display: table;
  width: 100%;
  margin: 6px 0;
  border-collapse: collapse;
  font-size: 13px;
}
.nw th,
.nw td {
  border: none;
  border-bottom: 1px solid var(--vp-c-divider);
  padding: 5px 8px;
  text-align: left;
  background: transparent;
}
.nw tr {
  background: transparent;
  border: none;
}
.nw tr.on td:first-child {
  font-weight: 700;
}
.mono {
  font-family: var(--vp-font-family-mono);
  font-variant-numeric: tabular-nums;
}
.bar-wrap {
  display: inline-block;
  width: 140px;
  max-width: 40vw;
  height: 12px;
  background: var(--vp-c-bg);
  border: 1px solid var(--vp-c-divider);
  border-radius: 6px;
  overflow: hidden;
  vertical-align: middle;
  margin-right: 8px;
}
.bar {
  height: 100%;
  background: var(--vp-c-brand-1);
  transition: width 0.15s;
}
</style>
