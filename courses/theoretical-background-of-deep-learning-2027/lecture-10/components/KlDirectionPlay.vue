<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// p = ½N(−a,1) + ½N(a,1) 을 q = N(m, s²) 로 근사할 때의 두 KL (책 정리 25.5.1, 25.5.4항).
const a = ref(3), m = ref(0), s = ref(3.16)
const N = (x, mu, sd) => Math.exp(-((x - mu) ** 2) / (2 * sd * sd)) / (sd * Math.sqrt(2 * Math.PI))
const xs = Array.from({ length: 561 }, (_, i) => -14 + i * 0.05)
const p = computed(() => xs.map(x => 0.5 * N(x, -a.value, 1) + 0.5 * N(x, a.value, 1)))
const q = computed(() => xs.map(x => N(x, m.value, s.value)))
const kl = computed(() => { let f = 0, r = 0; for (let i = 0; i < xs.length; i++) { const P = p.value[i], Q = q.value[i]; if (P > 1e-300) f += P * (Math.log(P) - Math.log(Math.max(Q, 1e-300))) * 0.05; if (Q > 1e-300) r += Q * (Math.log(Q) - Math.log(Math.max(P, 1e-300))) * 0.05 } return { f, r } })
const sx = lin(-10, 10, 30, 430), sy = lin(0, 0.45, 262, 30)
const dP = computed(() => path(xs.filter(x => Math.abs(x) <= 10).map(x => [sx(x), sy(0.5 * N(x, -a.value, 1) + 0.5 * N(x, a.value, 1))])))
const dQ = computed(() => path(xs.filter(x => Math.abs(x) <= 10).map(x => [sx(x), sy(Math.min(0.46, N(x, m.value, s.value)))])))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M30 262 H430" />
      <path :d="dP + ` L${sx(10)} 262 L${sx(-10)} 262 Z`" style="fill: #5c60a8; opacity: 0.18; stroke: none" />
      <path :d="dP" style="fill: none; stroke: #5c60a8; stroke-width: 2" />
      <path :d="dQ" style="fill: none; stroke: #c2410c; stroke-width: 2.2" />
      <text v-for="t in [-10, -5, 0, 5, 10]" :key="t" class="pg-tick" :x="sx(t)" y="278" text-anchor="middle">{{ t }}</text>
      <text class="pg-tick" x="36" y="24" style="fill: #5c60a8">목표 p (두 봉우리)</text>
      <text class="pg-tick" x="170" y="24" style="fill: #c2410c">근사 q = N(m, s²)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>봉우리의 위치 ±a</span><b>{{ a.toFixed(1) }}</b></label>
        <input type="range" min="0.5" max="5" step="0.1" v-model.number="a" />
      </div>
      <div class="pg-row">
        <label><span>q의 평균 m</span><b>{{ m.toFixed(2) }}</b></label>
        <input type="range" min="-6" max="6" step="0.05" v-model.number="m" />
      </div>
      <div class="pg-row">
        <label><span>q의 표준편차 s</span><b>{{ s.toFixed(2) }}</b></label>
        <input type="range" min="0.3" max="6" step="0.01" v-model.number="s" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="m = 0; s = +Math.sqrt(1 + a * a).toFixed(2)">순방향의 최적해</button>
        <button class="alt" @click="m = a; s = 1">한 봉우리에 앉기</button>
      </div>
      <div class="pg-out">
        <div><span>순방향 KL(p‖q)</span><b>{{ kl.f.toFixed(3) }}</b></div>
        <div><span>역방향 KL(q‖p)</span><b>{{ kl.r.toFixed(3) }}</b></div>
        <div><span>p의 평균 / 표준편차</span><b>0 / {{ Math.sqrt(1 + a * a).toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">순방향은 적률을 맞춘 넓은 가우시안에서 가장 작고, 한 봉우리에 앉으면 커집니다. 역방향은 반대입니다. 봉우리를 가까이 붙이면(a를 줄이면) 두 방향의 최적해가 같아집니다. 책의 예는 a = 3이고, 한 봉우리에 앉았을 때의 역방향 값이 0.689입니다.</div>
    </div>
  </div>
</template>
