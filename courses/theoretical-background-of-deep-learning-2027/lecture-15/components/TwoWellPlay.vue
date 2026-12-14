<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 깊고 좁은 왼쪽 우물과 얕고 넓은 오른쪽 우물. 볼츠만 분포의 점유 확률과 열용량 (책 식 (40.10), (40.12)).
const lT = ref(-0.7), gap = ref(0.3), wr = ref(3)
const sL = 0.2
const xs = Array.from({ length: 601 }, (_, i) => -3 + i * 0.01)
const E = computed(() => xs.map(x => -Math.exp(-((x + 1) ** 2) / (2 * sL * sL)) - (1 - gap.value) * Math.exp(-((x - 1) ** 2) / (2 * (sL * wr.value) ** 2))))
const stat = T => { let z = 0, zr = 0, m1 = 0, m2 = 0; const e = E.value, q = e.map(v => Math.exp(-(v + 1) / T))
  for (let i = 0; i < xs.length; i++) { z += q[i]; if (xs[i] > 0) zr += q[i]; m1 += q[i] * e[i]; m2 += q[i] * e[i] * e[i] }
  m1 /= z; return { pr: zr / z, c: (m2 / z - m1 * m1) / (T * T), q: q.map(v => v / z / 0.01) } }
const T = computed(() => 10 ** lT.value), cur = computed(() => stat(T.value))
const kL = 1 / (sL * sL), kR = computed(() => (1 - gap.value) / (sL * wr.value) ** 2)
const lap = computed(() => { const r = Math.exp(-gap.value / T.value) * Math.sqrt(kL / kR.value); return r / (1 + r) })
const tstar = computed(() => (kL > kR.value ? gap.value / (0.5 * Math.log(kL / kR.value)) : NaN))
const Ts = Array.from({ length: 61 }, (_, i) => -2 + i * 0.04), cv = computed(() => Ts.map(l => stat(10 ** l).c))
const sx = lin(-3, 3, 30, 430), ey = lin(-1.05, 0.1, 168, 40), dmax = computed(() => Math.max(...cur.value.q)), dy = computed(() => lin(0, dmax.value, 168, 40))
const tx = lin(-2, 0.4, 30, 430), cmax = computed(() => Math.max(...cv.value, 0.1)), cy = computed(() => lin(0, cmax.value, 280, 200))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path :d="path(xs.filter((_, i) => i % 3 === 0).map((x, i) => [sx(x), dy(cur.q[i * 3])])) + ' L430 168 L30 168 Z'" style="fill: #5c60a8; opacity: 0.25; stroke: none" />
      <path :d="path(xs.filter((_, i) => i % 3 === 0).map((x, i) => [sx(x), ey(E[i * 3])]))" style="fill: none; stroke: #c2410c; stroke-width: 2" />
      <path class="pg-axis" d="M30 168 H430" />
      <text class="pg-tick" x="34" y="18" style="fill: #c2410c">에너지 E(x)</text>
      <text class="pg-tick" x="120" y="18" style="fill: #5c60a8">볼츠만 분포 (온도 T)</text>
      <path class="pg-axis" d="M30 200 V280 H430" />
      <path :d="path(Ts.map((l, i) => [tx(l), cy(cv[i])]))" style="fill: none; stroke: #4ba08f; stroke-width: 2" />
      <path :d="`M${tx(lT)} 200 V280`" style="fill: none; stroke: #5c60a8; stroke-width: 1.2; stroke-dasharray: 3 2" />
      <text class="pg-tick" x="36" y="196" style="fill: #4ba08f">열용량 Var(E)/T²</text>
      <text v-for="e in [-2, -1, 0]" :key="e" class="pg-tick" :x="tx(e)" y="294" text-anchor="middle">T = {{ 10 ** e }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>온도 T</span><b>{{ T.toFixed(3) }}</b></label>
        <input type="range" min="-2" max="0.4" step="0.01" v-model.number="lT" />
      </div>
      <div class="pg-row">
        <label><span>깊이의 차 E_R − E_L</span><b>{{ gap.toFixed(2) }}</b></label>
        <input type="range" min="0.05" max="0.7" step="0.01" v-model.number="gap" />
      </div>
      <div class="pg-row">
        <label><span>오른쪽 우물의 폭 (왼쪽의 몇 배)</span><b>{{ wr.toFixed(1) }}</b></label>
        <input type="range" min="1" max="5" step="0.1" v-model.number="wr" />
      </div>
      <div class="pg-out">
        <div><span>넓은 우물의 확률 (수치 적분)</span><b>{{ cur.pr.toFixed(4) }}</b></div>
        <div><span>식 (40.12)의 라플라스 근사</span><b>{{ lap.toFixed(4) }}</b></div>
        <div><span>교차 온도 T*</span><b>{{ isFinite(tstar) ? tstar.toFixed(3) : '없음' }}</b></div>
        <div><span>열용량</span><b>{{ cur.c.toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">온도가 낮으면 깊은 쪽에, 높으면 넓은 쪽에 질량이 모입니다. 질량이 옮겨 가는 온도 근처에서 열용량이 봉우리를 만듭니다. 폭의 비를 1로 두면 넓이의 이득이 없어 교차가 사라집니다. 온도가 높아지면 라플라스 근사가 수치 적분에서 벗어납니다.</div>
    </div>
  </div>
</template>
