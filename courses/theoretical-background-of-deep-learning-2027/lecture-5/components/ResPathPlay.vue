<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 잔차 사슬의 경로 전개 (책 9.2.2항). 길이 k 경로의 총 기여 C(L,k)(ασ)^k.
const L = ref(24), sig = ref(0.5), scale = ref('none')
const alpha = computed(() => (scale.value === 'sqrt' ? 1 / Math.sqrt(L.value) : scale.value === 'lin' ? 1 / L.value : 1))
const s = computed(() => sig.value * alpha.value)
const logC = (n, k) => { let v = 0; for (let i = 1; i <= k; i++) v += Math.log10((n - k + i) / i); return v }
const contrib = computed(() => Array.from({ length: L.value + 1 }, (_, k) => logC(L.value, k) + k * Math.log10(s.value)))
const top = computed(() => Math.max(...contrib.value))
const floor = computed(() => Math.max(Math.min(...contrib.value), top.value - 6) - 0.4)
const sy = computed(() => lin(floor.value, top.value, 258, 30))
const bw = computed(() => 380 / (L.value + 1))
const kstar = computed(() => contrib.value.indexOf(top.value))
const mean = computed(() => L.value * s.value / (1 + s.value))
const fmt = l => (Math.abs(l) < 3 ? (10 ** l).toFixed(l < 0 ? 3 : 1) : '10^' + l.toFixed(1))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M40 30 V258 H430" />
      <rect v-for="(c, k) in contrib" :key="k" :x="44 + k * bw" :y="Math.min(sy(c), 258)" :width="Math.max(bw - 1.5, 1)" :height="Math.max(258 - Math.min(sy(c), 258), 0)" :style="{ fill: k === kstar ? '#c2410c' : k === L ? '#4ba08f' : '#5c60a8' }" />
      <text class="pg-tick" x="46" y="22">길이 k 경로의 총 기여 C(L,k)(ασ)^k (로그 눈금, 위쪽 끝 {{ fmt(top) }})</text>
      <text class="pg-tick" x="44" y="272" text-anchor="middle">0</text>
      <text class="pg-tick" :x="44 + L * bw + bw / 2" y="272" text-anchor="middle">{{ L }}</text>
      <text class="pg-tick" x="236" y="290" text-anchor="middle">경로 길이 k (지나간 분기의 수)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>깊이 L</span><b>{{ L }}</b></label>
        <input type="range" min="4" max="64" step="1" v-model.number="L" />
      </div>
      <div class="pg-row">
        <label><span>분기 야코비안의 크기 σ</span><b>{{ sig.toFixed(2) }}</b></label>
        <input type="range" min="0.1" max="1.5" step="0.05" v-model.number="sig" />
      </div>
      <div class="pg-btns">
        <button :class="scale === 'none' ? 'alt' : 'ghost'" @click="scale = 'none'">α = 1</button>
        <button :class="scale === 'sqrt' ? 'alt' : 'ghost'" @click="scale = 'sqrt'">α = 1/√L</button>
        <button :class="scale === 'lin' ? 'alt' : 'ghost'" @click="scale = 'lin'">α = 1/L</button>
      </div>
      <div class="pg-out">
        <div><span>가장 크게 기여하는 길이 (주황)</span><b>{{ kstar }}</b></div>
        <div><span>기여 가중 평균 길이 Lασ/(1+ασ)</span><b>{{ mean.toFixed(1) }}</b></div>
        <div><span>무작위 야코비안의 증폭률 (1+α²σ²)^(L/2)</span><b>{{ fmt(L / 2 * Math.log10(1 + s * s)) }}</b></div>
        <div><span>평범한 망: 가장 긴 경로 하나 (초록)</span><b>{{ fmt(L * Math.log10(s)) }}</b></div>
      </div>
      <div class="pg-note">기울기의 대부분은 깊이보다 훨씬 짧은 경로에서 옵니다. σ를 키우면 봉우리가 긴 경로 쪽으로 옮겨 가고 증폭률이 깊이의 지수로 자랍니다. 분기를 1/√L로 줄이면 증폭률이 깊이와 무관하게 유계가 됩니다.</div>
    </div>
  </div>
</template>
