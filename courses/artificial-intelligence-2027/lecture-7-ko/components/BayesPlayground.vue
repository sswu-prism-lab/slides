<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const prior = ref(1), sens = ref(90), fpr = ref(5)   // all in percent
const N = 10000
const c = computed(() => {
  const p = prior.value / 100, s = sens.value / 100, f = fpr.value / 100
  const sick = N * p, healthy = N - sick, tp = sick * s, fp = healthy * f
  const post = tp + fp > 0 ? tp / (tp + fp) : 0
  const post2 = post * s + (1 - post) * f > 0 ? post * s / (post * s + (1 - post) * f) : 0
  return { sick, healthy, tp, fn: sick - tp, fp, tn: healthy - fp, post, post2 }
})
const W = 400, X0 = 20
const w = v => (v / N) * W
const pw = computed(() => (c.value.tp + c.value.fp > 0 ? (c.value.tp / (c.value.tp + c.value.fp)) * W : 0))
const n0 = v => Math.round(v).toLocaleString('en-US')
const pct = v => (v * 100).toFixed(1) + '%'
function preset(a, b, d) { prior.value = a; sens.value = b; fpr.value = d }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 250">
      <text :x="X0" y="22" style="font-size: 12px; font-weight: 700; fill: currentColor;">{{ t('10,000 people', '10,000명') }}</text>
      <rect :x="X0" y="32" :width="w(c.tp)" height="38" style="fill: #c2410c;" />
      <rect :x="X0 + w(c.tp)" y="32" :width="w(c.fn)" height="38" style="fill: #fdba74;" />
      <rect :x="X0 + w(c.sick)" y="32" :width="w(c.fp)" height="38" style="fill: #5c60a8;" />
      <rect :x="X0 + w(c.sick) + w(c.fp)" y="32" :width="w(c.tn)" height="38" style="fill: #dbe3ea;" />
      <rect :x="X0" y="32" :width="W" height="38" style="fill: none; stroke: #6b7280; stroke-width: 1;" />
      <text :x="X0" y="88" class="pg-tick">{{ t('with the disease', '질병 있음') }}: {{ n0(c.sick) }}</text>
      <text :x="X0 + W" y="88" text-anchor="end" class="pg-tick">{{ t('without', '질병 없음') }}: {{ n0(c.healthy) }}</text>
      <text :x="X0" y="132" style="font-size: 12px; font-weight: 700; fill: currentColor;">{{ t('People who test positive', '양성 판정을 받은 사람') }}: {{ n0(c.tp + c.fp) }}</text>
      <rect :x="X0" y="142" :width="pw" height="38" style="fill: #c2410c;" />
      <rect :x="X0 + pw" y="142" :width="W - pw" height="38" style="fill: #5c60a8;" />
      <text :x="X0" y="198" class="pg-tick">{{ t('really sick', '실제 환자') }}: {{ n0(c.tp) }}</text>
      <text :x="X0 + W" y="198" text-anchor="end" class="pg-tick">{{ t('false alarms', '잘못된 양성') }}: {{ n0(c.fp) }}</text>
      <text :x="X0 + W / 2" y="234" text-anchor="middle" style="font-size: 15px; font-weight: 700; fill: #c2410c;">P({{ t('disease', '질병') }} | +) = {{ pct(c.post) }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label>{{ t('Prior P(disease)', '사전 확률 P(질병)') }} <b>{{ prior }}%</b></label><input v-model.number="prior" type="range" min="0.1" max="50" step="0.1" /></div>
      <div class="pg-row"><label>{{ t('Sensitivity P(+ | disease)', '민감도 P(+ | 질병)') }} <b>{{ sens }}%</b></label><input v-model.number="sens" type="range" min="50" max="100" step="1" /></div>
      <div class="pg-row"><label>{{ t('False alarm rate P(+ | no disease)', '잘못된 양성 비율 P(+ | 질병 없음)') }} <b>{{ fpr }}%</b></label><input v-model.number="fpr" type="range" min="0" max="50" step="0.5" /></div>
      <div class="pg-btns">
        <button class="ghost" @click="preset(1, 90, 5)">{{ t('Lecture example', '강의의 예') }}</button>
        <button class="ghost" @click="preset(0.1, 90, 5)">{{ t('Rare disease', '드문 질병') }}</button>
        <button class="ghost" @click="preset(20, 95, 2)">{{ t('Spam filter', '스팸 필터') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('True positives', '실제 환자인 양성') }}</span><b>{{ n0(c.tp) }}</b></div>
        <div><span>{{ t('False positives', '잘못된 양성') }}</span><b>{{ n0(c.fp) }}</b></div>
        <div><span>{{ t('After one positive test', '양성 한 번 이후') }}</span><b>{{ pct(c.post) }}</b></div>
        <div><span>{{ t('After two positive tests', '양성 두 번 이후') }}</span><b>{{ pct(c.post2) }}</b></div>
      </div>
      <div class="pg-note">{{ t('The upper bar divides 10,000 people by the prior and by the test result. The lower bar zooms in on the people who test positive: its red part is the posterior. Lower the prior and watch the false alarms take over, even with an accurate test. Which matters more for the posterior: a higher sensitivity or a lower false alarm rate?', '위의 막대는 10,000명을 사전 확률과 검사 결과로 나눈 것입니다. 아래의 막대는 양성 판정을 받은 사람만 확대한 것이고, 빨간 부분이 사후 확률입니다. 사전 확률을 낮추면 정확한 검사에서도 잘못된 양성이 대부분을 차지하게 됩니다. 사후 확률에는 민감도를 높이는 것과 잘못된 양성 비율을 낮추는 것 중 어느 쪽이 더 중요할까요?') }}</div>
    </div>
  </div>
</template>
