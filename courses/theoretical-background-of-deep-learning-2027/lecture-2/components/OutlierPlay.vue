<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 상수 하나를 적합할 때 손실마다 해가 다르다 (책 2.2.5항, 표 2.2). 데이터 (2,3,4,5,y5)의 마지막 값을 움직인다.
const y5 = ref(6)
const ys = computed(() => [2, 3, 4, 5, y5.value])
const mean = computed(() => ys.value.reduce((a, b) => a + b, 0) / 5)
const median = computed(() => [...ys.value].sort((a, b) => a - b)[2])
// 후버(δ=1) 위치 추정: ψ(r)=clip(r,-1,1)의 합이 0이 되는 점을 이분법으로 찾는다.
const huber = computed(() => { let lo = 0, hi = 32; for (let i = 0; i < 60; i++) { const m = (lo + hi) / 2; const s = ys.value.reduce((a, y) => a + Math.max(-1, Math.min(1, y - m)), 0); if (s > 0) lo = m; else hi = m } return (lo + hi) / 2 })
const sx = lin(0, 32, 30, 425)
const rows = computed(() => [
  { name: '제곱오차 → 평균', v: mean.value, c: '#c2410c', y: 150 },
  { name: '후버(δ=1)', v: huber.value, c: '#4ba08f', y: 195 },
  { name: '절대오차 → 중앙값', v: median.value, c: '#5c60a8', y: 240 },
])
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <text class="pg-tick" x="30" y="28">데이터 (2, 3, 4, 5, y₅)</text>
      <path class="pg-axis" :d="`M30 80 H425`" />
      <template v-for="t in [0, 8, 16, 24, 32]" :key="t"><path class="pg-axis" :d="`M${sx(t)} 80 v5`" /><text class="pg-tick" :x="sx(t)" y="98" text-anchor="middle">{{ t }}</text></template>
      <circle v-for="(y, i) in ys" :key="i" :cx="sx(y)" cy="80" r="5" :style="{ fill: i === 4 ? '#c2410c' : '#9aa0a6' }" />
      <g v-for="r in rows" :key="r.name">
        <path class="pg-axis" :d="`M30 ${r.y} H425`" style="opacity: 0.5" />
        <text class="pg-tick" x="30" :y="r.y - 12">{{ r.name }}</text>
        <path :d="`M${sx(r.v)} ${r.y - 9} V${r.y + 9}`" :style="{ stroke: r.c, strokeWidth: 3, fill: 'none' }" />
        <text class="pg-tick" x="425" :y="r.y - 12" text-anchor="end" :style="{ fill: r.c }">{{ r.v.toFixed(2) }}</text>
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>마지막 관측 y₅</span><b>{{ y5 }}</b></label>
        <input type="range" min="6" max="30" step="1" v-model.number="y5" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="y5 = 6">깨끗한 데이터 (6)</button>
        <button class="alt" @click="y5 = 26">책의 예 (26)</button>
      </div>
      <div class="pg-out">
        <div><span>평균 (제곱오차의 해)</span><b>{{ mean.toFixed(2) }}</b></div>
        <div><span>후버 추정치</span><b>{{ huber.toFixed(2) }}</b></div>
        <div><span>중앙값 (절대오차의 해)</span><b>{{ median.toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">제곱오차의 ψ(r)=r은 잔차에 비례해 한없이 커지므로 관측 하나가 해를 끝없이 끌고 갑니다. 절대오차와 후버는 ψ가 유계라서 관측 하나의 몫이 정해져 있습니다. y₅=26에서 평균은 8, 중앙값은 4입니다.</div>
    </div>
  </div>
</template>
