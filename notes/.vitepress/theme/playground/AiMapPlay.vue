<script setup lang="ts">
// AI융합개론 W1 · Where does each system sit on the map AI ⊃ machine learning ⊃ deep learning ⊃ generative AI?
import { computed, ref } from 'vue'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

// 0: not AI, 1: AI (rules written by people), 2: machine learning, 3: deep learning, 4: generative AI
const levels = [
  { ko: 'AI가 아님', en: 'Not AI' },
  { ko: 'AI (사람이 쓴 규칙)', en: 'AI (hand-written rules)' },
  { ko: '기계학습', en: 'Machine learning' },
  { ko: '딥러닝', en: 'Deep learning' },
  { ko: '생성형 AI', en: 'Generative AI' },
]

interface Item { ko: string; en: string; level: number; whyKo: string; whyEn: string }
const items: Item[] = [
  {
    ko: '사칙연산만 하는 계산기',
    en: 'A calculator that only does arithmetic',
    level: 0,
    whyKo: '정해진 계산을 정해진 순서로 수행할 뿐입니다. 상황을 보고 판단하거나 목표를 위해 선택하는 일이 없습니다.',
    whyEn: 'It carries out fixed calculations in a fixed order. It does not judge a situation or choose among actions toward a goal.',
  },
  {
    ko: '1997년 체스 세계 챔피언을 이긴 Deep Blue',
    en: 'Deep Blue, which beat the world chess champion in 1997',
    level: 1,
    whyKo: '가능한 수를 아주 깊이 탐색하고, 사람이 설계한 기준으로 국면을 평가했습니다. 지능적인 행동을 하지만 데이터에서 스스로 배운 것이 중심은 아니었습니다.',
    whyEn: 'It searched possible moves very deeply and scored positions with criteria designed by people. It acted intelligently, but learning from data was not at its core.',
  },
  {
    ko: '받은 메일을 보고 스팸 여부를 배우는 스팸 필터',
    en: 'A spam filter that learns from labeled emails',
    level: 2,
    whyKo: '"스팸" 또는 "정상"으로 표시된 메일을 많이 보고 구별하는 규칙을 스스로 찾습니다. 규칙을 사람이 쓰지 않고 데이터에서 배우므로 기계학습입니다. 깊은 신경망이 없어도 됩니다.',
    whyEn: 'It sees many emails marked "spam" or "not spam" and finds the distinguishing rule itself. The rule is learned from data rather than written by a person, so it is machine learning. No deep neural network is needed.',
  },
  {
    ko: '사진 속 물체를 알아맞히는 이미지 분류기',
    en: 'An image classifier that names the object in a photo',
    level: 3,
    whyKo: '여러 층으로 쌓은 신경망이 수많은 사진에서 스스로 특징을 배웁니다. 기계학습 중에서도 깊은 신경망을 쓰는 딥러닝입니다. 새 내용을 만들지는 않고 분류만 합니다.',
    whyEn: 'A neural network with many layers learns features by itself from a huge number of photos. This is deep learning, the part of machine learning that uses deep neural networks. It classifies; it does not produce new content.',
  },
  {
    ko: '2016년 바둑에서 이세돌 9단을 이긴 AlphaGo',
    en: 'AlphaGo, which beat Lee Sedol at Go in 2016',
    level: 3,
    whyKo: '깊은 신경망이 기보와 자기 자신과의 대국에서 배웠고, 여기에 수읽기(탐색)를 결합했습니다. 중심 기술은 딥러닝입니다.',
    whyEn: 'Deep neural networks learned from game records and from games against itself, combined with look-ahead search. The core technology is deep learning.',
  },
  {
    ko: '질문에 글로 답하는 대화형 AI',
    en: 'A conversational AI that answers questions in text',
    level: 4,
    whyKo: '거대한 신경망이 다음에 올 말을 예측하며 새 글을 만들어 냅니다. 딥러닝 가운데 새 내용을 만드는 생성형 AI입니다.',
    whyEn: 'A very large neural network produces new text by predicting what comes next. Within deep learning, this is generative AI, which produces new content.',
  },
  {
    ko: '문장을 입력하면 그림을 그려 주는 도구',
    en: 'A tool that draws a picture from a sentence',
    level: 4,
    whyKo: '수많은 그림과 설명으로 학습한 신경망이 새 그림을 만들어 냅니다. 글이 아니라 그림을 만들 뿐, 역시 생성형 AI입니다.',
    whyEn: 'A neural network trained on a huge number of images and captions produces a new image. It makes pictures instead of text, but it is also generative AI.',
  },
  {
    ko: '온도가 26도를 넘으면 켜지는 에어컨',
    en: 'An air conditioner that turns on above 26 °C',
    level: 0,
    whyKo: '규칙 하나를 그대로 따르는 자동 장치입니다. 보통은 AI라고 부르지 않습니다. 다만 "자동"과 "지능" 사이의 경계는 뚜렷하지 않고, 사람마다 긋는 자리가 다릅니다.',
    whyEn: 'It is an automatic device following a single rule, and is not usually called AI. Still, the border between "automatic" and "intelligent" is not sharp, and people draw it in different places.',
  },
]

const idx = ref(0)
const guess = ref<number | null>(null)
const cur = computed(() => items[idx.value])
const correct = computed(() => guess.value === cur.value.level)
const shown = computed(() => (guess.value === null ? -1 : cur.value.level))

function pick(k: number) {
  guess.value = k
}
function next() {
  idx.value = (idx.value + 1) % items.length
  guess.value = null
}
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('AI 지도에서 자리 찾기', 'Finding the place on the AI map') }}</div>

    <div class="am-item">
      <span class="am-num">{{ idx + 1 }} / {{ items.length }}</span>
      <b>{{ t(cur.ko, cur.en) }}</b>
    </div>

    <div class="pg-scroll">
      <svg viewBox="0 0 460 250" class="am-svg" role="img"
           :aria-label="t('인공지능 안에 기계학습, 그 안에 딥러닝, 그 안에 생성형 AI가 들어 있는 그림', 'Nested regions: generative AI inside deep learning inside machine learning inside AI')">
        <rect x="6" y="6" width="448" height="238" rx="10" :class="['reg', 'r0', { on: shown === 0 }]" />
        <text x="18" y="26" class="lab">{{ t('AI가 아님', 'Not AI') }}</text>
        <ellipse cx="240" cy="134" rx="200" ry="104" :class="['reg', { on: shown === 1 }]" />
        <text x="240" y="52" text-anchor="middle" class="lab">{{ t('인공지능 (AI)', 'Artificial intelligence (AI)') }}</text>
        <ellipse cx="240" cy="146" rx="150" ry="78" :class="['reg', { on: shown === 2 }]" />
        <text x="240" y="90" text-anchor="middle" class="lab">{{ t('기계학습', 'Machine learning') }}</text>
        <ellipse cx="240" cy="158" rx="104" ry="54" :class="['reg', { on: shown === 3 }]" />
        <text x="240" y="126" text-anchor="middle" class="lab">{{ t('딥러닝', 'Deep learning') }}</text>
        <ellipse cx="240" cy="172" rx="62" ry="28" :class="['reg', { on: shown === 4 }]" />
        <text x="240" y="177" text-anchor="middle" class="lab">{{ t('생성형 AI', 'Generative AI') }}</text>
      </svg>
    </div>

    <div class="pg-controls">
      <span>{{ t('어디에 속할까요?', 'Where does it belong?') }}</span>
      <button v-for="(l, k) in levels" :key="k" class="pg-btn"
              :class="{ primary: guess !== null && k === cur.level }" @click="pick(k)">
        {{ t(l.ko, l.en) }}
      </button>
    </div>

    <div v-if="guess !== null" class="pg-math">
      <div>
        <b>{{ correct ? t('맞았습니다.', 'Correct.') : t('다시 생각해 봅시다.', 'Let us think again.') }}</b>
        {{ t('가장 잘 맞는 자리', 'Best fit') }}: <b>{{ t(levels[cur.level].ko, levels[cur.level].en) }}</b>
      </div>
      <div class="am-why">{{ t(cur.whyKo, cur.whyEn) }}</div>
    </div>

    <div class="pg-controls">
      <button class="pg-btn" @click="next">{{ t('다음 예시', 'Next example') }}</button>
    </div>
    <div class="pg-note">
      {{ t('안쪽 영역은 바깥 영역에 포함됩니다. 예를 들어 딥러닝은 모두 기계학습이고, 기계학습은 모두 AI입니다. 여기서는 가장 안쪽의 자리를 답으로 봅니다.',
           'Each inner region is contained in the outer ones: all deep learning is machine learning, and all machine learning is AI. The answer here is the innermost region that fits.') }}
    </div>
  </div>
</template>

<style scoped>
.am-item {
  margin: 8px 0;
  font-size: 15px;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: baseline;
}
.am-num {
  font-family: var(--vp-font-family-mono);
  font-size: 12px;
  color: var(--vp-c-text-2);
}
.am-svg {
  width: 100%;
  max-width: 460px;
  min-width: 300px;
  display: block;
  margin: 4px auto;
}
.reg {
  fill: var(--vp-c-bg);
  stroke: var(--vp-c-text-3);
  stroke-width: 1.5;
  transition: fill 0.15s;
}
.reg.r0 { stroke-dasharray: 5 4; }
.reg.on {
  fill: var(--pg-accent);
  fill-opacity: 0.45;
  stroke: var(--pg-accent);
  stroke-width: 2.5;
}
.lab {
  font-size: 12px;
  fill: var(--vp-c-text-1);
}
.am-why {
  margin-top: 4px;
  font-family: var(--vp-font-family-base);
  white-space: normal;
}
</style>
