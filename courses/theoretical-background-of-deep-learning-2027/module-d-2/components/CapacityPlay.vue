<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 고정 버퍼 C = ceil(phi k T / E) 와 낙오·낭비 (책 17.4절). 기준 배정은 책 예제 17.4.1 (T = 1024, E = 8, k = 1).
const L0 = [310, 240, 150, 120, 90, 60, 34, 20], T = 1024, E = 8, phi = ref(1.25), u = ref(1)
const load = computed(() => L0.map(v => Math.max(0, T / E + u.value * (v - T / E))))
const C = computed(() => Math.ceil(phi.value * T / E - 1e-9))
const drop = computed(() => load.value.reduce((s, v) => s + Math.max(0, v - C.value), 0))
const waste = computed(() => load.value.reduce((s, v) => s + Math.max(0, C.value - v), 0))
const tot = computed(() => load.value.reduce((s, v) => s + v, 0))
const bx = lin(0, E, 52, 428), top = 520, sy = lin(0, top, 262, 20)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M48 20 V262 H430" />
      <g v-for="i in E" :key="i">
        <rect :x="bx(i - 1) + 6" :y="sy(Math.min(C, top))" width="35" :height="262 - sy(Math.min(C, top))" fill="#9aa0a6" fill-opacity="0.16" />
        <rect :x="bx(i - 1) + 6" :y="sy(Math.min(load[i - 1], C))" width="35" :height="262 - sy(Math.min(load[i - 1], C))" fill="#5c60a8" />
        <rect v-if="load[i - 1] > C" :x="bx(i - 1) + 6" :y="sy(Math.min(load[i - 1], top))" width="35" :height="sy(C) - sy(Math.min(load[i - 1], top))" fill="#c2410c" />
        <text class="pg-tick" :x="bx(i - 1) + 23" y="276" text-anchor="middle">{{ i }}</text>
      </g>
      <path v-if="C <= top" :d="`M48 ${sy(C)} H430`" stroke="#4ba08f" stroke-width="1.5" stroke-dasharray="6 4" />
      <text v-for="v in [0, 128, 256, 384, 512]" :key="v" class="pg-tick" x="44" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="426" y="292" text-anchor="end">전문가</text>
      <text class="pg-tick" x="426" y="32" text-anchor="end" fill="#c2410c">주황: 낙오되는 토큰</text>
      <text class="pg-tick" x="426" y="48" text-anchor="end" fill="#9aa0a6">회색: 빈 슬롯</text>
      <text v-if="C <= top" class="pg-tick" x="426" :y="sy(C) - 4" text-anchor="end" fill="#4ba08f">용량 C = {{ C }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>용량 계수 φ</span><b>{{ phi.toFixed(2) }}</b></label><input type="range" min="1" max="3" step="0.05" v-model.number="phi" /></div>
      <div class="pg-row"><label><span>부하의 불균형 (1 = 예제의 배정)</span><b>{{ u.toFixed(2) }}</b></label><input type="range" min="0" max="1.4" step="0.02" v-model.number="u" /></div>
      <div class="pg-out">
        <div><span>용량 C (전문가당 슬롯)</span><b>{{ C }}</b></div>
        <div><span>낙오되는 토큰</span><b>{{ Math.round(drop) }} ({{ (100 * drop / tot).toFixed(1) }}%)</b></div>
        <div><span>빈 슬롯</span><b>{{ Math.round(waste) }} ({{ (100 * waste / (E * C)).toFixed(1) }}%)</b></div>
        <div><span>버퍼 전체</span><b>{{ E * C }}슬롯</b></div>
      </div>
      <div class="pg-note">처음 값은 예제 17.4.1입니다(낙오 22%, 낭비 38%). φ를 올리면 낙오가 줄고 빈 슬롯이 늘어납니다. 부하가 균등하면(불균형 0) φ = 1에서 둘 다 0입니다. 낙오와 낭비는 같은 불균형의 양면입니다.</div>
    </div>
  </div>
</template>
