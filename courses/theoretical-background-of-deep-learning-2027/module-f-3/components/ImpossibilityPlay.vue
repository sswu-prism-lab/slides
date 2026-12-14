<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 승산 균등(TPR, FPR 이 두 집단에서 같음)을 놓고 기저율을 바꾼다. PPV 는 숄데초바 항등식 (책 식 51.6), 선발률은 식 (51.7).
const p0 = ref(0.3), p1 = ref(0.7), tpr = ref(0.9), fpr = ref(0.05)
const ppv = p => 1 / (1 + (1 - p) / p * fpr.value / tpr.value), sel = p => fpr.value + p * (tpr.value - fpr.value)
const rows = computed(() => [['선발률 (독립)', sel(p0.value), sel(p1.value)], ['TPR (분리)', tpr.value, tpr.value], ['FPR (분리)', fpr.value, fpr.value], ['PPV (충분)', ppv(p0.value), ppv(p1.value)]])
const sx = lin(0, 1, 150, 420)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M150 30 V262 H420" />
      <text v-for="v in [0, 0.25, 0.5, 0.75, 1]" :key="v" class="pg-tick" :x="sx(v)" y="278" text-anchor="middle">{{ v }}</text>
      <g v-for="(r, i) in rows" :key="i">
        <text class="pg-tick" x="144" :y="62 + 56 * i" text-anchor="end">{{ r[0] }}</text>
        <rect x="150" :y="42 + 56 * i" :width="sx(r[1]) - 150" height="14" fill="#5c60a8" />
        <rect x="150" :y="58 + 56 * i" :width="sx(r[2]) - 150" height="14" style="fill: #c2410c; opacity: 0.85" />
        <text class="pg-tick" :x="Math.max(sx(r[1]), sx(r[2])) + 6" :y="62 + 56 * i" :fill="Math.abs(r[1] - r[2]) > 0.02 ? '#c2410c' : '#4ba08f'">차 {{ Math.abs(r[1] - r[2]).toFixed(3) }}</text>
      </g>
      <text class="pg-tick" x="420" y="22" text-anchor="end"><tspan fill="#5c60a8">파랑: 집단 0</tspan>  <tspan fill="#c2410c">주황: 집단 1</tspan></text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>집단 0의 기저율 p₀</span><b>{{ p0.toFixed(2) }}</b></label><input type="range" min="0.05" max="0.95" step="0.01" v-model.number="p0" /></div>
      <div class="pg-row"><label><span>집단 1의 기저율 p₁</span><b>{{ p1.toFixed(2) }}</b></label><input type="range" min="0.05" max="0.95" step="0.01" v-model.number="p1" /></div>
      <div class="pg-row"><label><span>공통 TPR</span><b>{{ tpr.toFixed(2) }}</b></label><input type="range" min="0.05" max="1" step="0.01" v-model.number="tpr" /></div>
      <div class="pg-row"><label><span>공통 FPR</span><b>{{ fpr.toFixed(2) }}</b></label><input type="range" min="0" max="0.95" step="0.01" v-model.number="fpr" /></div>
      <div class="pg-out">
        <div><span>독립 위반 |Δ선발|</span><b>{{ Math.abs(sel(p0) - sel(p1)).toFixed(3) }}</b></div>
        <div><span>충분 위반 |ΔPPV|</span><b>{{ Math.abs(ppv(p0) - ppv(p1)).toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">분리는 지켜 둔 채입니다. 처음 값은 51.2.4항의 계산(PPV 0.885 대 0.977)입니다. 세 위반을 모두 0으로 만드는 길을 찾아 보세요. 기저율을 같게 하거나, FPR을 0으로 내리거나(완벽한 예측), TPR과 FPR을 같게 하는(쓸모없는 예측) 길뿐입니다.</div>
    </div>
  </div>
</template>
