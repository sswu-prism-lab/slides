<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// L = (h1 w1² + h2 w2²)/2, 잡음 공분산 C = (1−s) c I + s H (대각합을 같게 맞춤). 정상 공분산 Σ_ii = (η/B) C_ii / (2 h_i) (책 정리 45.2.2).
const h2 = ref(0.5), s = ref(0), le = ref(-1.5)
const h1 = 4
const eb = computed(() => 10 ** le.value)
const C = computed(() => { const c = (h1 + h2.value) / 2; return [(1 - s.value) * c + s.value * h1, (1 - s.value) * c + s.value * h2.value] })
const Sg = computed(() => [eb.value * C.value[0] / (2 * h1), eb.value * C.value[1] / (2 * h2.value)])
const Tg = computed(() => eb.value * (h1 + h2.value) / 4)
const Gb = computed(() => [Tg.value / h1, Tg.value / h2.value])
const sc = computed(() => 105 / (2 * Math.sqrt(Math.max(Gb.value[1], Gb.value[0], Sg.value[0], Sg.value[1]))))
const cx = 160, cy = 150
const lv = k => ({ rx: k / Math.sqrt(h1), ry: k / Math.sqrt(h2.value) })
const lsc = computed(() => 118 * Math.sqrt(Math.min(h1, h2.value)))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <ellipse v-for="k in [0.35, 0.65, 1]" :key="k" :cx="cx" :cy="cy" :rx="lv(k).rx * lsc" :ry="lv(k).ry * lsc" style="fill: none; stroke: #9aa0a6; stroke-width: 0.9" />
      <ellipse :cx="cx" :cy="cy" :rx="2 * Math.sqrt(Gb[0]) * sc" :ry="2 * Math.sqrt(Gb[1]) * sc" style="fill: none; stroke: #4ba08f; stroke-width: 2; stroke-dasharray: 5 3" />
      <ellipse :cx="cx" :cy="cy" :rx="2 * Math.sqrt(Sg[0]) * sc" :ry="2 * Math.sqrt(Sg[1]) * sc" style="fill: #c2410c; opacity: 0.22" />
      <ellipse :cx="cx" :cy="cy" :rx="2 * Math.sqrt(Sg[0]) * sc" :ry="2 * Math.sqrt(Sg[1]) * sc" style="fill: none; stroke: #c2410c; stroke-width: 2.2" />
      <text class="pg-tick" x="300" y="40" style="fill: #9aa0a6">회색: 손실의 등고선</text>
      <text class="pg-tick" x="300" y="58" style="fill: #c2410c">SGD의 정상 분포 (2σ)</text>
      <text class="pg-tick" x="300" y="76" style="fill: #4ba08f">같은 온도의 깁스 분포</text>
      <text class="pg-tick" :x="cx" y="292" text-anchor="middle">가로: 곡률 4인 방향, 세로: 곡률 {{ h2.toFixed(2) }}인 방향</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>잡음의 구조: 등방 (0) ↔ 헤시안에 비례 (1)</span><b>{{ s.toFixed(2) }}</b></label>
        <input type="range" min="0" max="1" step="0.01" v-model.number="s" />
      </div>
      <div class="pg-row">
        <label><span>평평한 방향의 곡률 h₂</span><b>{{ h2.toFixed(2) }}</b></label>
        <input type="range" min="0.1" max="4" step="0.05" v-model.number="h2" />
      </div>
      <div class="pg-row">
        <label><span>η/B</span><b>{{ eb.toExponential(1) }}</b></label>
        <input type="range" min="-3" max="-0.5" step="0.05" v-model.number="le" />
      </div>
      <div class="pg-out">
        <div><span>정상 분산 Σ₁₁, Σ₂₂</span><b>{{ Sg[0].toExponential(2) }}, {{ Sg[1].toExponential(2) }}</b></div>
        <div><span>분산의 비 Σ₂₂/Σ₁₁</span><b>{{ (Sg[1] / Sg[0]).toFixed(2) }}</b></div>
        <div><span>깁스 분포라면 h₁/h₂</span><b>{{ (h1 / h2).toFixed(2) }}</b></div>
        <div><span>판정</span><b>{{ Math.abs(Sg[1] / Sg[0] - h1 / h2) < 0.01 * h1 / h2 ? '깁스 분포' : '깁스 분포가 아님' }}</b></div>
      </div>
      <div class="pg-note">잡음이 등방이면 정상 분포가 손실의 등고선과 같은 모양입니다. 평평한 방향으로 길게 퍼집니다. 잡음이 헤시안에 비례하면 정상 분포가 원이 됩니다. 가파른 방향의 잡음이 큰 만큼 복원력도 크기 때문입니다. η/B는 크기만 바꾸고 모양은 바꾸지 않습니다. 실제 신경망은 오른쪽 끝에 가깝습니다.</div>
    </div>
  </div>
</template>
