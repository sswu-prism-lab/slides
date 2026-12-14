<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// best-of-n (책 정리 55.10.1, 식 55.20, 55.21, 55.23): 고른 것의 순위 분위 u 의 밀도 n u^(n-1), KL = log n - (n - 1) / n.
const ln2 = ref(2), lC = ref(Math.log10(2e5))
const n = computed(() => 2 ** ln2.value), Ctr = computed(() => 10 ** lC.value)
const kl = computed(() => Math.log(n.value) - (n.value - 1) / n.value)
const sx = lin(0, 1, 52, 428), ymax = computed(() => Math.max(4, n.value)), sy = computed(() => lin(0, ymax.value, 268, 30))
const dens = computed(() => path(Array.from({ length: 201 }, (_, k) => { const u = k / 200; return [sx(u), sy.value(Math.min(ymax.value, n.value * u ** (n.value - 1)))] })))
const fmt = v => v >= 1e4 ? (v / 1e4).toFixed(1) + '만' : Math.round(v).toLocaleString()
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M52 30 V268 H428" />
      <path :d="`M52 ${sy(1)} H428`" stroke="#9aa0a6" stroke-width="1.5" stroke-dasharray="4 4" />
      <path :d="dens + ` L428 268 L52 268 Z`" style="fill: #5c60a8; opacity: 0.18" />
      <path :d="dens" fill="none" stroke="#5c60a8" stroke-width="2.4" />
      <text v-for="v in [0, 0.25, 0.5, 0.75, 1]" :key="v" class="pg-tick" :x="sx(v)" y="282" text-anchor="middle">{{ v }}</text>
      <text class="pg-tick" x="48" :y="sy(1) + 3" text-anchor="end">1</text>
      <text class="pg-tick" x="48" y="34" text-anchor="end">{{ ymax }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">점수의 순위 분위 u (1이 최고점)</text>
      <text class="pg-tick" x="58" y="22">고른 응답의 밀도 n u^(n−1)  (점선: 참조 분포)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>후보 수 n</span><b>{{ n }}</b></label><input type="range" min="0" max="9" step="1" v-model.number="ln2" /></div>
      <div class="pg-row"><label><span>학습 한 번의 비용 (추론 횟수, 로그 눈금)</span><b>{{ fmt(Ctr) }}</b></label><input type="range" min="3" max="7" step="0.05" v-model.number="lC" /></div>
      <div class="pg-out">
        <div><span>KL = log n − (n − 1)/n</span><b>{{ kl.toFixed(4) }}</b></div>
        <div><span>기대 점수 √(2 ln n) (정규 점수)</span><b>{{ Math.sqrt(2 * Math.log(n)).toFixed(3) }}</b></div>
        <div><span>요청마다 드는 계산</span><b>{{ n }}배</b></div>
        <div><span>손익분기 요청 수 C/(n − 1)</span><b>{{ n > 1 ? fmt(Ctr / (n - 1)) : '해당 없음' }}</b></div>
      </div>
      <div class="pg-note">후보를 늘리면 고른 응답이 최고점 쪽으로 몰립니다. 이 몰림의 크기가 KL이고, 점수 함수와 참조 분포에 무관합니다. n = 4는 0.636, n = 64는 3.17을 씁니다. 같은 KL을 학습으로 쓰는 것과 같은 축 위에서 견줄 수 있습니다. 점수가 대리 지표라면 몰리는 곳은 대리의 최고점입니다.</div>
    </div>
  </div>
</template>
