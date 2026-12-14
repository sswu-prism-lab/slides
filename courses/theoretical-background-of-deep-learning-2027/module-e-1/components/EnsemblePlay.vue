<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 쌍 상관이 r 로 같은 추정량 K 개의 평균: 표준편차 = s sqrt((1 + (K - 1) r) / K). 책 22.5.2항의 실측(0.0176 -> 0.0057, K = 32)을
// 이 등상관 모형에 맞추면 r 은 약 0.076 이다. 등상관은 이 플레이그라운드의 가정이다.
const S0 = 0.0176, lk = ref(5), r = ref(0.076)
const K = computed(() => Math.round(2 ** lk.value))
const sd = (k, rr) => S0 * Math.sqrt((1 + (k - 1) * rr) / k)
const keff = computed(() => K.value / (1 + (K.value - 1) * r.value))
const sx = lin(0, 7, 48, 428), sy = lin(0, 0.019, 268, 20)
const cur = rr => path(Array.from({ length: 71 }, (_, i) => { const e = 7 * i / 70; return [sx(e), sy(sd(2 ** e, rr))] }))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M48 20 V268 H428" />
      <path :d="cur(0)" fill="none" stroke="#9aa0a6" stroke-width="1.6" stroke-dasharray="5 4" />
      <path :d="cur(r)" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <path v-if="r > 0" :d="`M48 ${sy(S0 * Math.sqrt(r))} H428`" stroke="#4ba08f" stroke-width="1" stroke-dasharray="2 4" />
      <circle :cx="sx(lk)" :cy="sy(sd(K, r))" r="6" fill="#c2410c" />
      <circle :cx="sx(5)" :cy="sy(0.0057)" r="4" fill="none" stroke="#c2410c" stroke-width="1.5" />
      <text v-for="e in [0, 1, 2, 3, 4, 5, 6, 7]" :key="e" class="pg-tick" :x="sx(e)" y="282" text-anchor="middle">{{ 2 ** e }}</text>
      <text v-for="v in [0, 0.005, 0.01, 0.015]" :key="v" class="pg-tick" x="44" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">앙상블 크기 K (로그 눈금)</text>
      <text class="pg-tick" x="426" y="32" text-anchor="end" fill="#9aa0a6">점선: 독립일 때 1 / √K</text>
      <text class="pg-tick" x="426" y="48" text-anchor="end" fill="#5c60a8">실선: 상관 r</text>
      <text class="pg-tick" x="426" y="64" text-anchor="end" fill="#c2410c">빈 원: 책의 실측 (K = 32)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>앙상블 크기 K</span><b>{{ K }}</b></label><input type="range" min="0" max="7" step="1" v-model.number="lk" /></div>
      <div class="pg-row"><label><span>프롬프트 사이의 상관 r</span><b>{{ r.toFixed(3) }}</b></label><input type="range" min="0" max="0.5" step="0.002" v-model.number="r" /></div>
      <div class="pg-out">
        <div><span>정확도의 표준편차</span><b>{{ sd(K, r).toFixed(4) }}</b></div>
        <div><span>독립이라면</span><b>{{ sd(K, 0).toFixed(4) }}</b></div>
        <div><span>유효 앙상블 크기</span><b>{{ keff.toFixed(1) }}</b></div>
        <div><span>K를 무한히 키웠을 때의 바닥</span><b>{{ (S0 * Math.sqrt(r)).toFixed(4) }}</b></div>
      </div>
      <div class="pg-note">프롬프트 하나의 표준편차는 책의 0.0176입니다. 상관이 0.076이면 32개 앙상블이 0.0057로, 독립적인 9.5개만큼만 일합니다. 상관이 있으면 K를 아무리 키워도 표준편차가 s√r 아래로 내려가지 않습니다. 모든 쌍의 상관이 같다는 것은 이 그림의 가정입니다.</div>
    </div>
  </div>
</template>
