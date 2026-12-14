<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 스케일 내적 어텐션 (책 식 13.1, 예제 13.1.1). 2차원의 키 다섯 개와 질의 하나. 값 = 키.
const ang = ref(45), norm = ref(1.41), temp = ref(Math.SQRT2)
const keys = [[1, 0], [0, 1], [1, 1], [-1, 0.5], [0.3, -1]]
const q = computed(() => [norm.value * Math.cos(ang.value * Math.PI / 180), norm.value * Math.sin(ang.value * Math.PI / 180)])
const score = computed(() => keys.map(k => (q.value[0] * k[0] + q.value[1] * k[1]) / temp.value))
const alpha = computed(() => { const m = Math.max(...score.value), e = score.value.map(s => Math.exp(s - m)), z = e.reduce((a, b) => a + b, 0); return e.map(v => v / z) })
const out = computed(() => [0, 1].map(c => alpha.value.reduce((a, w, j) => a + w * keys[j][c], 0)))
const ent = computed(() => -alpha.value.reduce((a, v) => a + (v > 0 ? v * Math.log(v) : 0), 0))
const top = computed(() => alpha.value.indexOf(Math.max(...alpha.value)))
const sx = lin(-1.8, 1.8, 20, 240), sy = lin(-1.8, 1.8, 240, 20)
const by = lin(0, 1, 262, 60)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" :d="`M20 ${sy(0)} H240 M${sx(0)} 20 V240`" style="opacity: 0.5" />
      <g v-for="(k, j) in keys" :key="j">
        <path :d="`M${sx(0)} ${sy(0)} L${sx(k[0])} ${sy(k[1])}`" :style="{ stroke: '#5c60a8', strokeWidth: 1 + 5 * alpha[j], fill: 'none', opacity: 0.35 + 0.65 * alpha[j] }" />
        <circle :cx="sx(k[0])" :cy="sy(k[1])" :r="3 + 7 * alpha[j]" style="fill: #5c60a8" />
        <text class="pg-tick" :x="sx(k[0]) + 9" :y="sy(k[1]) - 6">k{{ j + 1 }}</text>
      </g>
      <path :d="`M${sx(0)} ${sy(0)} L${sx(q[0])} ${sy(q[1])}`" style="stroke: #c2410c; stroke-width: 2.4; fill: none" />
      <circle :cx="sx(q[0])" :cy="sy(q[1])" r="4" style="fill: #c2410c" />
      <text class="pg-tick" :x="sx(q[0]) + 7" :y="sy(q[1]) + 12" style="fill: #c2410c">q</text>
      <circle :cx="sx(out[0])" :cy="sy(out[1])" r="5" style="fill: #4ba08f" />
      <text class="pg-tick" :x="sx(out[0]) - 8" :y="sy(out[1]) + 14" style="fill: #4ba08f" text-anchor="end">출력</text>
      <path class="pg-axis" d="M270 60 V262 H430" />
      <g v-for="(a, j) in alpha" :key="'b' + j">
        <rect :x="278 + j * 30" :y="by(a)" width="20" :height="262 - by(a)" :style="{ fill: j === top ? '#c2410c' : '#5c60a8' }" />
        <text class="pg-tick" :x="288 + j * 30" y="276" text-anchor="middle">k{{ j + 1 }}</text>
        <text class="pg-tick" :x="288 + j * 30" :y="by(a) - 4" text-anchor="middle">{{ a.toFixed(2) }}</text>
      </g>
      <text class="pg-tick" x="350" y="44" text-anchor="middle">가중치 α</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>질의의 방향</span><b>{{ ang }}°</b></label>
        <input type="range" min="-180" max="180" step="1" v-model.number="ang" />
      </div>
      <div class="pg-row">
        <label><span>질의의 크기 ‖q‖</span><b>{{ norm.toFixed(2) }}</b></label>
        <input type="range" min="0.1" max="6" step="0.01" v-model.number="norm" />
      </div>
      <div class="pg-row">
        <label><span>점수를 나누는 수 (√d 자리)</span><b>{{ temp.toFixed(2) }}</b></label>
        <input type="range" min="0.1" max="4" step="0.01" v-model.number="temp" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="ang = 45; norm = 1.41; temp = Math.SQRT2">예제 13.1.1의 q₃</button>
        <button class="alt" @click="temp = 0.1">argmax에 가깝게</button>
      </div>
      <div class="pg-out">
        <div><span>가장 큰 가중치</span><b>k{{ top + 1 }} ({{ alpha[top].toFixed(3) }})</b></div>
        <div><span>가중치의 엔트로피 (최대 {{ Math.log(5).toFixed(2) }})</span><b>{{ ent.toFixed(3) }}</b></div>
        <div><span>출력 Σ α v</span><b>({{ out[0].toFixed(2) }}, {{ out[1].toFixed(2) }})</b></div>
      </div>
      <div class="pg-note">값은 키와 같게 두었습니다. 출력(초록)은 키들의 가중 평균이라 키들의 볼록 껍질 안에 있습니다. 나누는 수를 줄이거나 질의를 키우면 가장 가까운 키 하나로 붙습니다. 예제의 세 키만 보면 k₁, k₂, k₃의 가중치 비가 0.248 : 0.248 : 0.503입니다.</div>
    </div>
  </div>
</template>
