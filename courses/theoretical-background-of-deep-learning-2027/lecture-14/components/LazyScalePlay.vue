<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal, path } from './pgutil.js'
// 중심화된 모델 f_α = α (f_θ − f_θ0) 를 학습률 1/α² 로 학습 (책 식 (35.10)). 폭 32, 입력은 (x, 1), 점 10개.
const la = ref(0), seed = ref(1)
const al = computed(() => 2 ** la.value)
const M = 32, n = 10, STEPS = 400
const xs = Array.from({ length: n }, (_, i) => -1 + 2 * i / (n - 1)), ys = xs.map(x => Math.sin(3 * x))
const grid = Array.from({ length: 81 }, (_, i) => -1.2 + i * 0.03)
const run = computed(() => {
  const r = rng(seed.value * 9973 + 5), W0 = [], A0 = []
  for (let j = 0; j < M; j++) { W0.push([normal(r), normal(r)]); A0.push(normal(r)) }
  const W = W0.map(w => w.slice()), A = A0.slice(), sm = Math.sqrt(M), a = al.value
  const raw = (WW, AA, x) => { let s = 0; for (let j = 0; j < M; j++) { const p = WW[j][0] * x + WW[j][1]; if (p > 0) s += AA[j] * p } return s / sm }
  const f0 = xs.map(x => raw(W0, A0, x)); let loss = 0
  for (let t = 0; t < STEPS; t++) { const gA = new Array(M).fill(0), gW = W.map(() => [0, 0]); loss = 0
    for (let i = 0; i < n; i++) { const rr = a * (raw(W, A, xs[i]) - f0[i]) - ys[i]; loss += rr * rr / (2 * n)
      for (let j = 0; j < M; j++) { const p = W[j][0] * xs[i] + W[j][1]; if (p > 0) { gA[j] += a * rr * p / sm; gW[j][0] += a * rr * A[j] * xs[i] / sm; gW[j][1] += a * rr * A[j] / sm } } }
    const lr = 0.25 / (a * a * n); for (let j = 0; j < M; j++) { A[j] -= lr * gA[j]; W[j][0] -= lr * gW[j][0]; W[j][1] -= lr * gW[j][1] } }
  const lin1 = x => { let s = 0; for (let j = 0; j < M; j++) { const p = W0[j][0] * x + W0[j][1]; if (p > 0) s += (A[j] - A0[j]) * p + A0[j] * ((W[j][0] - W0[j][0]) * x + (W[j][1] - W0[j][1])) } return a * s / sm }
  const kern = (WW, AA) => xs.map(x => xs.map(z => { let s = 0; for (let j = 0; j < M; j++) { const p = WW[j][0] * x + WW[j][1], q = WW[j][0] * z + WW[j][1]; if (p > 0 && q > 0) s += p * q + AA[j] * AA[j] * (x * z + 1) } return s / M }))
  const K0 = kern(W0, A0), K1 = kern(W, A); let dk = 0, nk = 0, dt = 0, nt = 0
  for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { dk += (K1[i][j] - K0[i][j]) ** 2; nk += K0[i][j] ** 2 }
  for (let j = 0; j < M; j++) { dt += (A[j] - A0[j]) ** 2 + (W[j][0] - W0[j][0]) ** 2 + (W[j][1] - W0[j][1]) ** 2; nt += A0[j] ** 2 + W0[j][0] ** 2 + W0[j][1] ** 2 }
  const f = grid.map(x => a * (raw(W, A, x) - raw(W0, A0, x))), fl = grid.map(lin1)
  return { f, fl, loss, dK: Math.sqrt(dk / nk), dT: Math.sqrt(dt / nt), gap: Math.max(...f.map((v, i) => Math.abs(v - fl[i]))) } })
const sx = lin(-1.2, 1.2, 30, 430), sy = v => lin(-2, 2, 262, 24)(Math.max(-2, Math.min(2, v)))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" :d="`M30 ${sy(0)} H430`" style="opacity: 0.5" />
      <path :d="path(grid.map((x, i) => [sx(x), sy(run.fl[i])]))" style="fill: none; stroke: #4ba08f; stroke-width: 2; stroke-dasharray: 5 3" />
      <path :d="path(grid.map((x, i) => [sx(x), sy(run.f[i])]))" style="fill: none; stroke: #c2410c; stroke-width: 2.2" />
      <circle v-for="(x, i) in xs" :key="i" :cx="sx(x)" :cy="sy(ys[i])" r="4" style="fill: #5c60a8" />
      <text class="pg-tick" x="34" y="18" style="fill: #c2410c">학습된 망</text>
      <text class="pg-tick" x="100" y="18" style="fill: #4ba08f">같은 파라미터에서의 선형화 모델 (점선)</text>
      <text class="pg-tick" x="320" y="18" style="fill: #5c60a8">● 학습점</text>
      <text v-for="v in [-1, 0, 1]" :key="v" class="pg-tick" :x="sx(v)" y="278" text-anchor="middle">{{ v }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>출력 스케일 α</span><b>{{ al.toFixed(al < 10 ? 2 : 0) }}</b></label>
        <input type="range" min="-1" max="6" step="0.25" v-model.number="la" />
      </div>
      <div class="pg-btns"><button class="ghost" @click="seed++">다시 뽑기</button></div>
      <div class="pg-out">
        <div><span>상대 이동량 δ_θ</span><b>{{ run.dT.toFixed(4) }}</b></div>
        <div><span>커널 변화량 δ_K</span><b>{{ run.dK.toFixed(4) }}</b></div>
        <div><span>학습된 망과 선형화 모델의 최대 차이</span><b>{{ run.gap.toFixed(4) }}</b></div>
        <div><span>학습 손실 ({{ STEPS }}걸음)</span><b>{{ run.loss.toFixed(4) }}</b></div>
      </div>
      <div class="pg-note">α를 키우면 두 곡선이 겹칩니다. 같은 손실을 내리는 데 파라미터가 덜 움직이고, 커널이 덜 변하고, 망이 선형화 모델처럼 행동합니다. α가 작으면 두 곡선이 벌어집니다. 그 벌어진 만큼이 특징 학습입니다. 폭은 32로 고정했고 바꾼 것은 스케일 하나입니다.</div>
    </div>
  </div>
</template>
