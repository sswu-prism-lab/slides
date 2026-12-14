<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 원 위 N = 64 점에서 2층 ReLU 접선 커널의 고윳값(이산 푸리에)을 구하고, 성분별 잔차 (1 − ηλ_k)^t 를 그린다 (책 명제 35.3.1).
const lt = ref(1.5), odd = ref(false)
const N = 64, th = Array.from({ length: N }, (_, i) => 2 * Math.PI * i / N)
const Kc = t => { const u = Math.cos(t), a = Math.acos(Math.max(-1, Math.min(1, u))), ac = Math.PI - a; return 0.5 * ((u * ac + Math.sqrt(Math.max(1 - u * u, 0))) / Math.PI + u * ac / Math.PI) }
const lamOf = k => th.reduce((s, t) => s + Kc(t) * Math.cos(k * t), 0) / N
const ks = computed(() => (odd.value ? [1, 2, 3, 4, 8] : [1, 2, 4, 6, 8])), amp = [1, 0.8, 0.6, 0.5, 0.4]
const eta = 0.5 / lamOf(1)
const t = computed(() => Math.round(10 ** lt.value))
const res = computed(() => ks.value.map(k => Math.abs(1 - eta * Math.max(lamOf(k), 0)) ** t.value))
const grid = Array.from({ length: 241 }, (_, i) => 2 * Math.PI * i / 240)
const target = computed(() => grid.map(x => ks.value.reduce((s, k, i) => s + amp[i] * Math.sin(k * x), 0)))
const fit = computed(() => grid.map(x => ks.value.reduce((s, k, i) => s + amp[i] * (1 - res.value[i]) * Math.sin(k * x), 0)))
const sx = lin(0, 2 * Math.PI, 30, 430), sy = lin(-3, 3, 168, 24)
const half = k => { const l = eta * lamOf(k); return l > 1e-9 ? Math.log(2) / -Math.log(1 - l) : Infinity }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path :d="path(grid.map((x, i) => [sx(x), sy(target[i])]))" style="fill: none; stroke: #9aa0a6; stroke-width: 1.4" />
      <path :d="path(grid.map((x, i) => [sx(x), sy(fit[i])]))" style="fill: none; stroke: #c2410c; stroke-width: 2.2" />
      <text class="pg-tick" x="34" y="18" style="fill: #9aa0a6">목표 함수</text>
      <text class="pg-tick" x="100" y="18" style="fill: #c2410c">t걸음 뒤에 배운 함수</text>
      <path class="pg-axis" d="M30 278 H430" />
      <g v-for="(k, i) in ks" :key="k">
        <rect :x="50 + i * 76" :y="278 - 84" width="44" height="84" style="fill: #5c60a8; opacity: 0.12" />
        <rect :x="50 + i * 76" :y="278 - 84 * res[i]" width="44" :height="84 * res[i]" style="fill: #5c60a8" />
        <text class="pg-tick" :x="72 + i * 76" y="292" text-anchor="middle">k = {{ k }}</text>
        <text class="pg-tick" :x="72 + i * 76" y="188" text-anchor="middle">{{ res[i].toFixed(2) }}</text>
      </g>
      <text class="pg-tick" x="34" y="176">성분별로 남은 잔차의 비율</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>걸음 수 t</span><b>{{ t.toLocaleString() }}</b></label>
        <input type="range" min="0" max="4.5" step="0.05" v-model.number="lt" />
      </div>
      <div class="pg-btns"><button :class="odd ? 'alt' : 'ghost'" @click="odd = !odd">목표에 k = 3 넣기: {{ odd ? '켜짐' : '꺼짐' }}</button></div>
      <div class="pg-out">
        <div v-for="k in ks" :key="k"><span>k = {{ k }}: 고윳값 / 반감 걸음 수</span><b>{{ lamOf(k).toFixed(5) }} / {{ isFinite(half(k)) ? Math.round(half(k)).toLocaleString() : '∞' }}</b></div>
      </div>
      <div class="pg-note">낮은 주파수부터 채워집니다. 걸음 수를 열 배씩 늘려야 다음 성분이 들어옵니다. k = 3을 넣으면 그 성분은 끝까지 남습니다. 이 커널의 그 고윳값이 0이기 때문입니다. 커널이 고정된 경우의 닫힌 식이고, 학습률은 k = 1의 감쇠율이 0.5가 되도록 잡았습니다.</div>
    </div>
  </div>
</template>
