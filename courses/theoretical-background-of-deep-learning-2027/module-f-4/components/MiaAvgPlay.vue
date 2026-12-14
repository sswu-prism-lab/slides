<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 비율 alpha 를 확실히 식별하고 나머지에는 무작위로 답하는 공격 (책 명제 52.1.1). ROC 는 (0, alpha) 에서 (1, 1) 로 가는 직선이다.
const la = ref(-2), ln = ref(6)
const alpha = computed(() => 10 ** la.value), N = computed(() => 10 ** ln.value)
const sx = lin(0, 1, 60, 300), sy = lin(0, 1, 268, 28)
const roc = computed(() => path([[sx(0), sy(0)], [sx(0), sy(alpha.value)], [sx(1), sy(1)]]))
const fmt = v => v >= 1e4 ? (v / 1e4).toFixed(v >= 1e5 ? 0 : 1) + '만' : Math.round(v).toLocaleString()
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M60 28 V268 H300" />
      <path :d="`M${sx(0)} ${sy(0)} L${sx(1)} ${sy(1)}`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <path :d="roc" fill="none" stroke="#5c60a8" stroke-width="2.4" />
      <circle :cx="sx(0)" :cy="sy(alpha)" r="5" fill="#c2410c" />
      <text class="pg-tick" x="300" y="284" text-anchor="end">위양성률 FPR</text>
      <text class="pg-tick" x="64" y="20">TPR</text>
      <text class="pg-tick" x="70" :y="sy(alpha) - 6" fill="#c2410c">FPR = 0에서 TPR = α</text>
      <rect x="330" :y="268 - 240 * (0.5 + alpha / 4)" width="34" :height="240 * (0.5 + alpha / 4)" style="fill: #5c60a8; opacity: 0.8" />
      <rect x="380" y="148" width="34" height="120" style="fill: #9aa0a6; opacity: 0.6" />
      <text class="pg-tick" x="347" y="284" text-anchor="middle">이 공격</text>
      <text class="pg-tick" x="397" y="284" text-anchor="middle">우연</text>
      <text class="pg-tick" x="372" y="20" text-anchor="middle">균형 정확도</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>확실히 식별되는 비율 α (로그 눈금)</span><b>{{ (100 * alpha).toFixed(alpha < 0.01 ? 2 : 1) }}%</b></label><input type="range" min="-4" max="-0.5" step="0.02" v-model.number="la" /></div>
      <div class="pg-row"><label><span>학습 집합의 크기 (로그 눈금)</span><b>{{ fmt(N) }}명</b></label><input type="range" min="3" max="8" step="0.1" v-model.number="ln" /></div>
      <div class="pg-out">
        <div><span>균형 정확도 1/2 + α/4</span><b>{{ (0.5 + alpha / 4).toFixed(4) }}</b></div>
        <div><span>AUC 1/2 + α/2</span><b>{{ (0.5 + alpha / 2).toFixed(4) }}</b></div>
        <div><span>FPR = 0에서의 TPR</span><b>{{ alpha.toFixed(4) }}</b></div>
        <div><span>확실히 식별되는 사람</span><b>{{ fmt(alpha * N) }}명</b></div>
      </div>
      <div class="pg-note">ROC 곡선은 대각선과 거의 겹치고, 다른 것은 왼쪽 끝뿐입니다. 균형 정확도는 우연과 α/4만큼만 다릅니다. 1%가 완전히 노출되어도 0.5025입니다. 학습 집합이 100만 명이면 1만 명입니다. AUC의 식은 이 그림의 ROC에서 계산한 값입니다.</div>
    </div>
  </div>
</template>
