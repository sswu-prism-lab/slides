<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal, path } from './pgutil.js'
// 이중 우물 E = h (x² − 1)² 에서의 랑주뱅 표본화 (책 식 29.39, 명제 29.6.3). 왼쪽 우물에서 출발.
const h = ref(3), leta = ref(-2), anneal = ref(false), seed = ref(1)
const eta = computed(() => 10 ** leta.value)
const steps = 1500, n = 600
const sim = computed(() => {
  const r = rng(seed.value * 811 + Math.round(h.value * 10) + Math.round(leta.value * 100) * 7 + (anneal.value ? 5 : 0)); const x = new Float64Array(n).fill(-1); let bad = false
  for (let k = 0; k < steps; k++) {
    const hk = anneal.value ? h.value * Math.min(1, (k + 1) / (steps * 0.8)) ** 2 : h.value     // 담금질: 장벽을 0에서 서서히 올린다
    for (let i = 0; i < n; i++) { const g = -4 * hk * x[i] * (x[i] * x[i] - 1); x[i] = x[i] + eta.value / 2 * g + Math.sqrt(eta.value) * normal(r); if (!isFinite(x[i]) || Math.abs(x[i]) > 50) { x[i] = Math.sign(x[i] || 1) * 50; bad = true } }
  }
  const bins = new Array(48).fill(0); let right = 0
  for (const v of x) { const b = Math.floor((v + 2.4) / 0.1); if (b >= 0 && b < 48) bins[b]++; if (v > 0) right++ }
  return { bins: bins.map(b => b / n / 0.1), right: right / n, bad }
})
const xs = Array.from({ length: 193 }, (_, i) => -2.4 + i * 0.025)
const target = computed(() => { const u = xs.map(x => Math.exp(-h.value * (x * x - 1) ** 2)); const z = u.reduce((a, b) => a + b, 0) * 0.025; return u.map(v => v / z) })
const sx = lin(-2.4, 2.4, 30, 430), top = computed(() => Math.max(...target.value, ...sim.value.bins) * 1.08)
const sy = computed(() => lin(0, top.value, 262, 30))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M30 262 H430" />
      <rect v-for="(b, i) in sim.bins" :key="i" :x="sx(-2.4 + i * 0.1) + 0.5" :y="sy(b)" width="7.4" :height="Math.max(262 - sy(b), 0)" style="fill: #5c60a8; opacity: 0.8" />
      <path :d="path(xs.map((x, i) => [sx(x), sy(target[i])]))" style="fill: none; stroke: #c2410c; stroke-width: 2" />
      <text v-for="v in [-2, -1, 0, 1, 2]" :key="v" class="pg-tick" :x="sx(v)" y="278" text-anchor="middle">{{ v }}</text>
      <text class="pg-tick" x="36" y="22" style="fill: #c2410c">목표 밀도 ∝ exp(−E)</text>
      <text class="pg-tick" x="170" y="22" style="fill: #5c60a8">표본 600개 (모두 x = −1에서 출발, {{ steps }}스텝)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>장벽의 높이 h</span><b>{{ h.toFixed(1) }}</b></label>
        <input type="range" min="0.5" max="10" step="0.1" v-model.number="h" />
      </div>
      <div class="pg-row">
        <label><span>스텝 크기 η</span><b>{{ eta.toFixed(4) }}</b></label>
        <input type="range" min="-3" max="-0.6" step="0.05" v-model.number="leta" />
      </div>
      <div class="pg-btns">
        <button :class="anneal ? 'alt' : 'ghost'" @click="anneal = !anneal">담금질 {{ anneal ? '켜짐' : '꺼짐' }}</button>
        <button class="ghost" @click="seed++">다시 뽑기</button>
      </div>
      <div class="pg-out">
        <div><span>오른쪽 우물의 비율 (평형이면 0.5)</span><b>{{ sim.right.toFixed(3) }}</b></div>
        <div><span>넘어가는 시간의 규모 exp(h)</span><b>{{ Math.exp(h).toFixed(0) }}</b></div>
        <div><span>상태</span><b>{{ sim.bad ? '발산 (스텝이 너무 큼)' : '안정' }}</b></div>
      </div>
      <div class="pg-note">장벽을 올리면 표본이 출발한 우물에 갇힙니다. 스텝을 키우면 넘어가기는 하지만 히스토그램이 목표보다 퍼지고, 더 키우면 발산합니다. 담금질을 켜면 장벽이 낮은 지형에서 먼저 섞인 뒤 장벽이 올라가므로 양쪽에 반씩 남습니다. 여기서의 담금질은 장벽을 서서히 올리는 것이고, 확산 모델에서는 잡음 수준을 서서히 내리는 것입니다.</div>
    </div>
  </div>
</template>
