<script setup>
import { ref, computed } from 'vue'
import './pg.css'
// SO(2)의 기약 표현 (책 식 18.2): 입력을 theta 돌리면 주파수 k 특징은 k theta 돈다. 특징의 처음 값은 고정된 장난감이다.
const deg = ref(40), V = [[0.9, 0.3], [0.5, 0.75], [0.8, -0.35]], CX = [80, 220, 360], CY = 120, R = 62
const rot = (v, t) => [v[0] * Math.cos(t) - v[1] * Math.sin(t), v[0] * Math.sin(t) + v[1] * Math.cos(t)]
const cur = computed(() => V.map((v, i) => rot(v, (i + 1) * deg.value * Math.PI / 180)))
const sq = v => [v[0] * v[0] - v[1] * v[1], 2 * v[0] * v[1]], dot = (a, b) => a[0] * b[0] + a[1] * b[1]
const COL = ['#5c60a8', '#4ba08f', '#c2410c']
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <g v-for="i in 3" :key="i">
        <circle :cx="CX[i - 1]" :cy="CY" :r="R" fill="none" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="3 4" />
        <line :x1="CX[i - 1]" :y1="CY" :x2="CX[i - 1] + R * V[i - 1][0]" :y2="CY - R * V[i - 1][1]" stroke="#9aa0a6" stroke-width="1.5" />
        <line :x1="CX[i - 1]" :y1="CY" :x2="CX[i - 1] + R * cur[i - 1][0]" :y2="CY - R * cur[i - 1][1]" :stroke="COL[i - 1]" stroke-width="3" />
        <circle :cx="CX[i - 1] + R * cur[i - 1][0]" :cy="CY - R * cur[i - 1][1]" r="5" :fill="COL[i - 1]" />
        <text class="pg-tick" :x="CX[i - 1]" y="212" text-anchor="middle">주파수 k = {{ i }}</text>
        <text class="pg-tick" :x="CX[i - 1]" y="228" text-anchor="middle" :fill="COL[i - 1]">{{ ((i * deg) % 360) }}° 돌았습니다</text>
      </g>
      <text class="pg-tick" x="220" y="24" text-anchor="middle">회색: 돌리기 전의 특징, 색: 입력을 돌린 뒤의 특징</text>
      <text class="pg-tick" x="220" y="262" text-anchor="middle">v₁ · v₂ = {{ dot(cur[0], cur[1]).toFixed(3) }}    (처음 값 {{ dot(V[0], V[1]).toFixed(3) }})</text>
      <text class="pg-tick" x="220" y="280" text-anchor="middle">sq(v₁) · v₂ = {{ dot(sq(cur[0]), cur[1]).toFixed(3) }}    (처음 값 {{ dot(sq(V[0]), V[1]).toFixed(3) }})</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>입력의 회전각 θ</span><b>{{ deg }}°</b></label><input type="range" min="0" max="360" step="5" v-model.number="deg" /></div>
      <div class="pg-btns"><button class="ghost" @click="deg = 90">90°</button><button class="ghost" @click="deg = 120">120°</button><button class="ghost" @click="deg = 180">180°</button></div>
      <div class="pg-out">
        <div><span>노름 |v₁|, |v₂|, |v₃|</span><b>{{ cur.map(v => Math.hypot(v[0], v[1]).toFixed(2)).join(', ') }}</b></div>
        <div><span>주파수가 다른 내적 v₁ · v₂</span><b>{{ dot(cur[0], cur[1]).toFixed(3) }}</b></div>
        <div><span>sq(v₁) · v₂</span><b>{{ dot(sq(cur[0]), cur[1]).toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">입력이 한 바퀴 돌 때 주파수 k 특징은 k바퀴 돕니다. 노름은 변하지 않습니다. 주파수가 다른 두 특징의 내적은 각도에 따라 변합니다. 주파수 1 특징의 제곱 sq(v) = (v₁² − v₂², 2v₁v₂)는 주파수 2로 돌기 때문에 v₂와 짝지으면 불변량입니다. 120°에서는 k = 3만 제자리로 옵니다.</div>
    </div>
  </div>
</template>
