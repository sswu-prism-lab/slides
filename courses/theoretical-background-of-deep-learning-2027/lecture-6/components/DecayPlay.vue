<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 한 스텝에 제거되는 가중치의 양 (책 예제 10.3.1). Adam+L2 는 ηλ|w|/(|g|+ε), AdamW 는 ηλ|w|.
const llam = ref(-1), leps = ref(-8)
const gs = [1e-3, 1e-2, 1e-1, 1, 3, 10]
const eta = 1e-2, w = 1
const lam = computed(() => 10 ** llam.value), eps = computed(() => 10 ** leps.value)
const rows = computed(() => gs.map(g => ({ g, l2: eta * lam.value * w / (g + eps.value), aw: eta * lam.value * w })))
const sy = lin(-6, 2, 250, 30)
const cy = v => sy(Math.max(-6, Math.min(2.2, Math.log10(v))))
const fmt = v => v.toExponential(1)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M50 30 V250 H430" />
      <template v-for="t in [-6, -4, -2, 0, 2]" :key="t"><text class="pg-tick" x="46" :y="sy(t) + 4" text-anchor="end">{{ t === 0 ? '1' : '10^' + t }}</text></template>
      <path :d="`M50 ${cy(rows[0].aw)} H430`" style="fill: none; stroke: #4ba08f; stroke-width: 2" />
      <g v-for="(r, i) in rows" :key="i">
        <rect :x="72 + i * 60" :y="cy(r.l2)" width="30" :height="Math.max(250 - cy(r.l2), 1)" style="fill: #c2410c; opacity: 0.85" />
        <text class="pg-tick" :x="87 + i * 60" y="266" text-anchor="middle">{{ r.g }}</text>
        <text class="pg-tick" :x="87 + i * 60" :y="cy(r.l2) - 4" text-anchor="middle">×{{ (r.l2 / r.aw).toPrecision(2) }}</text>
      </g>
      <text class="pg-tick" x="240" y="284" text-anchor="middle">좌표의 기울기 크기 |g|</text>
      <text class="pg-tick" x="56" y="22" style="fill: #c2410c">Adam + L2가 제거하는 양</text>
      <text class="pg-tick" x="250" y="22" style="fill: #4ba08f">AdamW가 제거하는 양 (모든 좌표 동일)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>감쇠 계수 λ</span><b>{{ fmt(lam) }}</b></label>
        <input type="range" min="-4" max="0" step="0.1" v-model.number="llam" />
      </div>
      <div class="pg-row">
        <label><span>Adam의 ε</span><b>{{ fmt(eps) }}</b></label>
        <input type="range" min="-8" max="0" step="0.5" v-model.number="leps" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="leps = -8">ε = 1e-8</button>
        <button class="alt" @click="leps = 0">ε = 1 (SGD에 가까움)</button>
      </div>
      <div class="pg-out">
        <div><span>AdamW: ηλ|w|</span><b>{{ fmt(rows[0].aw) }}</b></div>
        <div><span>Adam + L2, |g| = 0.001</span><b>{{ fmt(rows[0].l2) }}</b></div>
        <div><span>Adam + L2, |g| = 10</span><b>{{ fmt(rows[5].l2) }}</b></div>
        <div><span>가장 큰 것 / 가장 작은 것</span><b>{{ (rows[0].l2 / rows[5].l2).toPrecision(3) }}</b></div>
      </div>
      <div class="pg-note">η = 0.01, |w| = 1이고 둘째 모멘트가 g²로 수렴했다고 둡니다. λ를 바꾸면 두 방식이 함께 움직이고 좌표 사이의 비는 그대로입니다. ε을 키우면 나눗셈이 무뎌져 비가 1로 모입니다. 기울기가 작은 좌표일수록 Adam + L2가 세게 끌어내립니다.</div>
    </div>
  </div>
</template>
