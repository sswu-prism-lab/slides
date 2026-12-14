<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// RoPE: q 를 ω t, k 를 ω s 만큼 돌리면 내적이 s - t 만의 함수 (책 정리 13.4.2). d = 8, 블록 넷.
const t = ref(3), delta = ref(4), base = ref(4)       // base = log10(기저)
const om = computed(() => [0, 1, 2, 3].map(l => 10 ** (-base.value * 2 * l / 8)))
const q0 = [[1, 0.2], [0.8, -0.5], [0.3, 0.9], [1, 0]], k0 = [[0.7, 0.6], [1, 0.1], [0.5, 0.5], [0.6, 0.8]]
const rot = (v, a) => [v[0] * Math.cos(a) - v[1] * Math.sin(a), v[0] * Math.sin(a) + v[1] * Math.cos(a)]
const blocks = computed(() => om.value.map((w, l) => { const q = rot(q0[l], w * t.value), k = rot(k0[l], w * (t.value + delta.value)); return { q, k, dot: q[0] * k[0] + q[1] * k[1], turn: w * delta.value / (2 * Math.PI) } }))
const logit = computed(() => blocks.value.reduce((a, b) => a + b.dot, 0))
const curve = computed(() => { const pts = []; for (let dl = -64; dl <= 64; dl++) { let s = 0; om.value.forEach((w, l) => { const k = rot(k0[l], w * dl); s += q0[l][0] * k[0] + q0[l][1] * k[1] }); pts.push([dl, s]) } return pts })
const cx = l => 60 + l * 106, cy = 78, R = 38
const lx = lin(-64, 64, 30, 430), ly = lin(-5, 5, 280, 170)
const dC = computed(() => curve.value.map((p, i) => (i ? 'L' : 'M') + lx(p[0]).toFixed(1) + ' ' + ly(p[1]).toFixed(1)).join(' '))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <g v-for="(b, l) in blocks" :key="l">
        <circle :cx="cx(l)" :cy="cy" :r="R * 1.25" style="fill: none; stroke: #9aa0a6; stroke-width: 0.8; opacity: 0.6" />
        <path :d="`M${cx(l)} ${cy} L${cx(l) + R * b.q[0]} ${cy - R * b.q[1]}`" style="stroke: #c2410c; stroke-width: 2.2; fill: none" />
        <path :d="`M${cx(l)} ${cy} L${cx(l) + R * b.k[0]} ${cy - R * b.k[1]}`" style="stroke: #5c60a8; stroke-width: 2.2; fill: none" />
        <text class="pg-tick" :x="cx(l)" y="14" text-anchor="middle">블록 {{ l }} · 파장 {{ (2 * Math.PI / om[l]).toPrecision(3) }}</text>
        <text class="pg-tick" :x="cx(l)" y="146" text-anchor="middle">q·k = {{ b.dot.toFixed(3) }}</text>
      </g>
      <path class="pg-axis" d="M30 170 V280 H430" />
      <path :d="`M30 ${ly(0)} H430`" style="fill: none; stroke: #9aa0a6; stroke-width: 0.8; stroke-dasharray: 4 3" />
      <path :d="dC" style="fill: none; stroke: #4ba08f; stroke-width: 1.8" />
      <circle :cx="lx(delta)" :cy="ly(logit)" r="5" style="fill: #c2410c" />
      <text class="pg-tick" x="36" y="166">로짓 (네 블록의 합) 대 상대 변위 s − t</text>
      <text class="pg-tick" x="30" y="294" text-anchor="middle">−64</text>
      <text class="pg-tick" :x="lx(0)" y="294" text-anchor="middle">0</text>
      <text class="pg-tick" x="430" y="294" text-anchor="middle">64</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>질의의 절대 위치 t</span><b>{{ t }}</b></label>
        <input type="range" min="0" max="2000" step="1" v-model.number="t" />
      </div>
      <div class="pg-row">
        <label><span>상대 변위 s − t</span><b>{{ delta }}</b></label>
        <input type="range" min="-64" max="64" step="1" v-model.number="delta" />
      </div>
      <div class="pg-row">
        <label><span>기저 (책은 10000)</span><b>10^{{ base.toFixed(1) }}</b></label>
        <input type="range" min="1" max="5" step="0.1" v-model.number="base" />
      </div>
      <div class="pg-out">
        <div><span>로짓 q̃ₜ · k̃ₛ</span><b>{{ logit.toFixed(4) }}</b></div>
        <div><span>블록 0이 돈 바퀴 수</span><b>{{ blocks[0].turn.toFixed(2) }}</b></div>
        <div><span>블록 3이 돈 바퀴 수</span><b>{{ blocks[3].turn.toFixed(4) }}</b></div>
      </div>
      <div class="pg-note">빨강이 돌린 질의, 보라가 돌린 키입니다. t를 움직이면 두 화살표가 함께 돌고 사잇각과 로짓은 그대로입니다. 변위를 움직이면 블록 0은 빠르게, 블록 3은 거의 돌지 않습니다. 파장이 짧은 블록은 이웃을 구별하고 긴 블록은 먼 거리를 구별합니다.</div>
    </div>
  </div>
</template>
