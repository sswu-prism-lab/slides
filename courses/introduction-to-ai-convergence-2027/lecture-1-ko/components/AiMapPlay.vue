<script setup>
// Introduction to AI Convergence W1: where does each system sit on the map
// AI > machine learning > deep learning > generative AI?
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)

// 0: not AI, 1: AI (rules written by people), 2: machine learning, 3: deep learning, 4: generative AI
const levels = [
  ['Not AI', 'AI가 아님'],
  ['AI (hand-written rules)', 'AI (사람이 쓴 규칙)'],
  ['Machine learning', '기계학습'],
  ['Deep learning', '딥러닝'],
  ['Generative AI', '생성형 AI'],
]
const items = [
  { en: 'A calculator that only does arithmetic', ko: '사칙연산만 하는 계산기', level: 0,
    whyEn: 'It carries out fixed calculations in a fixed order. It does not judge a situation or choose among actions toward a goal.',
    whyKo: '정해진 계산을 정해진 순서로 수행할 뿐입니다. 상황을 보고 판단하거나 목표를 위해 선택하는 일이 없습니다.' },
  { en: 'Deep Blue, which beat the world chess champion in 1997', ko: '1997년 체스 세계 챔피언을 이긴 Deep Blue', level: 1,
    whyEn: 'It searched possible moves very deeply and scored positions with criteria designed by people. Learning from data was not at its core.',
    whyKo: '가능한 수를 아주 깊이 탐색하고, 사람이 설계한 기준으로 국면을 평가했습니다. 데이터에서 스스로 배운 것이 중심은 아니었습니다.' },
  { en: 'A spam filter that learns from labeled emails', ko: '받은 메일을 보고 스팸 여부를 배우는 스팸 필터', level: 2,
    whyEn: 'It sees many emails marked "spam" or "not spam" and finds the distinguishing rule itself. No deep neural network is needed.',
    whyKo: '"스팸" 또는 "정상"으로 표시된 메일을 많이 보고 구별하는 규칙을 스스로 찾습니다. 깊은 신경망이 없어도 됩니다.' },
  { en: 'An image classifier that names the object in a photo', ko: '사진 속 물체를 알아맞히는 이미지 분류기', level: 3,
    whyEn: 'A neural network with many layers learns features by itself from a huge number of photos. It classifies; it does not produce new content.',
    whyKo: '여러 층으로 쌓은 신경망이 수많은 사진에서 스스로 특징을 배웁니다. 새 내용을 만들지는 않고 분류만 합니다.' },
  { en: 'AlphaGo, which beat Lee Sedol at Go in 2016', ko: '2016년 바둑에서 이세돌 9단을 이긴 AlphaGo', level: 3,
    whyEn: 'Deep neural networks learned from game records and from games against itself, combined with look-ahead search.',
    whyKo: '깊은 신경망이 기보와 자기 자신과의 대국에서 배웠고, 여기에 수읽기(탐색)를 결합했습니다.' },
  { en: 'A conversational AI that answers questions in text', ko: '질문에 글로 답하는 대화형 AI', level: 4,
    whyEn: 'A very large neural network produces new text by predicting what comes next.',
    whyKo: '거대한 신경망이 다음에 올 말을 예측하며 새 글을 만들어 냅니다.' },
  { en: 'A tool that draws a picture from a sentence', ko: '문장을 입력하면 그림을 그려 주는 도구', level: 4,
    whyEn: 'A neural network trained on a huge number of images and captions produces a new image.',
    whyKo: '수많은 그림과 설명으로 학습한 신경망이 새 그림을 만들어 냅니다.' },
  { en: 'An air conditioner that turns on above 26 °C', ko: '온도가 26도를 넘으면 켜지는 에어컨', level: 0,
    whyEn: 'It follows a single rule and is not usually called AI. Still, the border between "automatic" and "intelligent" is not sharp.',
    whyKo: '규칙 하나를 그대로 따르는 자동 장치입니다. 보통은 AI라고 부르지 않습니다. 다만 "자동"과 "지능"의 경계는 뚜렷하지 않습니다.' },
]
const idx = ref(0)
const guess = ref(null)
const cur = computed(() => items[idx.value])
const shown = computed(() => (guess.value === null ? -1 : cur.value.level))
function next() { idx.value = (idx.value + 1) % items.length; guess.value = null }
</script>

<template>
  <div class="pg" style="grid-template-columns: 1.25fr 1fr;">
    <svg viewBox="0 0 460 250" role="img"
         :aria-label="t('Nested regions: generative AI inside deep learning inside machine learning inside AI', '인공지능 안에 기계학습, 그 안에 딥러닝, 그 안에 생성형 AI가 들어 있는 그림')">
      <rect x="6" y="6" width="448" height="238" rx="10" :class="['reg', 'r0', { on: shown === 0 }]" />
      <text x="18" y="26" class="lab">{{ t(...levels[0]) }}</text>
      <ellipse cx="240" cy="134" rx="200" ry="104" :class="['reg', { on: shown === 1 }]" />
      <text x="240" y="52" text-anchor="middle" class="lab">{{ t('Artificial intelligence (AI)', '인공지능 (AI)') }}</text>
      <ellipse cx="240" cy="146" rx="150" ry="78" :class="['reg', { on: shown === 2 }]" />
      <text x="240" y="90" text-anchor="middle" class="lab">{{ t(...levels[2]) }}</text>
      <ellipse cx="240" cy="158" rx="104" ry="54" :class="['reg', { on: shown === 3 }]" />
      <text x="240" y="126" text-anchor="middle" class="lab">{{ t(...levels[3]) }}</text>
      <ellipse cx="240" cy="172" rx="62" ry="28" :class="['reg', { on: shown === 4 }]" />
      <text x="240" y="177" text-anchor="middle" class="lab">{{ t(...levels[4]) }}</text>
    </svg>
    <div class="pg-ctrl">
      <div><span class="am-num">{{ idx + 1 }} / {{ items.length }}</span> <b>{{ t(cur.en, cur.ko) }}</b></div>
      <div class="pg-note" style="opacity: 1;">{{ t('Where does it belong? Choose the innermost region that fits.', '어디에 속할까요? 들어맞는 가장 안쪽 영역을 고르세요.') }}</div>
      <div class="pg-btns">
        <button v-for="(l, k) in levels" :key="k" :class="{ ghost: !(guess !== null && k === cur.level) }" @click="guess = k">{{ t(...l) }}</button>
      </div>
      <div v-if="guess !== null" class="pg-out" style="display: block;">
        <b>{{ guess === cur.level ? t('Correct.', '맞았습니다.') : t('Let us think again.', '다시 생각해 봅시다.') }}</b>
        {{ t('Best fit', '가장 잘 맞는 자리') }}: <b>{{ t(...levels[cur.level]) }}</b><br />
        {{ t(cur.whyEn, cur.whyKo) }}
      </div>
      <div class="pg-btns"><button class="alt" @click="next">{{ t('Next example', '다음 예시') }}</button></div>
    </div>
  </div>
</template>

<style scoped>
.reg { fill: #ffffff; stroke: #8a8fb5; stroke-width: 1.5; transition: fill 0.15s; }
.reg.r0 { stroke-dasharray: 5 4; }
.reg.on { fill: #5c60a8; fill-opacity: 0.4; stroke: #5c60a8; stroke-width: 2.5; }
.lab { font-size: 12px; fill: #1f2340; }
.am-num { font-variant-numeric: tabular-nums; color: #5c60a8; font-weight: 700; margin-right: 0.3rem; }
</style>
