<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 한 번의 비교가 참 순서와 반대로 나올 확률 (책 56.5.6항). 두 방법의 정확도 추정이 독립이고 정규 근사를 쓰면
// 뒤집힘률 = Phi(-Delta / sqrt((2 p (1 - p) / n + 2 s^2) / k)). 표 56.15 와 넷째 측정의 값을 이 식이 근사한다.
const dlt = ref(0.012), ln = ref(Math.log10(2000)), sd = ref(0.01), k = ref(1), p = 0.7
const n = computed(() => Math.round(10 ** ln.value))
const erf = x => { const t = 1 / (1 + 0.3275911 * Math.abs(x)); const y = 1 - (((((1.061405429 * t - 1.453152027) * t) + 1.421413741) * t - 0.284496736) * t + 0.254829592) * t * Math.exp(-x * x); return x >= 0 ? y : -y }
const Phi = z => 0.5 * (1 + erf(z / Math.SQRT2))
const sdDiff = (kk, s, nn) => Math.sqrt((2 * p * (1 - p) / nn + 2 * s * s) / kk)
const flip = (d, kk, s, nn) => Phi(-d / sdDiff(kk, s, nn))
const sx = lin(0, 0.03, 52, 428), sy = lin(0, 0.5, 268, 20)
const cur = kk => path(Array.from({ length: 61 }, (_, i) => { const d = 0.03 * i / 60; return [sx(d), sy(flip(d, kk, sd.value, n.value))] }))
const need = computed(() => { for (let kk = 1; kk <= 500; kk++) if (flip(dlt.value, kk, sd.value, n.value) < 0.05) return kk; return null })
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M52 20 V268 H428" />
      <path :d="cur(1)" fill="none" stroke="#9aa0a6" stroke-width="2" stroke-dasharray="5 4" />
      <path :d="cur(k)" fill="none" stroke="#5c60a8" stroke-width="2.4" />
      <circle :cx="sx(dlt)" :cy="sy(flip(dlt, k, sd, n))" r="6" style="fill: #c2410c" />
      <text v-for="v in [0, 0.01, 0.02, 0.03]" :key="v" class="pg-tick" :x="sx(v)" y="282" text-anchor="middle">{{ v.toFixed(2) }}</text>
      <text v-for="v in [0, 0.1, 0.2, 0.3, 0.4, 0.5]" :key="'y' + v" class="pg-tick" x="48" :y="sy(v) + 3" text-anchor="end">{{ v.toFixed(1) }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">두 방법의 참 정확도 차이</text>
      <text class="pg-tick" x="58" y="14">순서가 뒤집힐 확률</text>
      <text class="pg-tick" x="426" y="34" text-anchor="end">점선: 시드 1개</text>
      <text class="pg-tick" x="426" y="48" text-anchor="end" style="fill: #5c60a8">실선: 시드 {{ k }}개 평균</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>참 차이</span><b>{{ dlt.toFixed(3) }}</b></label><input type="range" min="0.001" max="0.03" step="0.001" v-model.number="dlt" /></div>
      <div class="pg-row"><label><span>시험 문항 수 n (로그 눈금)</span><b>{{ n }}</b></label><input type="range" min="2.5" max="5" step="0.01" v-model.number="ln" /></div>
      <div class="pg-row"><label><span>시드 간 표준편차</span><b>{{ sd.toFixed(3) }}</b></label><input type="range" min="0" max="0.03" step="0.001" v-model.number="sd" /></div>
      <div class="pg-row"><label><span>시드 수 k</span><b>{{ k }}</b></label><input type="range" min="1" max="40" step="1" v-model.number="k" /></div>
      <div class="pg-out">
        <div><span>차이의 표준편차</span><b>{{ sdDiff(k, sd, n).toFixed(4) }}</b></div>
        <div><span>뒤집힐 확률</span><b>{{ (100 * flip(dlt, k, sd, n)).toFixed(1) }}%</b></div>
        <div><span>5% 아래로 내리는 시드 수</span><b>{{ need ?? '500개 초과' }}</b></div>
      </div>
      <div class="pg-note">처음 값(차이 0.012, 시드 하나)은 약 28%입니다. 책의 표 56.15는 0.262입니다. 시드 표준편차를 0으로 두면 20%입니다(책 0.204). 차이를 0.006으로 줄이면 시드 10개에도 17%가 남습니다(책 0.173). 필요한 시드 수는 차이의 제곱에 반비례합니다. 참 정확도는 0.7로 두었고, 정규 근사와 독립 가정을 쓴 식입니다.</div>
    </div>
  </div>
</template>
