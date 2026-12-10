<script setup lang="ts">
// AI융합개론 W11 · Reading a model card: decide whether a use is appropriate from what the card says.
// The model and every value on the card are fictional.
import { computed, ref } from 'vue'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const sections = [
  { id: 'use', ko: '용도', en: 'Intended use', bodyKo: '한국어와 영어로 하는 일상 대화, 글 요약, 글 다듬기.', bodyEn: 'Everyday conversation, summarizing, and polishing text in Korean and English.' },
  { id: 'out', ko: '용도 밖', en: 'Out of scope', bodyKo: '의료, 법률, 금융에 관한 조언. 채용이나 선발처럼 사람에 대한 중요한 결정.', bodyEn: 'Medical, legal, or financial advice. Important decisions about people, such as hiring or selection.' },
  { id: 'data', ko: '학습 데이터', en: 'Training data', bodyKo: '공개된 웹 문서와 책. 2025년 6월까지의 자료.', bodyEn: 'Public web pages and books, with material up to June 2025.' },
  { id: 'eval', ko: '평가', en: 'Evaluation', bodyKo: '한국어 요약 시험 71점, 영어 요약 시험 78점 (100점 만점).', bodyEn: 'Korean summarization test 71, English summarization test 78 (out of 100).' },
  { id: 'limit', ko: '한계와 치우침', en: 'Limitations and bias', bodyKo: '긴 계산과 최근 사건에 약하다. 직업을 묘사할 때 성별 고정관념이 나타나는 경우가 관찰되었다.', bodyEn: 'Weak at long calculations and recent events. Gender stereotypes were observed in some descriptions of occupations.' },
  { id: 'license', ko: '라이선스', en: 'License', bodyKo: '연구와 개인적 사용은 허용. 상업적 사용은 금지. 사용할 때 출처를 밝혀야 한다.', bodyEn: 'Research and personal use allowed. Commercial use prohibited. Attribution required.' },
]
type Ans = 'ok' | 'care' | 'no'
const cases: { ko: string; en: string; ans: Ans; sec: string; whyKo: string; whyEn: string }[] = [
  {
    ko: '동아리 회의 내용을 받아 적은 글을 요약한다.', en: 'Summarize the notes of a club meeting.',
    ans: 'ok', sec: 'use',
    whyKo: '"용도"에 글 요약이 들어 있습니다. 그래도 요약이 원문과 맞는지는 확인해야 합니다.',
    whyEn: 'Summarizing is listed under "Intended use". You should still check the summary against the original.',
  },
  {
    ko: '병원 앱에 넣어, 환자의 증상을 듣고 약을 추천하게 한다.', en: 'Put it in a hospital app to recommend medicine from a patient\'s symptoms.',
    ans: 'no', sec: 'out',
    whyKo: '"용도 밖"에 의료 조언이 명시되어 있습니다. 만든 쪽에서 하지 말라고 한 쓰임새입니다.',
    whyEn: 'Medical advice is listed under "Out of scope". The makers say not to use it this way.',
  },
  {
    ko: '이 모델을 넣은 앱을 만들어 유료로 판다.', en: 'Build an app containing this model and sell it.',
    ans: 'no', sec: 'license',
    whyKo: '"라이선스"가 상업적 사용을 금지합니다. 성능이 아무리 좋아도 허락되지 않은 쓰임새입니다.',
    whyEn: 'The "License" prohibits commercial use. However good the model is, this use is not permitted.',
  },
  {
    ko: '2026년에 일어난 사건에 대해 물어보고, 그 답을 보고서에 쓴다.', en: 'Ask about an event that happened in 2026 and use the answer in a report.',
    ans: 'care', sec: 'data',
    whyKo: '"학습 데이터"가 2025년 6월까지입니다. 그 뒤의 일은 모델이 알지 못하므로, 답을 다른 자료로 반드시 확인해야 합니다.',
    whyEn: 'The "Training data" ends in June 2025. The model cannot know later events, so the answer must be checked against other material.',
  },
  {
    ko: '여러 직업을 소개하는 어린이 책의 초안을 쓰게 한다.', en: 'Have it draft a children\'s book introducing various occupations.',
    ans: 'care', sec: 'limit',
    whyKo: '"한계와 치우침"에 직업 묘사의 성별 고정관념이 적혀 있습니다. 쓸 수는 있지만 그 점을 살펴 고쳐야 합니다.',
    whyEn: '"Limitations and bias" mentions gender stereotypes in descriptions of occupations. It can be used, but the draft must be reviewed and corrected for that.',
  },
]
const idx = ref(0)
const guess = ref<Ans | null>(null)
const cur = computed(() => cases[idx.value])
const labels: Record<Ans, [string, string]> = {
  ok: ['써도 된다', 'Fine to use'],
  care: ['주의해서 쓴다', 'Use with care'],
  no: ['쓰면 안 된다', 'Must not use'],
}
const order: Ans[] = ['ok', 'care', 'no']
function next() {
  idx.value = (idx.value + 1) % cases.length
  guess.value = null
}
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('모델 카드 읽기', 'Reading a model card') }}</div>

    <div class="mc-card">
      <div class="mc-name">haneul-mini-3b-instruct <span class="mc-fic">{{ t('(가상의 모델)', '(a fictional model)') }}</span></div>
      <div v-for="s in sections" :key="s.id" class="mc-sec" :class="{ hit: guess !== null && cur.sec === s.id }">
        <div class="mc-h">{{ t(s.ko, s.en) }}</div>
        <div>{{ t(s.bodyKo, s.bodyEn) }}</div>
      </div>
    </div>

    <div class="mc-case">
      <span class="mc-num">{{ idx + 1 }} / {{ cases.length }}</span>
      <b>{{ t(cur.ko, cur.en) }}</b>
    </div>
    <div class="pg-controls">
      <button v-for="a in order" :key="a" class="pg-btn"
              :class="{ primary: guess !== null && a === cur.ans }" @click="guess = a">
        {{ t(labels[a][0], labels[a][1]) }}
      </button>
      <button class="pg-btn" @click="next">{{ t('다음 상황', 'Next case') }}</button>
    </div>

    <div v-if="guess !== null" class="pg-math">
      <div>
        <b>{{ guess === cur.ans ? t('맞았습니다.', 'Correct.') : t('다시 생각해 봅시다.', 'Let us think again.') }}</b>
        {{ t('카드에 따른 판단', 'What the card says') }}: <b>{{ t(labels[cur.ans][0], labels[cur.ans][1]) }}</b>
      </div>
      <div class="mc-why">{{ t(cur.whyKo, cur.whyEn) }}</div>
    </div>
    <div class="pg-note">
      {{ t('※ 이 모델과 카드의 내용은 설명을 위해 지어낸 것입니다.', 'Note: this model and everything on its card were invented for illustration.') }}
    </div>
  </div>
</template>

<style scoped>
.mc-card { border: 1px solid var(--vp-c-divider); border-radius: 8px; background: var(--vp-c-bg); padding: 10px 12px; margin: 8px 0; font-size: 13px; }
.mc-name { font-family: var(--vp-font-family-mono); font-weight: 700; margin-bottom: 6px; }
.mc-fic { font-family: var(--vp-font-family-base); font-weight: 400; color: var(--vp-c-text-2); }
.mc-sec { padding: 4px 8px; border-left: 3px solid transparent; border-radius: 3px; margin: 2px 0; }
.mc-sec.hit { border-left-color: var(--pg-accent); background: color-mix(in srgb, var(--pg-accent) 16%, transparent); }
.mc-h { font-weight: 700; font-size: 12px; color: var(--vp-c-text-2); }
.mc-case { margin: 10px 0 6px; font-size: 15px; display: flex; flex-wrap: wrap; gap: 8px; align-items: baseline; }
.mc-num { font-family: var(--vp-font-family-mono); font-size: 12px; color: var(--vp-c-text-2); }
.mc-why { margin-top: 4px; font-family: var(--vp-font-family-base); white-space: normal; }
</style>
