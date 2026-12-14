<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 온도 소프트맥스 q = softmax(z/T) (책 2.4.2항). 확률의 모양은 바뀌고 순서는 바뀌지 않는다.
const z = [3.0, 2.0, 1.0, 0.0, -1.0]
const lt = ref(0)           // log10 T
const label = ref(1)        // 정답 클래스 (0부터)
const T = computed(() => 10 ** lt.value)
const soft = t => { const m = Math.max(...z); const e = z.map(v => Math.exp((v - m) / t)); const s = e.reduce((a, b) => a + b, 0); return e.map(v => v / s) }
const q = computed(() => soft(T.value))
const ent = computed(() => -q.value.reduce((a, v) => a + (v > 0 ? v * Math.log(v) : 0), 0))
const nll = t => -Math.log(Math.max(soft(t)[label.value], 1e-300))
const sy = lin(0, 1, 150, 22)
const bx = i => 50 + i * 76
// 아래 그림: 온도에 따른 NLL
const tx = lin(-1, 1, 44, 425)
const curve = computed(() => { const pts = []; for (let i = 0; i <= 80; i++) { const l = -1 + i / 40; pts.push([l, nll(10 ** l)]) } return pts })
const ymax = computed(() => Math.min(6, Math.max(...curve.value.map(p => p[1]))))
const ty = computed(() => lin(0, ymax.value, 272, 196))
const d = computed(() => curve.value.map((p, i) => (i ? 'L' : 'M') + tx(p[0]).toFixed(1) + ' ' + ty.value(Math.min(p[1], ymax.value)).toFixed(1)).join(' '))
const best = computed(() => curve.value.reduce((a, p) => (p[1] < a[1] ? p : a)))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 22 V150 H425" />
      <text class="pg-tick" x="40" y="26" text-anchor="end">1</text>
      <text class="pg-tick" x="40" y="154" text-anchor="end">0</text>
      <g v-for="(v, i) in q" :key="i">
        <rect :x="bx(i)" :y="sy(v)" width="52" :height="150 - sy(v)" :style="{ fill: i === label ? '#4ba08f' : '#5c60a8', opacity: i === 0 || i === label ? 1 : 0.55 }" />
        <text class="pg-tick" :x="bx(i) + 26" :y="sy(v) - 4" text-anchor="middle">{{ v.toFixed(3) }}</text>
        <text class="pg-tick" :x="bx(i) + 26" y="164" text-anchor="middle">z={{ z[i] }}</text>
      </g>
      <path class="pg-axis" d="M44 196 V272 H425" />
      <text class="pg-tick" x="48" y="192">정답 클래스의 NLL</text>
      <path :d="d" style="fill: none; stroke: #c2410c; stroke-width: 2" />
      <path :d="`M${tx(lt)} 196 V272`" style="stroke: #9aa0a6; stroke-width: 1.2; stroke-dasharray: 3 2; fill: none" />
      <circle :cx="tx(best[0])" :cy="ty(best[1])" r="4" style="fill: #c2410c" />
      <text class="pg-tick" x="44" y="286" text-anchor="middle">0.1</text>
      <text class="pg-tick" :x="tx(0)" y="286" text-anchor="middle">T = 1</text>
      <text class="pg-tick" x="425" y="286" text-anchor="middle">10</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>온도 T</span><b>{{ T.toFixed(2) }}</b></label>
        <input type="range" min="-1" max="1" step="0.02" v-model.number="lt" />
      </div>
      <div class="pg-row">
        <label><span>정답 클래스 (초록)</span><b>{{ label + 1 }}번째</b></label>
        <input type="range" min="0" max="2" step="1" v-model.number="label" />
      </div>
      <div class="pg-out">
        <div><span>argmax (T와 무관)</span><b>1번째</b></div>
        <div><span>최대 확률</span><b>{{ q[0].toFixed(3) }}</b></div>
        <div><span>엔트로피 (최대 {{ Math.log(5).toFixed(2) }})</span><b>{{ ent.toFixed(3) }}</b></div>
        <div><span>NLL / 최소가 되는 T</span><b>{{ nll(T).toFixed(3) }} / {{ (10 ** best[0]).toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">로짓은 고정이고 온도만 바꿉니다. 막대의 순서는 그대로이고 높이만 바뀝니다. 정답이 1번째이면 NLL은 T를 낮출수록 줄어들지만, 예측이 틀린 경우(정답이 2, 3번째)에는 T를 올려 확신을 낮추는 쪽이 NLL을 줄입니다.</div>
    </div>
  </div>
</template>
