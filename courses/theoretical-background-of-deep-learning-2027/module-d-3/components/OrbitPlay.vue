<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 정사각형의 대칭군 D4 (원소 8개)가 정사각형 위의 점에 작용할 때의 궤도와 안정자 (책 예제 18.1.1, 정리 18.1.1).
const x = ref(0.6), y = ref(0.25)
const OPS = [(a, b) => [a, b], (a, b) => [-b, a], (a, b) => [-a, -b], (a, b) => [b, -a], (a, b) => [-a, b], (a, b) => [b, a], (a, b) => [a, -b], (a, b) => [-b, -a]]
const img = computed(() => OPS.map(f => f(x.value, y.value)))
const orbit = computed(() => { const o = []; for (const p of img.value) if (!o.some(q => Math.abs(q[0] - p[0]) + Math.abs(q[1] - p[1]) < 1e-9)) o.push(p); return o })
const stab = computed(() => img.value.filter(p => Math.abs(p[0] - x.value) + Math.abs(p[1] - y.value) < 1e-9).length)
const sx = lin(-1.25, 1.25, 85, 355), sy = lin(-1.25, 1.25, 285, 15)
const set = (a, b) => { x.value = a; y.value = b }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <rect :x="sx(-1)" :y="sy(1)" :width="sx(1) - sx(-1)" :height="sy(-1) - sy(1)" fill="#5c60a8" fill-opacity="0.06" stroke="#5c60a8" stroke-width="1.5" />
      <path :d="`M${sx(-1.2)} ${sy(0)} H${sx(1.2)} M${sx(0)} ${sy(-1.2)} V${sy(1.2)} M${sx(-1.15)} ${sy(-1.15)} L${sx(1.15)} ${sy(1.15)} M${sx(-1.15)} ${sy(1.15)} L${sx(1.15)} ${sy(-1.15)}`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <circle v-for="(p, i) in orbit" :key="i" :cx="sx(p[0])" :cy="sy(p[1])" r="6" fill="#4ba08f" />
      <circle :cx="sx(x)" :cy="sy(y)" r="7" fill="#c2410c" />
      <text class="pg-tick" x="430" y="20" text-anchor="end">점선: 네 대칭축</text>
      <text class="pg-tick" x="430" y="36" text-anchor="end" fill="#c2410c">주황: 고른 점</text>
      <text class="pg-tick" x="430" y="52" text-anchor="end" fill="#4ba08f">초록: 궤도</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>점의 가로 좌표</span><b>{{ x.toFixed(2) }}</b></label><input type="range" min="-1" max="1" step="0.05" v-model.number="x" /></div>
      <div class="pg-row"><label><span>점의 세로 좌표</span><b>{{ y.toFixed(2) }}</b></label><input type="range" min="-1" max="1" step="0.05" v-model.number="y" /></div>
      <div class="pg-btns"><button class="ghost" @click="set(1, 1)">꼭짓점</button><button class="ghost" @click="set(1, 0)">모서리 중점</button><button class="ghost" @click="set(0.5, 0.5)">대각선 위</button><button class="ghost" @click="set(0, 0)">중심</button></div>
      <div class="pg-out">
        <div><span>궤도의 크기</span><b>{{ orbit.length }}</b></div>
        <div><span>안정자의 크기</span><b>{{ stab }}</b></div>
        <div><span>곱 (군의 크기)</span><b>{{ orbit.length * stab }}</b></div>
      </div>
      <div class="pg-note">점을 움직이면 여덟 대칭이 만든 상이 함께 움직입니다. 대칭축 위에 놓이면 상들이 겹쳐 궤도가 줄고, 그만큼 점을 고정하는 대칭이 늘어납니다. 곱은 언제나 8입니다. 대칭적인 입력일수록 증강이 만드는 서로 다른 표본이 적습니다.</div>
    </div>
  </div>
</template>
