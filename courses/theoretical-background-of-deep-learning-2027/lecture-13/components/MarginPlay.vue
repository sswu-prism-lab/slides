<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 편향 없는 2차원 로지스틱 회귀의 경사하강 (책 정리 34.6.1). 방향은 최대 마진으로, 노름은 log t 로.
const lt = ref(2), mx = ref(-1.0)
const pts = computed(() => [[1, 2, 1], [2.5, 0.6, 1], [3, 3, 1], [mx.value, 0.4, -1], [-2, 1.5, -1], [-3, -1, -1]])
const Z = computed(() => pts.value.map(p => [p[0] * p[2], p[1] * p[2]]))
const best = computed(() => { let b = -9, th = 0; for (let i = 0; i < 7200; i++) { const t = i * Math.PI / 3600, c = Math.cos(t), s = Math.sin(t); let m = 9
  for (const z of Z.value) m = Math.min(m, z[0] * c + z[1] * s); if (m > b) { b = m; th = t } } return { m: b, th } })
const CK = Array.from({ length: 51 }, (_, i) => Math.round(10 ** (i * 0.1)))
const traj = computed(() => { let a = 0, b = 0, t = 0; const out = []
  for (const T of CK) { while (t < T) { let ga = 0, gb = 0; for (const z of Z.value) { const s = 1 / (1 + Math.exp(z[0] * a + z[1] * b)); ga += z[0] * s; gb += z[1] * s } a += 0.1 * ga / 6; b += 0.1 * gb / 6; t++ } out.push([a, b]) } return out })
const cur = computed(() => traj.value[Math.round(lt.value * 10)])
const info = computed(() => { const [a, b] = cur.value, nrm = Math.hypot(a, b); let m = 9; for (const z of Z.value) m = Math.min(m, (z[0] * a + z[1] * b) / nrm)
  return { nrm, th: Math.atan2(b, a), m } })
const sx = lin(-4, 4, 30, 290), sy = lin(-4, 4, 280, 20)
const line = th => `M${sx(4 * Math.sin(th))} ${sy(-4 * Math.cos(th))} L${sx(-4 * Math.sin(th))} ${sy(4 * Math.cos(th))}`
const nx = lin(0, 5, 316, 430), ny = lin(0, 14, 280, 170)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" :d="`M${sx(-4)} ${sy(0)} H${sx(4)} M${sx(0)} ${sy(-4)} V${sy(4)}`" style="opacity: 0.4" />
      <path v-if="best.m > 0" :d="line(best.th)" style="fill: none; stroke: #4ba08f; stroke-width: 1.6; stroke-dasharray: 5 3" />
      <path :d="line(info.th)" style="fill: none; stroke: #c2410c; stroke-width: 2.2" />
      <circle v-for="(p, i) in pts" :key="i" :cx="sx(p[0])" :cy="sy(p[1])" r="5" :style="{ fill: p[2] > 0 ? '#5c60a8' : '#ffffff', stroke: '#5c60a8', strokeWidth: 2 }" />
      <text class="pg-tick" x="34" y="16" style="fill: #c2410c">경사하강의 결정 경계</text>
      <text class="pg-tick" x="160" y="16" style="fill: #4ba08f">최대 마진 (점선)</text>
      <path class="pg-axis" d="M316 170 V280 H430" />
      <path :d="path(traj.map((w, i) => [nx(i * 0.1), ny(Math.min(14, Math.hypot(w[0], w[1])))]))" style="fill: none; stroke: #5c60a8; stroke-width: 1.8" />
      <circle :cx="nx(lt)" :cy="ny(Math.min(14, info.nrm))" r="4" style="fill: #c2410c" />
      <text class="pg-tick" x="320" y="164">노름 ‖w‖</text>
      <text class="pg-tick" x="373" y="294" text-anchor="middle">log₁₀ t (0 – 5)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>걸음 수 t</span><b>{{ CK[Math.round(lt * 10)].toLocaleString() }}</b></label>
        <input type="range" min="0" max="5" step="0.1" v-model.number="lt" />
      </div>
      <div class="pg-row">
        <label><span>음성 점 하나의 가로 위치</span><b>{{ mx.toFixed(2) }}</b></label>
        <input type="range" min="-3.5" max="-0.2" step="0.05" v-model.number="mx" />
      </div>
      <div class="pg-out">
        <div><span>경사하강의 방향</span><b>{{ (info.th * 180 / Math.PI).toFixed(2) }}°</b></div>
        <div><span>최대 마진의 방향</span><b>{{ (best.th * 180 / Math.PI).toFixed(2) }}°</b></div>
        <div><span>정규화 마진 / 최대 마진</span><b>{{ (info.m / best.m).toFixed(4) }}</b></div>
        <div><span>노름 ‖w‖</span><b>{{ info.nrm.toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">처음 수백 걸음에 방향이 거의 잡히고, 나머지 몇 도를 좁히는 데 걸음 수가 자릿수로 듭니다. 오른쪽 아래의 노름은 로그 축에서 직선으로 자랍니다. 멈추지 않습니다. 음성 점을 원점 쪽으로 당기면 그 점이 경계를 정하는 점이 되어 최대 마진의 방향이 바뀝니다.</div>
    </div>
  </div>
</template>
