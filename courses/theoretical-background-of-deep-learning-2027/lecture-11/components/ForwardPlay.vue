<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 전방 확산의 주변분포 q(x_t) (책 정리 29.2.1). 데이터는 ±1 의 두 점. 선형·코사인 스케줄.
const tt = ref(0.3), sched = ref('linear')
const T = 1000
const abLin = (() => { const out = []; let a = 1; for (let i = 0; i < T; i++) { a *= 1 - (1e-4 + (0.02 - 1e-4) * i / (T - 1)); out.push(a) } return out })()
const abCos = Array.from({ length: T }, (_, i) => Math.cos(((i + 1) / T + 0.008) / 1.008 * Math.PI / 2) ** 2 / Math.cos(0.008 / 1.008 * Math.PI / 2) ** 2)
const ab = computed(() => (sched.value === 'linear' ? abLin : abCos))
const idx = computed(() => Math.max(0, Math.min(T - 1, Math.round(tt.value * T) - 1)))
const a = computed(() => Math.sqrt(ab.value[idx.value])), s = computed(() => Math.sqrt(1 - ab.value[idx.value]))
const lam = computed(() => Math.log(ab.value[idx.value] / (1 - ab.value[idx.value])))
const xs = Array.from({ length: 241 }, (_, i) => -3 + i * 0.025)
const N = (x, m, sd) => Math.exp(-((x - m) ** 2) / (2 * sd * sd)) / (sd * Math.sqrt(2 * Math.PI))
const dens = computed(() => xs.map(x => 0.5 * N(x, a.value, Math.max(s.value, 0.03)) + 0.5 * N(x, -a.value, Math.max(s.value, 0.03))))
const sx = lin(-3, 3, 30, 430), top = computed(() => Math.max(...dens.value, 0.45))
const sy = computed(() => lin(0, top.value, 150, 24))
const lx = lin(0, 1, 44, 430), ly = lin(-10, 10, 282, 186)
const curve = arr => path(arr.filter((_, i) => i % 5 === 4).map((v, k) => [lx((k * 5 + 5) / T), ly(Math.max(-10.5, Math.min(10.5, Math.log(v / (1 - v)))))]))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M30 150 H430" />
      <path :d="path(xs.map((x, i) => [sx(x), sy(dens[i])]))" style="fill: none; stroke: #5c60a8; stroke-width: 2.2" />
      <path :d="path(xs.map(x => [sx(x), sy(N(x, 0, 1))]))" style="fill: none; stroke: #9aa0a6; stroke-width: 1.2; stroke-dasharray: 4 3" />
      <text class="pg-tick" x="34" y="18">x_t의 분포 (데이터는 ±1, 회색 점선은 N(0,1))</text>
      <text v-for="v in [-2, -1, 0, 1, 2]" :key="v" class="pg-tick" :x="sx(v)" y="164" text-anchor="middle">{{ v }}</text>
      <path class="pg-axis" d="M44 186 V282 H430" />
      <path :d="`M44 ${ly(0)} H430`" style="fill: none; stroke: #9aa0a6; stroke-width: 0.8" />
      <path :d="curve(abLin)" :style="{ fill: 'none', stroke: '#c2410c', strokeWidth: sched === 'linear' ? 2.2 : 1, opacity: sched === 'linear' ? 1 : 0.5 }" />
      <path :d="curve(abCos)" :style="{ fill: 'none', stroke: '#4ba08f', strokeWidth: sched === 'cosine' ? 2.2 : 1, opacity: sched === 'cosine' ? 1 : 0.5 }" />
      <path :d="`M${lx(tt)} 186 V282`" style="fill: none; stroke: #5c60a8; stroke-width: 1.2; stroke-dasharray: 3 2" />
      <text class="pg-tick" x="50" y="182">로그 신호 대 잡음 비 λ(t) · <tspan style="fill: #c2410c">선형</tspan> / <tspan style="fill: #4ba08f">코사인</tspan></text>
      <text class="pg-tick" x="40" y="190" text-anchor="end">10</text>
      <text class="pg-tick" x="40" y="286" text-anchor="end">−10</text>
      <text class="pg-tick" x="430" y="296" text-anchor="end">t/T = 1</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>시각 t/T</span><b>{{ tt.toFixed(2) }}</b></label>
        <input type="range" min="0.01" max="1" step="0.01" v-model.number="tt" />
      </div>
      <div class="pg-btns">
        <button :class="sched === 'linear' ? 'alt' : 'ghost'" @click="sched = 'linear'">선형 스케줄</button>
        <button :class="sched === 'cosine' ? 'alt' : 'ghost'" @click="sched = 'cosine'">코사인 스케줄</button>
      </div>
      <div class="pg-out">
        <div><span>ᾱ_t</span><b>{{ ab[idx].toExponential(2) }}</b></div>
        <div><span>신호의 계수 √ᾱ / 잡음의 계수 √(1−ᾱ)</span><b>{{ a.toFixed(3) }} / {{ s.toFixed(3) }}</b></div>
        <div><span>λ_t</span><b>{{ lam.toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">어느 시각이든 x_t = √ᾱ x₀ + √(1−ᾱ) ε 한 줄로 만듭니다. 연쇄를 돌리지 않습니다. 선형 스케줄은 3분의 1 지점에서 이미 두 봉우리가 사라지고 뒤쪽 스텝을 거의 순수한 잡음에 씁니다. 코사인 스케줄은 λ가 0을 지나는 구간에 스텝을 더 고르게 둡니다.</div>
    </div>
  </div>
</template>
