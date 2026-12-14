<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal, path } from './pgutil.js'
// 2층 ReLU 망 f = a·relu(Wx)/√m 의 경험적 접선 커널을 각도 θ 의 함수로 그리고 무한 폭의 식 (35.5) 와 견준다. 입력은 단위원 위.
const lm = ref(5), seed = ref(1)
const m = computed(() => 2 ** lm.value)
const ths = Array.from({ length: 91 }, (_, i) => i * Math.PI / 90)
const Kinf = th => { const u = Math.cos(th), ac = Math.PI - th; return 0.5 * ((u * ac + Math.sin(th)) / Math.PI + u * ac / Math.PI) }
function emp(sd, mm) { const r = rng(sd), W = [], A = []
  for (let j = 0; j < mm; j++) { W.push([normal(r), normal(r)]); A.push(normal(r)) }
  return ths.map(th => { const c = Math.cos(th), s = Math.sin(th); let k = 0
    for (let j = 0; j < mm; j++) { const p0 = W[j][0], p1 = W[j][0] * c + W[j][1] * s; if (p0 > 0 && p1 > 0) k += p0 * p1 + A[j] * A[j] * c } return k / mm }) }
const runs = computed(() => [0, 1, 2, 3, 4].map(i => emp(seed.value * 7717 + i * 97 + lm.value * 13, m.value)))
const dev = computed(() => runs.value.map(k => Math.max(...k.map((v, i) => Math.abs(v - Kinf(ths[i]))))))
const mean = a => a.reduce((x, y) => x + y, 0) / a.length
const sx = lin(0, Math.PI, 44, 430), sy = lin(-0.3, 1.8, 262, 24)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" :d="`M44 24 V262 M44 ${sy(0)} H430`" />
      <path v-for="(k, i) in runs" :key="i" :d="path(k.map((v, j) => [sx(ths[j]), sy(Math.max(-0.3, Math.min(1.8, v)))]))" style="fill: none; stroke: #5c60a8; stroke-width: 1.2; opacity: 0.55" />
      <path :d="path(ths.map(t => [sx(t), sy(Kinf(t))]))" style="fill: none; stroke: #c2410c; stroke-width: 2.4" />
      <text v-for="(t, i) in ['0', 'π/4', 'π/2', '3π/4', 'π']" :key="i" class="pg-tick" :x="sx(i * Math.PI / 4)" y="278" text-anchor="middle">{{ t }}</text>
      <text v-for="v in [0, 0.5, 1, 1.5]" :key="v" class="pg-tick" x="40" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="237" y="294" text-anchor="middle">두 입력 사이의 각도</text>
      <text class="pg-tick" x="200" y="20" style="fill: #c2410c">무한 폭의 식 K(u)</text>
      <text class="pg-tick" x="310" y="20" style="fill: #5c60a8">초기화 다섯 번의 커널</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>폭 m</span><b>{{ m }}</b></label>
        <input type="range" min="2" max="12" step="1" v-model.number="lm" />
      </div>
      <div class="pg-btns"><button class="ghost" @click="seed++">다시 뽑기</button></div>
      <div class="pg-out">
        <div><span>식과의 최대 차이 (다섯 번의 평균)</span><b>{{ mean(dev).toFixed(4) }}</b></div>
        <div><span>그 값 × √m</span><b>{{ (mean(dev) * Math.sqrt(m)).toFixed(2) }}</b></div>
        <div><span>같은 입력에서의 값 K̂(x, x): 최소 – 최대</span><b>{{ Math.min(...runs.map(k => k[0])).toFixed(3) }} – {{ Math.max(...runs.map(k => k[0])).toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">폭이 작으면 초기화마다 다른 커널이 나옵니다. 폭을 키우면 다섯 곡선이 주황 곡선으로 모입니다. 둘째 줄의 값이 폭에 거의 무관한 것이 m^(−1/2)의 수렴입니다. 폭을 네 배로 해야 차이가 절반입니다. 이 그림은 초기화에서의 수렴이고, 학습 중에 커널이 움직이지 않는다는 것은 별개의 진술입니다.</div>
    </div>
  </div>
</template>
