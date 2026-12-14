<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 스텝당 기대 진전 E[Δf]* = Δf_max / (1 + B_noise/B) (책 식 3.20)과 스텝–표본 교환 (식 3.21).
const lbn = ref(2)         // log10 B_noise
const lb = ref(1.5)        // log10 B
const Bn = computed(() => 10 ** lbn.value), B = computed(() => 10 ** lb.value)
const frac = b => 1 / (1 + Bn.value / b)
const sx = lin(0, 4, 44, 430), sy = lin(0, 1, 140, 16)
const dF = computed(() => { let s = ''; for (let i = 0; i <= 80; i++) { const l = i / 20; s += (i ? 'L' : 'M') + sx(l).toFixed(1) + ' ' + sy(frac(10 ** l)).toFixed(1) + ' ' } return s })
const dLin = computed(() => { let s = ''; for (let i = 0; i <= 80; i++) { const l = i / 20; const v = 10 ** l / Bn.value; if (v > 1.05) break; s += (s ? 'L' : 'M') + sx(l).toFixed(1) + ' ' + sy(v).toFixed(1) + ' ' } return s })
// 아래: S/S_min = 1 + B_noise/B, E/E_min = 1 + B/B_noise (둘 다 로그 눈금)
const ty = lin(0, 2.2, 272, 176)
const dS = computed(() => { let s = ''; for (let i = 0; i <= 80; i++) { const l = i / 20; s += (i ? 'L' : 'M') + sx(l).toFixed(1) + ' ' + ty(Math.min(2.3, Math.log10(1 + Bn.value / 10 ** l))).toFixed(1) + ' ' } return s })
const dE = computed(() => { let s = ''; for (let i = 0; i <= 80; i++) { const l = i / 20; s += (i ? 'L' : 'M') + sx(l).toFixed(1) + ' ' + ty(Math.min(2.3, Math.log10(1 + 10 ** l / Bn.value))).toFixed(1) + ' ' } return s })
const S = computed(() => 1 + Bn.value / B.value), E = computed(() => 1 + B.value / Bn.value)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 16 V140 H430" />
      <text class="pg-tick" x="50" y="22">스텝당 진전 / 최대 진전</text>
      <text class="pg-tick" x="40" y="20" text-anchor="end">1</text>
      <text class="pg-tick" x="40" y="144" text-anchor="end">0</text>
      <path :d="dLin" style="fill: none; stroke: #9aa0a6; stroke-width: 1.2; stroke-dasharray: 4 3" />
      <path :d="dF" style="fill: none; stroke: #5c60a8; stroke-width: 2.2" />
      <path :d="`M${sx(lbn)} 16 V140 M${sx(lbn)} 176 V272`" style="fill: none; stroke: #4ba08f; stroke-width: 1.2; stroke-dasharray: 4 3" />
      <circle :cx="sx(lb)" :cy="sy(frac(B))" r="5" style="fill: #c2410c" />
      <path class="pg-axis" d="M44 176 V272 H430" />
      <text class="pg-tick" x="50" y="172" style="fill: #5c60a8">스텝 수 / 최소</text>
      <text class="pg-tick" x="140" y="172" style="fill: #c2410c">표본 수 / 최소</text>
      <text class="pg-tick" x="40" y="276" text-anchor="end">1</text>
      <text class="pg-tick" x="40" y="189" text-anchor="end">100</text>
      <path :d="dS" style="fill: none; stroke: #5c60a8; stroke-width: 2" />
      <path :d="dE" style="fill: none; stroke: #c2410c; stroke-width: 2" />
      <path :d="`M${sx(lb)} 176 V272`" style="fill: none; stroke: #c2410c; stroke-width: 1; opacity: 0.6" />
      <text v-for="(l, i) in ['1', '10', '100', '10³', '10⁴']" :key="l" class="pg-tick" :x="sx(i)" y="286" text-anchor="middle">{{ l }}</text>
      <text class="pg-tick" x="237" y="297" text-anchor="middle">배치 크기 B</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>임계 배치 B_noise ≈ trΣ/‖g‖²</span><b>{{ Bn.toFixed(0) }}</b></label>
        <input type="range" min="0.5" max="3.5" step="0.05" v-model.number="lbn" />
      </div>
      <div class="pg-row">
        <label><span>배치 크기 B</span><b>{{ B.toFixed(0) }}</b></label>
        <input type="range" min="0" max="4" step="0.05" v-model.number="lb" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="lb = lbn">B = B_noise</button>
        <button class="alt" @click="lbn = Math.min(3.5, lbn + 0.5)">학습 후반 (B_noise ↑)</button>
      </div>
      <div class="pg-out">
        <div><span>스텝당 진전 (최대 대비)</span><b>{{ (100 * frac(B)).toFixed(0) }}%</b></div>
        <div><span>스텝 수 S/S_min</span><b>{{ S.toFixed(2) }}</b></div>
        <div><span>표본 수 E/E_min</span><b>{{ E.toFixed(2) }}</b></div>
        <div><span>(S/S_min − 1)(E/E_min − 1)</span><b>{{ ((S - 1) * (E - 1)).toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">B가 임계 배치보다 작으면 진전이 B에 비례합니다(회색 점선). 넘어서면 포화합니다. 스텝 수와 표본 수는 서로 반대로 움직이고 B = B_noise에서 둘 다 최소의 2배입니다. 학습이 진행되어 기울기가 작아지면 임계 배치가 커집니다.</div>
    </div>
  </div>
</template>
