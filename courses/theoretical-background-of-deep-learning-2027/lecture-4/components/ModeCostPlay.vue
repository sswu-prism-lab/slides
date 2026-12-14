<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// f: R^n → R^m 의 야코비안 전체를 얻는 데 드는 스윕 수 (책 정리 5.2.1). 전방 n회, 역방 m회.
const ln = ref(6), lm = ref(0)        // log10 n, log10 m
const n = computed(() => Math.round(10 ** ln.value)), m = computed(() => Math.round(10 ** lm.value))
const sx = lin(0, 9, 44, 425), sy = lin(0, 9, 262, 22)
const fmt = v => (v >= 1e4 ? '10^' + Math.log10(v).toFixed(1) : String(v))
const best = computed(() => (n.value < m.value ? '전방' : n.value > m.value ? '역방' : '같음'))
const sweeps = computed(() => Math.min(n.value, m.value))
const cases = [
  { name: '손실의 기울기', n: 9, m: 0 }, { name: '입력 3개, 출력 1000개', n: 0.48, m: 3 },
  { name: '정방 야코비안', n: 2.7, m: 2.7 }, { name: '방향 도함수 하나', n: 6, m: 6 },
]
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <polygon :points="`${sx(0)},${sy(0)} ${sx(9)},${sy(9)} ${sx(9)},${sy(0)}`" style="fill: #5c60a8; opacity: 0.14" />
      <polygon :points="`${sx(0)},${sy(0)} ${sx(9)},${sy(9)} ${sx(0)},${sy(9)}`" style="fill: #4ba08f; opacity: 0.16" />
      <path class="pg-axis" d="M44 22 V262 H425" />
      <path :d="`M${sx(0)} ${sy(0)} L${sx(9)} ${sy(9)}`" style="fill: none; stroke: #9aa0a6; stroke-width: 1.2; stroke-dasharray: 4 3" />
      <text class="pg-tick" x="330" y="230" style="fill: #5c60a8">역방향이 싸다 (m회)</text>
      <text class="pg-tick" x="60" y="48" style="fill: #4ba08f">전방이 싸다 (n회)</text>
      <template v-for="t in [0, 3, 6, 9]" :key="t">
        <text class="pg-tick" :x="sx(t)" y="276" text-anchor="middle">{{ t ? '10^' + t : '1' }}</text>
        <text class="pg-tick" x="40" :y="sy(t) + 4" text-anchor="end">{{ t ? '10^' + t : '1' }}</text>
      </template>
      <text class="pg-tick" x="235" y="292" text-anchor="middle">입력 차원 n</text>
      <text class="pg-tick" x="48" y="16">출력 차원 m</text>
      <circle v-for="c in cases" :key="c.name" :cx="sx(c.n)" :cy="sy(c.m)" r="3" style="fill: #9aa0a6" />
      <circle :cx="sx(ln)" :cy="sy(lm)" r="6" style="fill: #c2410c" />
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>입력 차원 n</span><b>{{ fmt(n) }}</b></label>
        <input type="range" min="0" max="9" step="0.1" v-model.number="ln" />
      </div>
      <div class="pg-row">
        <label><span>출력 차원 m</span><b>{{ fmt(m) }}</b></label>
        <input type="range" min="0" max="9" step="0.1" v-model.number="lm" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="ln = 9; lm = 0">손실의 기울기</button>
        <button class="alt" @click="ln = 0.5; lm = 3">입력 3, 출력 1000</button>
      </div>
      <div class="pg-out">
        <div><span>전방 모드: 스윕 수</span><b>{{ fmt(n) }}</b></div>
        <div><span>역방향 모드: 스윕 수</span><b>{{ fmt(m) }}</b></div>
        <div><span>싼 쪽 / 필요한 스윕</span><b>{{ best }} / {{ fmt(sweeps) }}</b></div>
        <div><span>스윕 하나의 비용</span><b>평가의 상수배 (≤ 4C)</b></div>
      </div>
      <div class="pg-note">야코비안 전체가 아니라 곱 하나만 필요하면 사정이 다릅니다. Jv 하나는 전방 1회, Jᵀδ 하나는 역방 1회입니다. 손실의 기울기는 m = 1인 Jᵀδ이므로 n이 아무리 커도 역방 1회입니다.</div>
    </div>
  </div>
</template>
