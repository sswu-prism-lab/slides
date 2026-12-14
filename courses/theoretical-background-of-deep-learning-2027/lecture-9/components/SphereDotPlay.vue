<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal } from './pgutil.js'
// 구면 위 무작위 두 점의 내적 분포 (책 명제 20.2.1). Var = 1/d. 공통 성분 b 를 더하면 원뿔로 몰린다.
const ld = ref(3), bias = ref(0), seed = ref(1)       // d = 2^ld
const d = computed(() => 2 ** ld.value)
const sim = computed(() => {
  const r = rng(seed.value * 31 + ld.value * 7 + Math.round(bias.value * 100)), D = d.value, M = 1500, ips = []
  const mk = () => { const v = Float64Array.from({ length: D }, (_, i) => normal(r) + (i === 0 ? bias.value * Math.sqrt(D) : 0)); let s = 0; for (const x of v) s += x * x; s = Math.sqrt(s); return v.map(x => x / s) }
  for (let m = 0; m < M; m++) { const u = mk(), v = mk(); let s = 0; for (let i = 0; i < D; i++) s += u[i] * v[i]; ips.push(s) }
  const mean = ips.reduce((a, b) => a + b, 0) / M, sd = Math.sqrt(ips.reduce((a, b) => a + (b - mean) ** 2, 0) / M)
  const bins = new Array(40).fill(0); for (const s of ips) bins[Math.min(39, Math.max(0, Math.floor((s + 1) * 20)))]++
  return { mean, sd, bins: bins.map(b => b / M), big: ips.filter(s => Math.abs(s) > 0.3).length / M }
})
const sx = lin(-1, 1, 40, 430), top = computed(() => Math.max(...sim.value.bins) * 1.1)
const sy = computed(() => lin(0, top.value, 258, 30))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M40 258 H430" />
      <rect v-for="(b, i) in sim.bins" :key="i" :x="sx(-1 + i / 20) + 0.5" :y="sy(b)" :width="9" :height="Math.max(258 - sy(b), 0)" style="fill: #5c60a8" />
      <path :d="`M${sx(0)} 30 V258`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; stroke-dasharray: 4 3" />
      <path :d="`M${sx(sim.mean)} 30 V258`" style="fill: none; stroke: #c2410c; stroke-width: 1.6" />
      <text v-for="t in [-1, -0.5, 0, 0.5, 1]" :key="t" class="pg-tick" :x="sx(t)" y="274" text-anchor="middle">{{ t }}</text>
      <text class="pg-tick" x="236" y="292" text-anchor="middle">두 점의 내적 (코사인)</text>
      <text class="pg-tick" x="46" y="22">무작위 쌍 1500개의 분포 (빨간 선: 평균)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>차원 d</span><b>{{ d }}</b></label>
        <input type="range" min="1" max="10" step="1" v-model.number="ld" />
      </div>
      <div class="pg-row">
        <label><span>모든 점에 더한 공통 성분의 크기</span><b>{{ bias.toFixed(2) }}</b></label>
        <input type="range" min="0" max="2" step="0.05" v-model.number="bias" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="bias = 0">등방 (공통 성분 없음)</button>
        <button class="alt" @click="seed++">다시 뽑기</button>
      </div>
      <div class="pg-out">
        <div><span>평균 코사인 (이방성)</span><b>{{ sim.mean.toFixed(3) }}</b></div>
        <div><span>표준편차 / 이론 1/√d</span><b>{{ sim.sd.toFixed(3) }} / {{ (1 / Math.sqrt(d)).toFixed(3) }}</b></div>
        <div><span>|코사인| &gt; 0.3인 쌍의 비율</span><b>{{ (100 * sim.big).toFixed(1) }}%</b></div>
      </div>
      <div class="pg-note">공통 성분이 없으면 평균이 0이고 폭이 1/√d로 좁아집니다. 고차원에서 무작위 두 방향은 거의 직각입니다. 공통 성분을 더하면 분포 전체가 오른쪽으로 옮겨 갑니다. 평균 코사인이 큰 것은 대개 이 평균 하나 때문입니다. 이론값은 공통 성분이 0일 때의 것입니다.</div>
    </div>
  </div>
</template>
