<script setup lang="ts">
// AI융합개론 W9 · Text is cut into tokens before a language model reads it.
// The splits below are hand-made for illustration; real tokenizers differ from model to model.
import { computed, ref } from 'vue'

const props = defineProps<{ lang?: string }>()
const en = computed(() => props.lang === 'en')
const t = (ko: string, e: string) => (en.value ? e : ko)

interface Ex { label: string; tokens: string[]; note: string }
const KO: Ex[] = [
  {
    label: '자주 쓰는 말',
    tokens: ['인공', '지능', '은', ' 다음', ' 말', '을', ' 예측', '한다'],
    note: '자주 쓰이는 낱말은 통째로, 또는 큰 조각으로 나뉩니다.',
  },
  {
    label: '드문 고유 명사',
    tokens: ['성', '신', '여자', '대학교', ' AI', '융', '합', '학', '부'],
    note: '글에 드물게 나오는 낱말은 잘게 쪼개집니다. 쪼개진 조각을 이어 붙이면 처음 보는 낱말도 다룰 수 있습니다.',
  },
  {
    label: '숫자와 날짜',
    tokens: ['202', '6', '년', ' 12', '월', ' 7', '일'],
    note: '숫자는 자릿수와 상관없이 조각납니다. 언어 모델이 긴 계산을 자주 틀리는 이유 가운데 하나입니다.',
  },
  {
    label: '영어 낱말',
    tokens: ['un', 'believ', 'able'],
    note: '영어에서는 접두사, 어간, 접미사와 비슷한 조각으로 나뉘는 일이 많습니다.',
  },
]
const EN: Ex[] = [
  {
    label: 'Common words',
    tokens: ['Art', 'ificial', ' intelligence', ' predicts', ' the', ' next', ' word'],
    note: 'Frequent words stay whole or split into large pieces.',
  },
  {
    label: 'A rare proper noun',
    tokens: ['S', 'ung', 'sh', 'in', ' Women', "'s", ' University'],
    note: 'Words that appear rarely in text are cut into small pieces. Joining pieces lets the model handle words it has never seen.',
  },
  {
    label: 'Numbers and dates',
    tokens: ['December', ' 7', ',', ' 202', '6'],
    note: 'Numbers are cut up without regard to place value. This is one reason language models often get long calculations wrong.',
  },
  {
    label: 'A long word',
    tokens: ['un', 'believ', 'able'],
    note: 'In English, pieces often resemble prefixes, stems, and suffixes.',
  },
]
const list = computed(() => (en.value ? EN : KO))
const idx = ref(0)
const cur = computed(() => list.value[idx.value])
const text = computed(() => cur.value.tokens.join(''))
const show = (s: string) => s.replace(/ /g, '·')
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('글을 토큰으로 나누기', 'Cutting text into tokens') }}</div>

    <div class="pg-controls">
      <button v-for="(e, k) in list" :key="k" class="pg-btn" :class="{ primary: idx === k }" @click="idx = k">{{ e.label }}</button>
    </div>

    <div class="tk-text">{{ text }}</div>
    <div class="tk-row">
      <span v-for="(tok, k) in cur.tokens" :key="k" class="tk" :class="'c' + (k % 4)">{{ show(tok) }}</span>
    </div>

    <div class="pg-math">
      <div>{{ t('글자 수', 'Characters') }}: {{ text.length }} · {{ t('토큰 수', 'Tokens') }}: <b>{{ cur.tokens.length }}</b></div>
    </div>
    <div class="pg-note">{{ cur.note }}</div>
    <div class="pg-note">
      {{ t('※ 가운뎃점(·)은 띄어쓰기를 나타냅니다. 나누는 방식은 설명을 위해 손으로 정한 것이며, 실제로는 모델마다 다릅니다.',
           'Note: the middle dot (·) marks a space. The splits were made by hand for illustration; in reality they differ from model to model.') }}
    </div>
  </div>
</template>

<style scoped>
.tk-text { font-size: 16px; margin: 10px 0 6px; }
.tk-row { display: flex; flex-wrap: wrap; gap: 4px; margin: 6px 0 10px; }
.tk {
  font-family: var(--vp-font-family-mono);
  font-size: 14px;
  padding: 3px 7px;
  border-radius: 5px;
  border: 1px solid var(--vp-c-divider);
  color: var(--vp-c-text-1);
}
.tk.c0 { background: color-mix(in srgb, var(--pg-accent) 22%, transparent); }
.tk.c1 { background: color-mix(in srgb, var(--pg-pos) 20%, transparent); }
.tk.c2 { background: color-mix(in srgb, var(--pg-neg) 20%, transparent); }
.tk.c3 { background: color-mix(in srgb, var(--pg-grad) 22%, transparent); }
</style>
