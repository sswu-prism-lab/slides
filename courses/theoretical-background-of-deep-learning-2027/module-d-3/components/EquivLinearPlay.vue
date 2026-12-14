<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal } from './pgutil.js'
// 순열 등변 선형층 L = alpha I + beta 11^T (책 정리 18.3.2)와 제약 없는 층의 등변 검사. n = 5.
const n = 5, X = [0.9, -0.4, 0.3, 1.2, -0.7], alpha = ref(1), beta = ref(0.3), seed = ref(1)
const r0 = rng(5), W = Array.from({ length: n }, () => Array.from({ length: n }, () => 0.5 * normal(r0)))
const perm = computed(() => { const p = [0, 1, 2, 3, 4]; if (seed.value === 0) return p; const r = rng(100 + seed.value); for (let i = n - 1; i > 0; i--) { const j = Math.floor(r() * (i + 1)); [p[i], p[j]] = [p[j], p[i]] } return p })
const Lc = v => { const s = v.reduce((a, b) => a + b, 0); return v.map(u => alpha.value * u + beta.value * s) }
const Lu = v => W.map(row => row.reduce((a, w, j) => a + w * v[j], 0))
const P = v => perm.value.map(i => v[i])
const px = computed(() => P(X)), yc = computed(() => Lc(px.value)), yu = computed(() => Lu(px.value))
const dist = (a, b) => Math.sqrt(a.reduce((s, v, i) => s + (v - b[i]) ** 2, 0))
const ec = computed(() => dist(yc.value, P(Lc(X)))), eu = computed(() => dist(yu.value, P(Lu(X))))
const bx = lin(0, n, 56, 426), s1 = lin(-2, 2, 136, 24), s2 = lin(-3, 3, 276, 164)
const COL = ['#5c60a8', '#4ba08f', '#c2410c', '#B07D00', '#9aa0a6']
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" :d="`M50 ${s1(0)} H430 M50 ${s2(0)} H430`" />
      <g v-for="i in n" :key="i">
        <rect :x="bx(i - 1) + 18" :y="Math.min(s1(0), s1(px[i - 1]))" width="36" :height="Math.abs(s1(px[i - 1]) - s1(0))" :fill="COL[perm[i - 1]]" />
        <rect :x="bx(i - 1) + 18" :y="Math.min(s2(0), s2(yc[i - 1]))" width="36" :height="Math.abs(s2(yc[i - 1]) - s2(0))" :fill="COL[perm[i - 1]]" fill-opacity="0.8" />
        <text class="pg-tick" :x="bx(i - 1) + 36" y="150" text-anchor="middle">원소 {{ perm[i - 1] + 1 }}</text>
        <text class="pg-tick" :x="bx(i - 1) + 36" y="292" text-anchor="middle">자리 {{ i }}</text>
      </g>
      <text class="pg-tick" x="56" y="16">입력 (색은 원소의 정체)</text>
      <text class="pg-tick" x="56" y="170">등변 층의 출력 α x + β Σx</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>자기 항 α</span><b>{{ alpha.toFixed(2) }}</b></label><input type="range" min="-2" max="2" step="0.05" v-model.number="alpha" /></div>
      <div class="pg-row"><label><span>전체 합의 주입 β</span><b>{{ beta.toFixed(2) }}</b></label><input type="range" min="-1" max="1" step="0.05" v-model.number="beta" /></div>
      <div class="pg-btns"><button @click="seed++">입력 섞기</button><button class="ghost" @click="seed = 0">원래 순서</button></div>
      <div class="pg-out">
        <div><span>등변 층의 등변 오차</span><b>{{ ec.toFixed(4) }}</b></div>
        <div><span>제약 없는 층의 등변 오차</span><b>{{ eu.toFixed(4) }}</b></div>
        <div><span>자유도: 등변 층, 제약 없는 층</span><b>2, {{ n * n }}</b></div>
      </div>
      <div class="pg-note">입력을 섞으면 등변 층의 출력 막대도 같은 순서로 섞입니다. 색을 따라가 보세요. 오차는 ‖L(Px) − P L(x)‖입니다. 제약 없는 무작위 층은 섞을 때마다 다른 값을 냅니다. β를 0으로 두면 원소들이 서로를 보지 못합니다.</div>
    </div>
  </div>
</template>
