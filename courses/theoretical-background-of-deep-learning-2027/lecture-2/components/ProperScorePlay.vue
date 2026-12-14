<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 이진 예측의 기대 점수 (책 2.7절). 참 확률 p에서 q를 보고할 때의 기대 벌점을 세 규칙으로 그린다.
const p = ref(0.7), q = ref(0.7)
const logS = (q, p) => -(p * Math.log(q) + (1 - p) * Math.log(1 - q))
const brS = (q, p) => 2 * (p * (1 - q) ** 2 + (1 - p) * q ** 2)
const errS = (q, p) => (q > 0.5 ? 1 - p : q < 0.5 ? p : 0.5)
const sx = lin(0, 1, 40, 425), sy = lin(0, 2, 262, 22)
const grid = Array.from({ length: 197 }, (_, i) => 0.01 + i * 0.005)
const dLog = computed(() => path(grid.map(g => [sx(g), sy(Math.min(logS(g, p.value), 2))])))
const dBr = computed(() => path(grid.map(g => [sx(g), sy(brS(g, p.value))])))
const dErr = computed(() => { const a = p.value, b = 1 - p.value; return `M${sx(0.01)} ${sy(a)} H${sx(0.5)} M${sx(0.5)} ${sy(b)} H${sx(0.99)}` })
const exLog = computed(() => logS(q.value, p.value) - logS(p.value, p.value))
const exBr = computed(() => brS(q.value, p.value) - brS(p.value, p.value))
const exErr = computed(() => errS(q.value, p.value) - Math.min(p.value, 1 - p.value))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M40 22 V262 H425" />
      <text class="pg-tick" x="36" y="26" text-anchor="end">2</text>
      <text class="pg-tick" x="36" y="146" text-anchor="end">1</text>
      <text class="pg-tick" x="36" y="266" text-anchor="end">0</text>
      <text class="pg-tick" x="40" y="278" text-anchor="middle">0</text>
      <text class="pg-tick" x="425" y="278" text-anchor="middle">1</text>
      <text class="pg-tick" x="232" y="292" text-anchor="middle">보고한 확률 q</text>
      <path :d="`M${sx(p)} 22 V262`" style="stroke: #9aa0a6; stroke-width: 1.2; stroke-dasharray: 4 3; fill: none" />
      <text class="pg-tick" :x="sx(p)" y="16" text-anchor="middle">참 확률 p</text>
      <path :d="dLog" style="fill: none; stroke: #c2410c; stroke-width: 2" />
      <path :d="dBr" style="fill: none; stroke: #5c60a8; stroke-width: 2" />
      <path :d="dErr" style="fill: none; stroke: #4ba08f; stroke-width: 2.4" />
      <circle :cx="sx(q)" :cy="sy(Math.min(logS(q, p), 2))" r="4.5" style="fill: #c2410c" />
      <circle :cx="sx(q)" :cy="sy(brS(q, p))" r="4.5" style="fill: #5c60a8" />
      <circle :cx="sx(q)" :cy="sy(errS(q, p))" r="4.5" style="fill: #4ba08f" />
      <text class="pg-tick" x="170" y="40" style="fill: #c2410c">로그</text>
      <text class="pg-tick" x="205" y="40" style="fill: #5c60a8">브라이어</text>
      <text class="pg-tick" x="262" y="40" style="fill: #4ba08f">오분류율</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>참 확률 p</span><b>{{ p.toFixed(2) }}</b></label>
        <input type="range" min="0.05" max="0.95" step="0.01" v-model.number="p" />
      </div>
      <div class="pg-row">
        <label><span>보고한 확률 q</span><b>{{ q.toFixed(2) }}</b></label>
        <input type="range" min="0.01" max="0.99" step="0.01" v-model.number="q" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="q = p">정직하게 (q = p)</button>
        <button class="alt" @click="q = p > 0.5 ? 0.99 : 0.01">과신</button>
      </div>
      <div class="pg-out">
        <div><span>로그: 정직 대비 초과 = KL(p‖q)</span><b>{{ exLog.toFixed(3) }}</b></div>
        <div><span>브라이어: 초과 = 2(q − p)²</span><b>{{ exBr.toFixed(3) }}</b></div>
        <div><span>오분류율: 초과</span><b>{{ exErr.toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">로그와 브라이어의 곡선은 q = p에서만 최소입니다. 오분류율은 0.5를 넘는 쪽에만 서 있으면 어디서나 같은 값이라서, 과신해도 벌점이 없습니다. 로그 곡선은 q가 0이나 1로 가면 위로 한없이 올라갑니다.</div>
    </div>
  </div>
</template>
