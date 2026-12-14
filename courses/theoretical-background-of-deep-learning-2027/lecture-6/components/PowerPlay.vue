<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 2×2 행렬의 거듭제곱 W^k 의 노름 (책 예제 12.3.1). 회전·대각·전단의 세 꼴.
const kind = ref('rot'), a = ref(1), b = ref(0.8), tanhOn = ref(false)
const K = 100
const W = computed(() => kind.value === 'rot' ? [[a.value * Math.cos(0.3), -a.value * Math.sin(0.3)], [a.value * Math.sin(0.3), a.value * Math.cos(0.3)]] : kind.value === 'diag' ? [[a.value, 0], [0, b.value]] : [[a.value, 1], [0, a.value]])
const mul = (A, B) => [[A[0][0] * B[0][0] + A[0][1] * B[1][0], A[0][0] * B[0][1] + A[0][1] * B[1][1]], [A[1][0] * B[0][0] + A[1][1] * B[1][0], A[1][0] * B[0][1] + A[1][1] * B[1][1]]]
const s2 = M => { const p = M[0][0] ** 2 + M[0][1] ** 2 + M[1][0] ** 2 + M[1][1] ** 2, q = M[0][0] * M[1][1] - M[0][1] * M[1][0]; const d = Math.sqrt(Math.max(p * p - 4 * q * q, 0)); return [Math.sqrt((p + d) / 2), Math.sqrt(Math.max((p - d) / 2, 0))] }
const run = computed(() => {
  const hi = [], lo = []; let J = [[1, 0], [0, 1]]; let h = [0.6, -0.4]
  for (let k = 1; k <= K; k++) {
    let D = [1, 1]
    if (tanhOn.value) { const z = [W.value[0][0] * h[0] + W.value[0][1] * h[1], W.value[1][0] * h[0] + W.value[1][1] * h[1]]; h = z.map(Math.tanh); D = h.map(v => 1 - v * v) }
    J = mul([[D[0] * W.value[0][0], D[0] * W.value[0][1]], [D[1] * W.value[1][0], D[1] * W.value[1][1]]], J)
    const s = s2(J); hi.push(Math.log10(Math.max(s[0], 1e-30))); lo.push(Math.log10(Math.max(s[1], 1e-30)))
  }
  return { hi, lo }
})
const sx = lin(1, K, 44, 428), sy = lin(-8, 8, 262, 24)
const c = v => sy(Math.max(-8.4, Math.min(8.4, v)))
const dHi = computed(() => run.value.hi.map((v, i) => (i ? 'L' : 'M') + sx(i + 1).toFixed(1) + ' ' + c(v).toFixed(1)).join(' '))
const dLo = computed(() => run.value.lo.map((v, i) => (i ? 'L' : 'M') + sx(i + 1).toFixed(1) + ' ' + c(v).toFixed(1)).join(' '))
const rho = computed(() => kind.value === 'diag' ? Math.max(Math.abs(a.value), Math.abs(b.value)) : Math.abs(a.value))
const smax = computed(() => s2(W.value)[0])
const fmt = l => (Math.abs(l) < 3 ? (10 ** l).toPrecision(3) : '10^' + l.toFixed(1))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 24 V262 H428" />
      <path :d="`M44 ${sy(0)} H428`" style="fill: none; stroke: #9aa0a6; stroke-width: 1; stroke-dasharray: 4 3" />
      <template v-for="t in [-8, -4, 0, 4, 8]" :key="t"><text class="pg-tick" x="40" :y="sy(t) + 4" text-anchor="end">{{ t === 0 ? '1' : '10^' + t }}</text></template>
      <template v-for="t in [1, 25, 50, 75, 100]" :key="t"><text class="pg-tick" :x="sx(t)" y="276" text-anchor="middle">{{ t }}</text></template>
      <text class="pg-tick" x="236" y="292" text-anchor="middle">거리 k (시간 스텝)</text>
      <path :d="dLo" style="fill: none; stroke: #4ba08f; stroke-width: 2" />
      <path :d="dHi" style="fill: none; stroke: #5c60a8; stroke-width: 2.2" />
      <text class="pg-tick" x="52" y="20" style="fill: #5c60a8">가장 잘 전달되는 방향 (최대 특잇값)</text>
      <text class="pg-tick" x="270" y="20" style="fill: #4ba08f">가장 못 전달되는 방향</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button :class="kind === 'rot' ? 'alt' : 'ghost'" @click="kind = 'rot'">회전 r·R</button>
        <button :class="kind === 'diag' ? 'alt' : 'ghost'" @click="kind = 'diag'">대각 (a, b)</button>
        <button :class="kind === 'shear' ? 'alt' : 'ghost'" @click="kind = 'shear'">전단 [[a,1],[0,a]]</button>
      </div>
      <div class="pg-row">
        <label><span>{{ kind === 'rot' ? '반지름 r' : 'a' }}</span><b>{{ a.toFixed(2) }}</b></label>
        <input type="range" min="0.7" max="1.3" step="0.01" v-model.number="a" />
      </div>
      <div class="pg-row">
        <label><span>b (대각일 때만)</span><b>{{ b.toFixed(2) }}</b></label>
        <input type="range" min="0.7" max="1.3" step="0.01" v-model.number="b" />
      </div>
      <div class="pg-btns">
        <button :class="tanhOn ? 'alt' : 'ghost'" @click="tanhOn = !tanhOn">tanh {{ tanhOn ? '켜짐' : '꺼짐' }}</button>
        <button class="ghost" @click="a = 1">a = 1</button>
      </div>
      <div class="pg-out">
        <div><span>스펙트럼 반경 ρ / 최대 특잇값</span><b>{{ rho.toFixed(2) }} / {{ smax.toFixed(2) }}</b></div>
        <div><span>거리 100에서 최대 / 최소</span><b>{{ fmt(run.hi[K - 1]) }} / {{ fmt(run.lo[K - 1]) }}</b></div>
      </div>
      <div class="pg-note">대각에서는 한 방향이 폭발하는 동안 다른 방향이 사라질 수 있습니다. 전단은 ρ = 1인데도 노름이 k에 비례해 자랍니다. tanh를 켜면 포화가 인자를 깎아 ρ가 1을 넘어도 폭발하지 않습니다. 초기 상태 (0.6, −0.4)의 궤적을 따라 계산합니다.</div>
    </div>
  </div>
</template>
