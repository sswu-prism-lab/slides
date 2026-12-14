<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 안내가 겨냥하는 분포 p(x|y)^(1+w) p(x)^(-w) (책 식 30.15). p(x|y) = N(mu, s^2), p(x) = N(0, tau^2)인 1차원 예.
const mu = 1.5, s = 0.6, w = ref(2), tau = ref(2.5)
const prec = computed(() => (1 + w.value) / (s * s) - w.value / (tau.value ** 2))
const ok = computed(() => prec.value > 1e-6)
const m = computed(() => (1 + w.value) * mu / (s * s) / prec.value), sd = computed(() => 1 / Math.sqrt(prec.value))
const g = (x, a, b) => Math.exp(-((x - a) ** 2) / (2 * b * b)) / (b * Math.sqrt(2 * Math.PI))
const sx = lin(-4, 6, 34, 430), top = computed(() => Math.max(g(0, 0, s), ok.value ? g(0, 0, sd.value) : 0) * 1.08), sy = computed(() => lin(0, top.value, 276, 14))
const curve = f => { let o = ''; for (let i = 0; i <= 240; i++) { const x = -4 + 10 * i / 240; o += (i ? 'L' : 'M') + sx(x).toFixed(1) + ' ' + sy.value(f(x)).toFixed(1) + ' ' } return o }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 276 H430" />
      <path :d="curve(x => g(x, 0, tau))" fill="none" stroke="#9aa0a6" stroke-width="2" stroke-dasharray="6 4" />
      <path :d="curve(x => g(x, mu, s))" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <path v-if="ok" :d="curve(x => g(x, m, sd))" fill="none" stroke="#c2410c" stroke-width="2.2" />
      <text class="pg-tick" x="40" y="24" fill="#9aa0a6">점선: 무조건부 p(x)</text>
      <text class="pg-tick" x="40" y="40" fill="#5c60a8">파랑: 조건부 p(x | y)</text>
      <text class="pg-tick" x="40" y="56" fill="#c2410c">주황: 안내가 겨냥하는 분포</text>
      <text v-for="v in [-4, -2, 0, 2, 4, 6]" :key="v" class="pg-tick" :x="sx(v)" y="290" text-anchor="middle">{{ v }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>안내 강도 w</span><b>{{ w.toFixed(1) }}</b></label><input type="range" min="0" max="12" step="0.1" v-model.number="w" /></div>
      <div class="pg-row"><label><span>무조건부 분포의 폭 τ</span><b>{{ tau.toFixed(2) }}</b></label><input type="range" min="0.5" max="5" step="0.05" v-model.number="tau" /></div>
      <div class="pg-out">
        <div><span>겨냥하는 분포의 표준편차</span><b>{{ ok ? sd.toFixed(4) : '정규화 불가' }}</b></div>
        <div><span>근사 s / √(1 + w)</span><b>{{ (s / Math.sqrt(1 + w)).toFixed(4) }}</b></div>
        <div><span>겨냥하는 분포의 평균 (조건부는 1.5)</span><b>{{ ok ? m.toFixed(4) : '—' }}</b></div>
        <div><span>정규화가 되는 조건 τ² &gt; w s² / (1 + w)</span><b>{{ ok ? '성립' : '깨짐' }}</b></div>
      </div>
      <div class="pg-note">w = 0이면 주황이 파랑과 같습니다. w를 키우면 폭이 s / √(1 + w)에 가깝게 줄고, 평균이 무조건부 분포의 중심에서 멀어집니다. τ가 작으면 근사가 어긋나고 끝내 정규화할 수 없게 됩니다.</div>
    </div>
  </div>
</template>
