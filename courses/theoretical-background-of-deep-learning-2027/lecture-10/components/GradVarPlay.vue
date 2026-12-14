<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal } from './pgutil.js'
// ∇_μ E_{z~N(μ,σ²)}[(z−c)²] 의 두 추정량 (책 26.3절). 재매개변수화 2(z−c), 점수 함수 f(z)(z−μ)/σ².
const sig = ref(0.8), c = ref(2), ln = ref(0), seed = ref(1)     // n = 2^ln 개 표본의 평균
const mu = 1
const n = computed(() => 2 ** ln.value)
const sim = computed(() => {
  const r = rng(seed.value * 53 + ln.value * 7 + Math.round(sig.value * 100) + Math.round(c.value * 10) * 1000), R = 1500, out = { rep: [], sf: [], bl: [] }
  for (let t = 0; t < R; t++) { let a = 0, b = 0, fb = 0; const zs = []
    for (let i = 0; i < n.value; i++) { const e = normal(r), z = mu + sig.value * e, f = (z - c.value) ** 2; zs.push([z, f, e]); a += 2 * (z - c.value); b += f * e / sig.value; fb += f }
    fb /= n.value; let bl = 0; for (const [z, f, e] of zs) bl += (f - (n.value > 1 ? fb : (mu - c.value) ** 2 + sig.value ** 2)) * e / sig.value
    out.rep.push(a / n.value); out.sf.push(b / n.value); out.bl.push(bl / n.value) }
  const st = v => { const m = v.reduce((x, y) => x + y, 0) / R; return { m, v: v.reduce((x, y) => x + (y - m) ** 2, 0) / R } }
  return { rep: st(out.rep), sf: st(out.sf), bl: st(out.bl), raw: out }
})
const truth = computed(() => 2 * (mu - c.value))
const sx = computed(() => lin(truth.value - 12, truth.value + 12, 30, 430))
const hist = v => { const b = new Array(48).fill(0); for (const x of v) { const i = Math.floor((x - truth.value + 12) / 0.5); if (i >= 0 && i < 48) b[i]++ } const mx = Math.max(...b, 1); return b.map(k => k / mx) }
const hRep = computed(() => hist(sim.value.raw.rep)), hSf = computed(() => hist(sim.value.raw.sf))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <text class="pg-tick" x="34" y="18" style="fill: #5c60a8">재매개변수화 추정량의 분포</text>
      <path class="pg-axis" d="M30 130 H430" />
      <rect v-for="(h, i) in hRep" :key="'a' + i" :x="30 + i * 8.33" :y="130 - h * 100" width="7.3" :height="h * 100" style="fill: #5c60a8" />
      <text class="pg-tick" x="34" y="158" style="fill: #c2410c">점수 함수 추정량의 분포</text>
      <path class="pg-axis" d="M30 268 H430" />
      <rect v-for="(h, i) in hSf" :key="'b' + i" :x="30 + i * 8.33" :y="268 - h * 100" width="7.3" :height="h * 100" style="fill: #c2410c" />
      <path :d="`M${sx(truth)} 24 V268`" style="fill: none; stroke: #4ba08f; stroke-width: 1.4; stroke-dasharray: 4 3" />
      <text class="pg-tick" :x="sx(truth)" y="284" text-anchor="middle" style="fill: #4ba08f">참 기울기 {{ truth.toFixed(1) }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>q의 표준편차 σ</span><b>{{ sig.toFixed(2) }}</b></label>
        <input type="range" min="0.2" max="2" step="0.05" v-model.number="sig" />
      </div>
      <div class="pg-row">
        <label><span>f(z) = (z − c)²의 c</span><b>{{ c.toFixed(1) }}</b></label>
        <input type="range" min="-2" max="6" step="0.1" v-model.number="c" />
      </div>
      <div class="pg-row">
        <label><span>표본 수 n</span><b>{{ n }}</b></label>
        <input type="range" min="0" max="6" step="1" v-model.number="ln" />
      </div>
      <div class="pg-btns"><button class="ghost" @click="seed++">다시 뽑기</button></div>
      <div class="pg-out">
        <div><span>분산: 재매개변수화</span><b>{{ sim.rep.v.toFixed(2) }}</b></div>
        <div><span>분산: 점수 함수</span><b>{{ sim.sf.v.toFixed(2) }}</b></div>
        <div><span>분산: 점수 함수 + 기저선</span><b>{{ sim.bl.v.toFixed(2) }}</b></div>
        <div><span>분산 비 (점수 / 재매개)</span><b>{{ (sim.sf.v / sim.rep.v).toFixed(1) }}배</b></div>
      </div>
      <div class="pg-note">두 분포의 중심은 같은 자리(초록 점선)입니다. 둘 다 불편입니다. 폭이 다릅니다. 아래 그림의 뾰족한 막대는 f = 0이 되는 z = c 근처가 0으로 몰린 것입니다. c를 μ = 1에서 멀리 두면 f의 값이 커져 점수 함수 쪽이 더 퍼집니다. 표본을 늘리면 둘 다 1/n으로 좁아지고 비는 그대로입니다. 1500회 반복의 실측입니다.</div>
    </div>
  </div>
</template>
