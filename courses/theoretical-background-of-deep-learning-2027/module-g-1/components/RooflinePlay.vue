<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 루프라인 (책 식 53.3): P(I) = min(pi, beta I). 연산 강도는 53.3.2항의 손계산 (fp32, 원소당 4바이트).
const lpi = ref(Math.log10(300)), lbeta = ref(Math.log10(2)), lI = ref(0)
const pi = computed(() => 10 ** lpi.value), beta = computed(() => 10 ** lbeta.value), I = computed(() => 10 ** lI.value)
const ops = [['원소별 덧셈', 1 / 12], ['층 정규화', 1], ['어텐션, 점수 실체화 (d_h = 64)', 32], ['행렬곱 n = 512', 512 / 6], ['행렬곱 n = 4096', 4096 / 6]]
const P = i => Math.min(pi.value, beta.value * i), Istar = computed(() => pi.value / beta.value)
const sx = lin(-2, 4, 52, 428), sy = lin(-2, 3.2, 268, 20), cl = v => Math.max(-2, Math.min(3.2, v))
const roof = computed(() => path(Array.from({ length: 121 }, (_, k) => { const e = -2 + 6 * k / 120; return [sx(e), sy(cl(Math.log10(P(10 ** e))))] })))
const fmt = v => v >= 100 ? v.toFixed(0) : v >= 1 ? v.toFixed(1) : v.toFixed(3)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M52 20 V268 H428" />
      <path :d="roof" fill="none" stroke="#5c60a8" stroke-width="2.4" />
      <path :d="`M${sx(cl(Math.log10(Istar)))} 268 V20`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <g v-for="o in ops" :key="o[0]">
        <circle :cx="sx(Math.log10(o[1]))" :cy="sy(cl(Math.log10(P(o[1]))))" r="3.5" style="fill: #9aa0a6" />
      </g>
      <circle :cx="sx(lI)" :cy="sy(cl(Math.log10(P(I))))" r="6" style="fill: #c2410c" />
      <text v-for="e in [-2, -1, 0, 1, 2, 3, 4]" :key="e" class="pg-tick" :x="sx(e)" y="282" text-anchor="middle">{{ 10 ** e }}</text>
      <text v-for="e in [-2, -1, 0, 1, 2, 3]" :key="'y' + e" class="pg-tick" x="48" :y="sy(e) + 3" text-anchor="end">{{ 10 ** e }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">연산 강도 I (FLOP/B, 로그 눈금)</text>
      <text class="pg-tick" x="58" y="14">낼 수 있는 성능 (TFLOP/s, 로그 눈금)</text>
      <text class="pg-tick" :x="sx(cl(Math.log10(Istar))) + 4" y="34">임계 강도 I*</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>최대 연산 성능 π (TFLOP/s)</span><b>{{ fmt(pi) }}</b></label><input type="range" min="1" max="3" step="0.01" v-model.number="lpi" /></div>
      <div class="pg-row"><label><span>메모리 대역폭 β (TB/s)</span><b>{{ fmt(beta) }}</b></label><input type="range" min="-1.3" max="1" step="0.01" v-model.number="lbeta" /></div>
      <div class="pg-row"><label><span>연산 강도 I (FLOP/B)</span><b>{{ fmt(I) }}</b></label><input type="range" min="-2" max="4" step="0.01" v-model.number="lI" /></div>
      <div class="pg-btns">
        <button v-for="o in ops" :key="o[0]" class="ghost" @click="lI = Math.log10(o[1])">{{ o[0] }}</button>
      </div>
      <div class="pg-out">
        <div><span>임계 강도 I* = π / β</span><b>{{ fmt(Istar) }} FLOP/B</b></div>
        <div><span>낼 수 있는 성능</span><b>{{ fmt(P(I)) }} TFLOP/s ({{ (100 * P(I) / pi).toFixed(P(I) / pi < 0.1 ? 2 : 0) }}%)</b></div>
        <div><span>병목</span><b>{{ I < Istar ? '대역폭 (데이터를 나르는 속도)' : '계산' }}</b></div>
      </div>
      <div class="pg-note">처음 값은 예제 53.3.1의 가속기입니다. 층 정규화는 지붕의 0.67%에 묶이고, FLOPs를 줄여도 점이 같은 기울어진 선 위에서 움직일 뿐입니다. 융합으로 강도를 올리면 오른쪽으로 갑니다. 회색 점은 53.3.2항에서 센 연산들입니다.</div>
    </div>
  </div>
</template>
