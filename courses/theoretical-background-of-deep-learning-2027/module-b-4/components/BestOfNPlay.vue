<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// pass@n = 1 - (1-p)^n (책 식 38.11)과, 검증자를 속이는 오답이 섞였을 때 달성되는 정확도.
// 단순화: 검증자는 정답을 정확히 알아보지만, 오답 가운데 비율 f는 언제나 가장 높은 점수를 받는다.
const p = ref(0.15), f = ref(0.02), ln = ref(4)
const n = computed(() => Math.round(2 ** ln.value))
const pass = k => 1 - (1 - p.value) ** k
const acc = k => (1 - (1 - p.value) * f.value) ** k - ((1 - p.value) * (1 - f.value)) ** k
const sx = lin(0, 9, 44, 426), sy = lin(0, 1, 276, 14)
const curve = g => { let s = ''; for (let i = 0; i <= 180; i++) { const x = 9 * i / 180; s += (i ? 'L' : 'M') + sx(x).toFixed(1) + ' ' + sy(g(2 ** x)).toFixed(1) + ' ' } return s }
const cp = computed(() => curve(pass)), ca = computed(() => curve(acc))
const peak = computed(() => { let b = 1, v = 0; for (let k = 1; k <= 512; k++) { const a = acc(k); if (a > v) { v = a; b = k } } return [b, v] })
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 14 V276 H426" />
      <path :d="cp" fill="none" stroke="#9aa0a6" stroke-width="2" stroke-dasharray="6 4" />
      <path :d="ca" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <path :d="`M${sx(ln)} 14 V276`" stroke="#c2410c" stroke-width="1" stroke-dasharray="4 3" />
      <circle :cx="sx(ln)" :cy="sy(acc(n))" r="5.5" fill="#c2410c" />
      <circle :cx="sx(Math.log2(peak[0]))" :cy="sy(peak[1])" r="4" fill="#4ba08f" />
      <text v-for="k in [0, 2, 4, 6, 8]" :key="k" class="pg-tick" :x="sx(k)" y="290" text-anchor="middle">{{ 2 ** k }}</text>
      <text v-for="v in [0.25, 0.5, 0.75, 1]" :key="v" class="pg-tick" x="40" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="52" y="24">가로축: 표본 수 n (로그 눈금)</text>
      <text class="pg-tick" x="424" y="150" text-anchor="end" fill="#9aa0a6">점선: pass@n (상한)</text>
      <text class="pg-tick" x="424" y="166" text-anchor="end" fill="#5c60a8">실선: 고른 표본의 정확도</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>한 표본이 맞을 확률 p</span><b>{{ p.toFixed(2) }}</b></label><input type="range" min="0.02" max="0.6" step="0.01" v-model.number="p" /></div>
      <div class="pg-row"><label><span>오답 중 검증자를 속이는 비율</span><b>{{ (100 * f).toFixed(1) }}%</b></label><input type="range" min="0" max="0.1" step="0.001" v-model.number="f" /></div>
      <div class="pg-row"><label><span>표본 수 n</span><b>{{ n }}</b></label><input type="range" min="0" max="9" step="0.05" v-model.number="ln" /></div>
      <div class="pg-out">
        <div><span>pass@n</span><b>{{ pass(n).toFixed(3) }}</b></div>
        <div><span>고른 표본의 정확도</span><b>{{ acc(n).toFixed(3) }}</b></div>
        <div><span>둘의 격차</span><b>{{ (pass(n) - acc(n)).toFixed(3) }}</b></div>
        <div><span>정확도의 정점</span><b>n = {{ peak[0] }}, {{ peak[1].toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">속이는 비율이 0이면 두 곡선이 같습니다. 조금이라도 있으면 정확도가 정점을 지나 내려옵니다. 이 계산은 속이는 표본이 언제나 뽑히는 극단을 가정한 것이고, 책의 실습(점수에 +3)과는 수치가 다릅니다.</div>
    </div>
  </div>
</template>
