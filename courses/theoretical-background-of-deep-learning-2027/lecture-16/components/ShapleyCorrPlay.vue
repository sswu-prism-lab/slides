<script setup>
import { ref, computed } from 'vue'
import './pg.css'
// f = z0 + z2. z1 은 모델이 쓰지 않고 z0 과 상관 ρ (평균 0, 분산 1 의 가우시안). 주변부와 조건부 가치 함수의 섀플리 값 (책 46.4.5항).
const rho = ref(0.9), x0 = ref(2), x1 = ref(2)
const x2 = 1
const marg = computed(() => [x0.value, 0, x2])
const cond = computed(() => [x0.value - rho.value * x1.value / 2, rho.value * x1.value / 2, x2])
const sc = 44, base = 250
const bars = computed(() => [0, 1, 2].map(i => ({ m: marg.value[i], c: cond.value[i] })))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" :d="`M30 ${base} H430`" />
      <g v-for="(b, i) in bars" :key="i">
        <rect :x="60 + i * 130" :y="base - Math.max(b.m * sc, 0)" width="40" :height="Math.abs(b.m * sc)" style="fill: #5c60a8" />
        <rect :x="104 + i * 130" :y="base - Math.max(b.c * sc, 0)" width="40" :height="Math.abs(b.c * sc)" style="fill: #c2410c" />
        <text class="pg-tick" :x="80 + i * 130" :y="base - Math.max(b.m * sc, 0) - 5" text-anchor="middle">{{ b.m.toFixed(2) }}</text>
        <text class="pg-tick" :x="124 + i * 130" :y="base - Math.max(b.c * sc, 0) - 5" text-anchor="middle">{{ b.c.toFixed(2) }}</text>
        <text class="pg-tick" :x="102 + i * 130" :y="base + 18" text-anchor="middle">{{ ['z₀ (가중치 1)', 'z₁ (가중치 0)', 'z₂ (가중치 1)'][i] }}</text>
      </g>
      <text class="pg-tick" x="40" y="24" style="fill: #5c60a8">■ 주변부: 모델이 그 특징을 보지 않게 하면</text>
      <text class="pg-tick" x="40" y="42" style="fill: #c2410c">■ 조건부: 그 특징을 관측하지 못했다면</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>z₀과 z₁의 상관 ρ</span><b>{{ rho.toFixed(2) }}</b></label>
        <input type="range" min="-0.95" max="0.95" step="0.01" v-model.number="rho" />
      </div>
      <div class="pg-row">
        <label><span>입력의 z₀</span><b>{{ x0.toFixed(1) }}</b></label>
        <input type="range" min="-2" max="3" step="0.1" v-model.number="x0" />
      </div>
      <div class="pg-row">
        <label><span>입력의 z₁</span><b>{{ x1.toFixed(1) }}</b></label>
        <input type="range" min="-2" max="3" step="0.1" v-model.number="x1" />
      </div>
      <div class="pg-out">
        <div><span>주변부의 합 / f(x) − E f</span><b>{{ (marg[0] + marg[1] + marg[2]).toFixed(2) }} / {{ (x0 + x2).toFixed(2) }}</b></div>
        <div><span>조건부의 합</span><b>{{ (cond[0] + cond[1] + cond[2]).toFixed(2) }}</b></div>
        <div><span>쓰이지 않는 z₁의 몫: 주변부 / 조건부</span><b>0.00 / {{ cond[1].toFixed(2) }}</b></div>
        <div><span>z₁만 알 때의 조건부 가치 ρ z₁</span><b>{{ (rho * x1).toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">두 방식 모두 합이 같습니다. 효율성 공리는 둘을 가르지 못합니다. 상관이 0이면 둘이 일치합니다. 상관을 올리면 조건부 방식이 z₀의 몫을 덜어 z₁에 줍니다. z₁을 알면 z₀을 짐작할 수 있기 때문입니다. 상관을 음으로 돌리면 쓰이지 않는 특징이 음의 귀속을 받습니다. ρ = 0.9에서 책의 값 1.10과 0.90이 나옵니다.</div>
    </div>
  </div>
</template>
