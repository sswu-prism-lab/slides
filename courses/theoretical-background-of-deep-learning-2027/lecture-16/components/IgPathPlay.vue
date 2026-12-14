<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// f(x) = 1 − ReLU(1 − x1 − x2/2): x1 + x2/2 >= 1 에서 포화한다. 입력 x = (1.6, 1.2) 는 포화 영역 안 (책 46.2절).
const b1 = ref(0), b2 = ref(0), lm = ref(3), mid = ref(true)
const X = [1.6, 1.2]
const f = (a, b) => 1 - Math.max(0, 1 - a - b / 2)
const g = (a, b) => (a + b / 2 < 1 ? [1, 0.5] : [0, 0])
const m = computed(() => 2 ** lm.value)
const ig = computed(() => { let s1 = 0, s2 = 0; for (let k = 0; k < m.value; k++) { const al = (k + (mid.value ? 0.5 : 0)) / m.value, gr = g(b1.value + al * (X[0] - b1.value), b2.value + al * (X[1] - b2.value)); s1 += gr[0]; s2 += gr[1] }
  return [(X[0] - b1.value) * s1 / m.value, (X[1] - b2.value) * s2 / m.value] })
const diff = computed(() => f(X[0], X[1]) - f(b1.value, b2.value))
const sx = lin(-0.6, 2.2, 36, 290), sy = lin(-0.6, 2.2, 280, 26)
const bar = v => 60 * v
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path :d="`M${sx(-0.6)} ${sy(2.2)} L${sx(2.2)} ${sy(2.2)} L${sx(2.2)} ${sy(-0.6)} L${sx(1.3)} ${sy(-0.6)} L${sx(-0.1)} ${sy(2.2)} Z`" style="fill: #4ba08f; opacity: 0.14" />
      <path v-for="c in [0, 0.5, 1]" :key="c" :d="`M${sx(c + 0.3)} ${sy(-0.6)} L${sx(c - 1.1)} ${sy(2.2)}`" :style="{ fill: 'none', stroke: c === 1 ? '#4ba08f' : '#9aa0a6', strokeWidth: c === 1 ? 2 : 0.9 }" />
      <path class="pg-axis" :d="`M${sx(-0.6)} ${sy(0)} H${sx(2.2)} M${sx(0)} ${sy(-0.6)} V${sy(2.2)}`" style="opacity: 0.4" />
      <path :d="`M${sx(b1)} ${sy(b2)} L${sx(X[0])} ${sy(X[1])}`" style="fill: none; stroke: #c2410c; stroke-width: 2" />
      <circle v-for="k in Math.min(m, 32)" :key="k" :cx="sx(b1 + (k - (mid ? 0.5 : 1)) / Math.min(m, 32) * (X[0] - b1))" :cy="sy(b2 + (k - (mid ? 0.5 : 1)) / Math.min(m, 32) * (X[1] - b2))" r="2" style="fill: #c2410c" />
      <circle :cx="sx(X[0])" :cy="sy(X[1])" r="5" style="fill: #5c60a8" />
      <circle :cx="sx(b1)" :cy="sy(b2)" r="5" style="fill: #ffffff; stroke: #c2410c; stroke-width: 2" />
      <text class="pg-tick" :x="sx(X[0]) + 8" :y="sy(X[1]) - 6" style="fill: #5c60a8">입력 x</text>
      <text class="pg-tick" :x="sx(b1) + 8" :y="sy(b2) + 14" style="fill: #c2410c">기준점 b</text>
      <text class="pg-tick" :x="sx(1.25)" :y="sy(1.9)" style="fill: #4ba08f">포화 영역 (기울기 0)</text>
      <text class="pg-tick" x="304" y="40">귀속 (좌표 1, 좌표 2)</text>
      <rect x="330" :y="150 - Math.max(bar(ig[0]), 0)" width="30" :height="Math.abs(bar(ig[0]))" style="fill: #5c60a8" />
      <rect x="380" :y="150 - Math.max(bar(ig[1]), 0)" width="30" :height="Math.abs(bar(ig[1]))" style="fill: #5c60a8; opacity: 0.6" />
      <path class="pg-axis" d="M316 150 H424" />
      <text class="pg-tick" x="345" y="230" text-anchor="middle">{{ ig[0].toFixed(3) }}</text>
      <text class="pg-tick" x="395" y="230" text-anchor="middle">{{ ig[1].toFixed(3) }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>기준점의 첫 좌표</span><b>{{ b1.toFixed(2) }}</b></label>
        <input type="range" min="-0.5" max="2" step="0.05" v-model.number="b1" />
      </div>
      <div class="pg-row">
        <label><span>기준점의 둘째 좌표</span><b>{{ b2.toFixed(2) }}</b></label>
        <input type="range" min="-0.5" max="2" step="0.05" v-model.number="b2" />
      </div>
      <div class="pg-row">
        <label><span>적분 스텝 수 m</span><b>{{ m }}</b></label>
        <input type="range" min="0" max="8" step="1" v-model.number="lm" />
      </div>
      <div class="pg-btns"><button :class="mid ? 'alt' : 'ghost'" @click="mid = !mid">{{ mid ? '중점 규칙' : '왼끝 규칙' }}</button></div>
      <div class="pg-out">
        <div><span>입력에서의 기울기 × 입력</span><b>0, 0</b></div>
        <div><span>통합 기울기의 합</span><b>{{ (ig[0] + ig[1]).toFixed(4) }}</b></div>
        <div><span>f(x) − f(b)</span><b>{{ diff.toFixed(4) }}</b></div>
        <div><span>완전성 오차</span><b>{{ Math.abs(ig[0] + ig[1] - diff).toFixed(4) }}</b></div>
      </div>
      <div class="pg-note">입력이 포화 영역 안이라 그 자리의 기울기는 0입니다. 경로가 포화 영역 밖을 지나는 동안의 기울기가 귀속을 만듭니다. 기준점을 포화 영역 안으로 옮기면 귀속이 전부 0이 됩니다. 설명할 증분이 없기 때문입니다. 기준점을 옆으로 옮기면 두 좌표의 몫이 바뀝니다. 스텝이 적으면 꺾이는 자리를 놓쳐 완전성이 어긋납니다.</div>
    </div>
  </div>
</template>
