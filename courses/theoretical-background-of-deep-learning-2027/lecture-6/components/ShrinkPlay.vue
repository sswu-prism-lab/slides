<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 경사하강 t스텝의 수축 인자 1-(1-ηs²)^t 와 능형의 s²/(s²+λ) (책 식 10.9, 10.10. 1/n 인자 없음).
const lt = ref(1.5), eta = ref(0.1), lmul = ref(0)      // lt = log10 t, lmul = log10(λ ηt)
const t = computed(() => Math.round(10 ** lt.value))
const lam = computed(() => 10 ** lmul.value / (eta.value * t.value))
const sx = lin(-2, 0.5, 44, 428), sy = lin(0, 1, 262, 24)
const grid = Array.from({ length: 126 }, (_, i) => -2 + i * 0.02)
const gdF = s => { const r = eta.value * s * s; return r >= 2 ? NaN : 1 - Math.abs(1 - r) ** t.value * (1 - r < 0 && t.value % 2 ? -1 : 1) }
const rdF = s => s * s / (s * s + lam.value)
const dG = computed(() => path(grid.map(l => [sx(l), sy(Math.max(0, Math.min(1.05, gdF(10 ** l))))])))
const dR = computed(() => path(grid.map(l => [sx(l), sy(rdF(10 ** l))])))
const gap = computed(() => Math.max(...grid.map(l => Math.abs(gdF(10 ** l) - rdF(10 ** l)))))
const half = computed(() => Math.sqrt(Math.log(2) / (eta.value * t.value)))   // 수축 인자가 1/2 인 특잇값 (작은 ηs² 근사)
const best = computed(() => { let b = 0, bv = 1e9; for (let m = -1; m <= 1; m += 0.02) { const L = 10 ** m / (eta.value * t.value); const g = Math.max(...grid.map(l => Math.abs(gdF(10 ** l) - (10 ** (2 * l)) / (10 ** (2 * l) + L)))); if (g < bv) { bv = g; b = m } } return { m: 10 ** b, g: bv } })
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 24 V262 H428" />
      <text class="pg-tick" x="40" y="28" text-anchor="end">1</text>
      <text class="pg-tick" x="40" y="266" text-anchor="end">0</text>
      <template v-for="(l, i) in ['0.01', '0.1', '1']" :key="l"><text class="pg-tick" :x="sx(-2 + i)" y="276" text-anchor="middle">{{ l }}</text></template>
      <text class="pg-tick" x="236" y="292" text-anchor="middle">특잇값 s (로그 눈금)</text>
      <path :d="`M${sx(Math.log10(half))} 24 V262`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; stroke-dasharray: 4 3" />
      <path :d="dR" style="fill: none; stroke: #c2410c; stroke-width: 2; stroke-dasharray: 6 3" />
      <path :d="dG" style="fill: none; stroke: #5c60a8; stroke-width: 2.2" />
      <text class="pg-tick" x="52" y="40" style="fill: #5c60a8">경사하강 t스텝</text>
      <text class="pg-tick" x="52" y="56" style="fill: #c2410c">능형 회귀 λ</text>
      <text class="pg-tick" x="52" y="20">수축 인자</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>스텝 수 t</span><b>{{ t }}</b></label>
        <input type="range" min="0" max="4" step="0.05" v-model.number="lt" />
      </div>
      <div class="pg-row">
        <label><span>학습률 η</span><b>{{ eta.toFixed(2) }}</b></label>
        <input type="range" min="0.02" max="0.2" step="0.01" v-model.number="eta" />
      </div>
      <div class="pg-row">
        <label><span>능형 계수 λ (공식 1/(ηt)의 배수)</span><b>× {{ (10 ** lmul).toFixed(2) }}</b></label>
        <input type="range" min="-1" max="1" step="0.02" v-model.number="lmul" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="lmul = 0">λ = 1/(ηt)</button>
        <button class="alt" @click="lmul = Math.log10(best.m)">가장 가까운 λ</button>
      </div>
      <div class="pg-out">
        <div><span>λ</span><b>{{ lam.toPrecision(3) }}</b></div>
        <div><span>두 곡선의 최대 차</span><b>{{ gap.toFixed(3) }}</b></div>
        <div><span>가장 가까운 λ는 공식의</span><b>{{ best.m.toFixed(2) }}배 (차 {{ best.g.toFixed(3) }})</b></div>
      </div>
      <div class="pg-note">스텝을 늘리면 문턱(회색 점선)이 작은 특잇값 쪽으로 옮겨 갑니다. 큰 방향부터 채워집니다. 두 곡선은 양 끝에서 붙고 가운데에서 모양이 다릅니다. 경사하강 쪽이 더 가파른 문턱입니다. 하나의 λ로 정확히 맞출 수 없습니다.</div>
    </div>
  </div>
</template>
