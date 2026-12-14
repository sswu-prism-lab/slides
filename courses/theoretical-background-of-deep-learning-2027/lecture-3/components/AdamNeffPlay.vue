<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal } from './pgutil.js'
// 편향 보정된 둘째 모멘트 v̂_t 의 유효 표본 수 (책 명제 3.6.1)와 1/√v̂ 의 산포. 기울기는 표준정규 잡음.
const lb = ref(3)          // β2 = 1 - 10^(-lb)
const seed = ref(1)
const b2 = computed(() => 1 - 10 ** -lb.value)
const neff = (t, b) => (1 + b) / (1 - b) * (1 - b ** t) / (1 + b ** t)
const TT = 1000
const tx = lin(0, 3, 44, 430)                      // log10 t
const ny = lin(0, 3.4, 140, 14)                    // log10 N_eff
const dN = computed(() => { let s = ''; for (let i = 0; i <= 90; i++) { const l = i / 30, t = 10 ** l; s += (i ? 'L' : 'M') + tx(l).toFixed(1) + ' ' + ny(Math.log10(neff(t, b2.value))).toFixed(1) + ' ' } return s })
const ninf = computed(() => (1 + b2.value) / (1 - b2.value))
// 독립 실행 12개의 1/√v̂_t 경로
const runs = computed(() => { const out = []; for (let k = 0; k < 12; k++) { const r = rng(seed.value * 131 + k * 17 + 3); let v = 0; const p = []; for (let t = 1; t <= TT; t++) { const g = normal(r); v = b2.value * v + (1 - b2.value) * g * g; const vh = v / (1 - b2.value ** t); p.push(1 / Math.sqrt(Math.max(vh, 1e-6))) } out.push(p) } return out })
const sy = lin(0, 4, 272, 172)
const idx = Array.from({ length: 91 }, (_, i) => Math.min(TT, Math.max(1, Math.round(10 ** (i / 30)))))
const dRuns = computed(() => runs.value.map(p => idx.map((t, i) => (i ? 'L' : 'M') + tx(Math.log10(t)).toFixed(1) + ' ' + sy(Math.min(p[t - 1], 4.3)).toFixed(1)).join(' ')))
const spread = t => { const v = runs.value.map(p => p[t - 1]); return [Math.min(...v), Math.max(...v)] }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 14 V140 H430" />
      <text class="pg-tick" x="424" y="132" text-anchor="end">유효 표본 수 N_eff(t) (로그 눈금)</text>
      <text class="pg-tick" x="40" y="144" text-anchor="end">1</text>
      <text class="pg-tick" x="40" y="70" text-anchor="end">100</text>
      <path :d="`M44 ${ny(Math.log10(ninf))} H430`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; stroke-dasharray: 4 3" />
      <path :d="`M44 140 L${tx(3)} ${ny(3)}`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; opacity: 0.6" />
      <path :d="dN" style="fill: none; stroke: #5c60a8; stroke-width: 2.2" />
      <path class="pg-axis" d="M44 172 V272 H430" />
      <text class="pg-tick" x="50" y="168">스텝 배율 1/√v̂ (독립 실행 12개, 이상적인 값 1)</text>
      <path :d="`M44 ${sy(1)} H430`" style="fill: none; stroke: #4ba08f; stroke-width: 1.2; stroke-dasharray: 4 3" />
      <path v-for="(d, i) in dRuns" :key="i" :d="d" style="fill: none; stroke: #c2410c; stroke-width: 1; opacity: 0.55" />
      <text class="pg-tick" x="40" y="276" text-anchor="end">0</text>
      <text class="pg-tick" x="40" y="176" text-anchor="end">4</text>
      <text v-for="(l, i) in ['1', '10', '100', '1000']" :key="l" class="pg-tick" :x="tx(i)" y="286" text-anchor="middle">{{ l }}</text>
      <text class="pg-tick" x="237" y="297" text-anchor="middle">스텝 t</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>β₂</span><b>{{ b2.toFixed(lb >= 3 ? 4 : 3) }}</b></label>
        <input type="range" min="1" max="3.5" step="0.1" v-model.number="lb" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="seed++">다시 뽑기</button>
        <button class="alt" @click="lb = 3">β₂ = 0.999</button>
      </div>
      <div class="pg-out">
        <div><span>N_eff(∞) = (1+β₂)/(1−β₂)</span><b>{{ ninf.toFixed(0) }}</b></div>
        <div><span>N_eff(10) / N_eff(100)</span><b>{{ neff(10, b2).toFixed(1) }} / {{ neff(100, b2).toFixed(1) }}</b></div>
        <div><span>t = 3에서 배율의 범위</span><b>{{ spread(3)[0].toFixed(2) }} – {{ spread(3)[1].toFixed(2) }}</b></div>
        <div><span>t = 300에서 배율의 범위</span><b>{{ spread(300)[0].toFixed(2) }} – {{ spread(300)[1].toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">초반에는 N_eff(t) ≈ t입니다(회색 직선). 편향 보정 덕분에 평균은 맞지만 표본이 몇 개뿐이라 스텝 배율이 실행마다 몇 배씩 다릅니다. β₂를 낮추면 빨리 안정되지만 도달하는 N_eff가 작아 끝까지 흔들립니다.</div>
    </div>
  </div>
</template>
