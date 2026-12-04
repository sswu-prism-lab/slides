<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const CORPUS = ['the student reads the book', 'the student writes the code', 'the teacher reads the paper', 'a student reads a paper', 'the teacher writes the book',
  'the student asks the teacher a question', 'the teacher answers the question', 'a robot reads the code', 'the robot writes a paper', 'the student likes the robot',
  'the teacher likes the book', 'a robot asks a question', 'the student answers the question', 'the robot likes the student', 'the teacher asks the student a question', 'a student writes the paper']
const END = '</s>', START = '<s>'
// counts[n][context] = { word: count } for n = 1, 2, 3
const COUNTS = { 1: {}, 2: {}, 3: {} }
for (const s of CORPUS) {
  const w = [START, START, ...s.split(' '), END]
  for (let i = 2; i < w.length; i++) for (const n of [1, 2, 3]) {
    const ctx = w.slice(i - n + 1, i).join(' ')
    const c = (COUNTS[n][ctx] = COUNTS[n][ctx] || {}); c[w[i]] = (c[w[i]] || 0) + 1
  }
}
function mulberry32(a) { return () => { a = (a + 0x6D2B79F5) | 0; let x = Math.imul(a ^ (a >>> 15), 1 | a); x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x; return ((x ^ (x >>> 14)) >>> 0) / 4294967296 } }
let rnd = mulberry32(7)
const n = ref(2), temp = ref(1), words = ref([]), done = ref(false), lastP = ref(null)
const context = computed(() => [START, START, ...words.value].slice(words.value.length + 2 - (n.value - 1)).join(' '))
const dist = computed(() => {
  const c = COUNTS[n.value][context.value] || {}
  const items = Object.keys(c).sort().map(w => ({ w, c: c[w], q: Math.pow(c[w], 1 / temp.value) }))
  const z = items.reduce((a, b) => a + b.q, 0)
  items.forEach(it => { it.p = it.q / z })
  return items.sort((a, b) => b.p - a.p || (a.w < b.w ? -1 : 1))
})
function next() {
  if (done.value) return
  const u = rnd(); let acc = 0, pick = dist.value[dist.value.length - 1]
  for (const it of dist.value) { acc += it.p; if (u < acc) { pick = it; break } }
  lastP.value = pick.p
  if (pick.w === END || words.value.length >= 11) { if (pick.w !== END) words.value = [...words.value, pick.w]; done.value = true } else words.value = [...words.value, pick.w]
}
function finish() { for (let i = 0; i < 20 && !done.value; i++) next() }
function restart() { words.value = []; done.value = false; lastP.value = null }
function setN(v) { n.value = v; restart() }
const inCorpus = computed(() => done.value && CORPUS.includes(words.value.join(' ')))
const show = computed(() => dist.value.slice(0, 8))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 290">
      <text x="12" y="20" class="pg-tick">{{ t('generated sentence', '생성된 문장') }}</text>
      <foreignObject x="10" y="26" width="420" height="52">
        <div xmlns="http://www.w3.org/1999/xhtml" style="font-size: 15px; font-weight: 700; line-height: 1.3; color: #5c60a8;">{{ words.join(' ') || '…' }}<span v-if="done" style="color: #4ba08f;"> ■</span></div>
      </foreignObject>
      <text x="12" y="98" class="pg-tick">{{ done ? t('the sentence has ended', '문장이 끝났습니다') : t('probability of the next word, given the context', '문맥이 주어졌을 때 다음 단어의 확률') }}</text>
      <g v-if="!done">
        <g v-for="(it, i) in show" :key="it.w">
          <text x="92" :y="120 + i * 21" text-anchor="end" style="font-size: 12px; fill: currentColor;">{{ it.w === END ? t('(end)', '(끝)') : it.w }}</text>
          <rect x="100" :y="109 + i * 21" :width="Math.max(1, it.p * 270)" height="14" style="fill: #5c60a8;" />
          <text :x="106 + it.p * 270" :y="120 + i * 21" class="pg-tick">{{ it.p.toFixed(2) }}</text>
        </g>
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button v-for="v in [1, 2, 3]" :key="v" :class="{ ghost: n !== v }" @click="setN(v)">{{ ['', t('unigram', '유니그램'), t('bigram', '바이그램'), t('trigram', '트라이그램')][v] }}</button>
      </div>
      <div class="pg-btns">
        <button v-for="v in [0.5, 1, 2]" :key="v" :class="{ ghost: temp !== v }" @click="temp = v">T = {{ v }}</button>
      </div>
      <div class="pg-btns">
        <button @click="next">{{ t('Next word', '다음 단어') }}</button><button @click="finish">{{ t('Finish', '끝까지') }}</button>
        <button class="alt" @click="restart">{{ t('New sentence', '새 문장') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Context', '문맥') }}</span><b>{{ n === 1 ? t('(none)', '(없음)') : context.replaceAll('<s>', '^') }}</b></div>
        <div><span>{{ t('Possible next words', '가능한 다음 단어') }}</span><b>{{ done ? '–' : dist.length }}</b></div>
        <div><span>{{ t('Probability of the last choice', '마지막 선택의 확률') }}</span><b>{{ lastP === null ? '–' : lastP.toFixed(2) }}</b></div>
        <div><span>{{ t('Sentence is in the corpus', '말뭉치에 있는 문장') }}</span><b>{{ done ? (inCorpus ? t('yes', '예') : t('no', '아니오')) : '–' }}</b></div>
      </div>
      <div class="pg-note">{{ t('An n-gram model built from 16 short sentences about a student, a teacher, and a robot. It writes one word at a time by sampling from the bars. A unigram model ignores the context and produces word salad. A bigram model looks at one word and makes locally sensible text, including sentences that are not in the corpus. A trigram model mostly repeats the corpus. The temperature T reshapes the bars: a low T prefers the likeliest word, and a high T makes rare words more likely. (^ marks the start of a sentence.)', '학생, 교사, 로봇에 대한 짧은 문장 16개로 만든 n-그램 모델입니다. 막대에서 표집해서 한 단어씩 씁니다. 유니그램 모델은 문맥을 무시해서 단어를 아무렇게나 늘어놓습니다. 바이그램 모델은 한 단어를 보고 부분적으로 그럴듯한 글을 만들며, 말뭉치에 없는 문장도 만듭니다. 트라이그램 모델은 대체로 말뭉치를 되풀이합니다. 온도 T는 막대의 모양을 바꿉니다. T가 낮으면 가장 그럴듯한 단어를 고르고, 높으면 드문 단어가 더 자주 나옵니다. (^는 문장의 시작입니다.)') }}</div>
    </div>
  </div>
</template>
