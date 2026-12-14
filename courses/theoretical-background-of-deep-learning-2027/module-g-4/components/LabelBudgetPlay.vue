<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 잡음은 데이터로 지워지고 편향은 지워지지 않는다 (책 55.7.2항, 55.7.5항) 를 가장 단순한 모형으로 옮긴 것.
// 보상 추정의 평균제곱오차: 사람 sigma_H^2 / B, AI sigma_A^2 / (C B) + b^2. 책의 실험 설정 (T_H = 1.0, T_A = 0.4, C = 20) 을 처음 값으로 두었다. 곡선 자체는 책의 것이 아니다.
const sH = ref(1.0), sA = ref(0.4), C = ref(20), bias = ref(0.02), lB = ref(2.5)
const B = computed(() => 10 ** lB.value)
const eH = b => sH.value ** 2 / b, eA = b => sA.value ** 2 / (C.value * b) + bias.value ** 2
const cross = computed(() => { const num = sH.value ** 2 - sA.value ** 2 / C.value; return bias.value > 0 && num > 0 ? num / bias.value ** 2 : null })
const sx = lin(1, 5, 52, 428), sy = lin(-5.5, 0.5, 268, 20), cl = v => Math.max(-5.5, Math.min(0.5, Math.log10(v)))
const cur = f => path(Array.from({ length: 81 }, (_, k) => { const e = 1 + 4 * k / 80; return [sx(e), sy(cl(f(10 ** e)))] }))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M52 20 V268 H428" />
      <path :d="cur(eH)" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <path :d="cur(eA)" fill="none" stroke="#c2410c" stroke-width="2.2" />
      <path v-if="cross && cross > 10 && cross < 1e5" :d="`M${sx(Math.log10(cross))} 268 V20`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <circle :cx="sx(lB)" :cy="sy(cl(eH(B)))" r="5" style="fill: #5c60a8" />
      <circle :cx="sx(lB)" :cy="sy(cl(eA(B)))" r="5" style="fill: #c2410c" />
      <text v-for="e in [1, 2, 3, 4, 5]" :key="e" class="pg-tick" :x="sx(e)" y="282" text-anchor="middle">{{ 10 ** e }}</text>
      <text v-for="e in [-5, -4, -3, -2, -1, 0]" :key="'y' + e" class="pg-tick" x="48" :y="sy(e) + 3" text-anchor="end">1e{{ e }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">예산 B (사람 레이블 단위, 로그 눈금)</text>
      <text class="pg-tick" x="58" y="14">보상 추정의 평균제곱오차 (로그 눈금)</text>
      <text class="pg-tick" x="426" y="34" text-anchor="end" style="fill: #5c60a8">파랑: 사람 B쌍</text>
      <text class="pg-tick" x="426" y="48" text-anchor="end" style="fill: #c2410c">주황: AI {{ C }}B쌍</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>AI 판정자의 편향 b</span><b>{{ bias.toFixed(3) }}</b></label><input type="range" min="0" max="0.2" step="0.002" v-model.number="bias" /></div>
      <div class="pg-row"><label><span>AI 레이블이 몇 배 싼가 C</span><b>{{ C }}</b></label><input type="range" min="1" max="100" step="1" v-model.number="C" /></div>
      <div class="pg-row"><label><span>AI 판정자의 잡음</span><b>{{ sA.toFixed(2) }}</b></label><input type="range" min="0.1" max="1.5" step="0.05" v-model.number="sA" /></div>
      <div class="pg-row"><label><span>예산 B (로그 눈금)</span><b>{{ Math.round(B) }}</b></label><input type="range" min="1" max="5" step="0.02" v-model.number="lB" /></div>
      <div class="pg-out">
        <div><span>이 예산에서 오차가 작은 쪽</span><b>{{ eH(B) < eA(B) ? '사람' : 'AI' }}</b></div>
        <div><span>교차하는 예산</span><b>{{ cross ? (cross > 1e7 ? '1000만 초과' : Math.round(cross).toLocaleString()) : '없음 (AI가 언제나 유리)' }}</b></div>
        <div><span>AI 쪽 오차의 바닥 b²</span><b>{{ (bias ** 2).toExponential(1) }}</b></div>
      </div>
      <div class="pg-note">파란 선은 예산과 함께 끝없이 내려가고, 주황 선은 편향의 제곱에서 멈춥니다. 편향이 0이 아니면 싼 레이블이 이기는 구간은 유한합니다. 처음 값은 교차가 2500 근처에 오도록 편향을 정한 것입니다(책의 실습에서는 교차가 예산 3000 근처였습니다). 이 곡선은 책의 실험이 아니라 가장 단순한 모형입니다.</div>
    </div>
  </div>
</template>
