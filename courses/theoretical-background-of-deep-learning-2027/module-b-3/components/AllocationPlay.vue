<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 제약 C = 6ND 아래 L = A N^-alpha + B D^-beta + L_inf 의 최소 (책 정리 38.2.1). 상수는 연습 38.2.1의 값.
const A = 406, B = 410, Linf = 1.69
const al = ref(0.34), be = ref(0.28), c = ref(21)
const L = (lgN, lgC) => A * 10 ** (-al.value * lgN) + B * (10 ** lgC / (6 * 10 ** lgN)) ** (-be.value) + Linf
const best = lgC => (Math.log10(al.value * A / (be.value * B * 6 ** be.value)) + be.value * lgC) / (al.value + be.value)
const nStar = computed(() => best(c.value)), dStar = computed(() => c.value - Math.log10(6) - nStar.value)
const x0 = computed(() => nStar.value - 3), sx = computed(() => lin(x0.value, x0.value + 6, 44, 426))
const lo = computed(() => L(nStar.value, c.value)), sy = computed(() => lin(lo.value - 0.02 * (lo.value - Linf), lo.value + 1.2 * (lo.value - Linf), 276, 14))
const curve = computed(() => { let s = ''; for (let i = 0; i <= 120; i++) { const x = x0.value + 6 * i / 120; s += (i ? 'L' : 'M') + sx.value(x).toFixed(1) + ' ' + Math.max(sy.value(L(x, c.value)), 14).toFixed(1) + ' ' } return s })
const e = v => { const p = Math.floor(v); return (10 ** (v - p)).toFixed(2) + '×10^' + p }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <defs><clipPath id="alc"><rect x="44" y="14" width="382" height="262" /></clipPath></defs>
      <path class="pg-axis" d="M44 14 V276 H426" />
      <path :d="curve" fill="none" stroke="#5c60a8" stroke-width="2.2" clip-path="url(#alc)" />
      <path :d="`M${sx(nStar)} 14 V276`" stroke="#c2410c" stroke-width="1" stroke-dasharray="4 3" />
      <circle :cx="sx(nStar)" :cy="sy(lo)" r="5.5" fill="#c2410c" />
      <text v-for="k in [-2, -1, 0, 1, 2]" :key="k" class="pg-tick" :x="sx(nStar + k)" y="290" text-anchor="middle">{{ k === 0 ? 'N*' : (k > 0 ? '×10^' + k : '÷10^' + (-k)) }}</text>
      <text class="pg-tick" x="235" y="30" text-anchor="middle">세로축: 손실 L(N)</text>
      <text class="pg-tick" x="235" y="44" text-anchor="middle">가로축: 모델 크기 N (C 고정, D = C / 6N)</text>
      <text class="pg-tick" x="60" y="150">모델이 작다</text><text class="pg-tick" x="410" y="150" text-anchor="end">데이터가 적다</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>모델 쪽 지수 α</span><b>{{ al.toFixed(2) }}</b></label><input type="range" min="0.1" max="0.8" step="0.01" v-model.number="al" /></div>
      <div class="pg-row"><label><span>데이터 쪽 지수 β</span><b>{{ be.toFixed(2) }}</b></label><input type="range" min="0.1" max="0.8" step="0.01" v-model.number="be" /></div>
      <div class="pg-row"><label><span>계산 예산 log₁₀ C</span><b>{{ c.toFixed(1) }}</b></label><input type="range" min="18" max="25" step="0.1" v-model.number="c" /></div>
      <div class="pg-out">
        <div><span>a = β / (α + β)</span><b>{{ (be / (al + be)).toFixed(4) }}</b></div>
        <div><span>N*</span><b>{{ e(nStar) }}</b></div>
        <div><span>D*</span><b>{{ e(dStar) }}</b></div>
        <div><span>D* / N*</span><b>{{ (10 ** (dStar - nStar)).toPrecision(3) }}</b></div>
        <div><span>최소 손실</span><b>{{ lo.toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">α를 0.34에서 0.30으로만 옮겨도 N*와 D*/N*가 몇 배씩 달라집니다. 예산을 키우면 N*는 C^a로, D*는 C^(1−a)로 자랍니다.</div>
    </div>
  </div>
</template>
