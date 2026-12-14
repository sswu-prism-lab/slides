<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// PAC-Bayes 경계 (책 식 (33.14)): kl(L̂ ‖ L) <= (KL + log(2√n/δ)) / n 을 L 에 대해 푼다. δ = 0.05.
const ln = ref(3.18), lkl = ref(4.35), lhat = ref(0.05)
const delta = 0.05
const kl = (q, p) => (q > 0 ? q * Math.log(q / p) : 0) + (q < 1 ? (1 - q) * Math.log((1 - q) / (1 - p)) : 0)
const klinv = (q, c) => { let lo = q, hi = 1 - 1e-12; for (let i = 0; i < 60; i++) { const mid = (lo + hi) / 2; if (kl(q, mid) < c) lo = mid; else hi = mid } return lo }
const rhs = (KL, n) => (KL + Math.log(2 * Math.sqrt(n) / delta)) / n
const n = computed(() => Math.round(10 ** ln.value)), KL = computed(() => 10 ** lkl.value)
const c = computed(() => rhs(KL.value, n.value))
const bound = computed(() => klinv(lhat.value, c.value))
const sx = lin(2, 6, 44, 430), sy = lin(0, 1, 262, 30)
const ns = Array.from({ length: 81 }, (_, i) => 2 + i * 0.05)
const curve = computed(() => path(ns.map(l => [sx(l), sy(klinv(lhat.value, rhs(KL.value, 10 ** l)))])))
const pin = computed(() => path(ns.map(l => [sx(l), sy(Math.min(1, lhat.value + Math.sqrt(rhs(KL.value, 10 ** l) / 2)))])))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 30 V262 H430" />
      <path :d="`M44 ${sy(lhat)} H430`" style="fill: none; stroke: #4ba08f; stroke-width: 1.2; stroke-dasharray: 4 3" />
      <path :d="pin" style="fill: none; stroke: #9aa0a6; stroke-width: 1.4; stroke-dasharray: 2 3" />
      <path :d="curve" style="fill: none; stroke: #c2410c; stroke-width: 2.4" />
      <circle :cx="sx(ln)" :cy="sy(bound)" r="5" style="fill: #c2410c" />
      <text v-for="e in [2, 3, 4, 5, 6]" :key="e" class="pg-tick" :x="sx(e)" y="278" text-anchor="middle">10^{{ e }}</text>
      <text v-for="v in [0, 0.25, 0.5, 0.75, 1]" :key="v" class="pg-tick" x="40" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="237" y="294" text-anchor="middle">표본 수 n</text>
      <text class="pg-tick" x="50" y="22" style="fill: #c2410c">경계 (kl의 역함수)</text>
      <text class="pg-tick" x="170" y="22" style="fill: #9aa0a6">느슨한 꼴 L̂ + √(c/2)</text>
      <text class="pg-tick" x="310" y="22" style="fill: #4ba08f">확률적 학습 오류 L̂</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>표본 수 n</span><b>{{ n.toLocaleString() }}</b></label>
        <input type="range" min="2" max="6" step="0.01" v-model.number="ln" />
      </div>
      <div class="pg-row">
        <label><span>KL(Q‖π)</span><b>{{ KL.toFixed(KL < 10 ? 2 : 0) }}</b></label>
        <input type="range" min="-0.5" max="5" step="0.01" v-model.number="lkl" />
      </div>
      <div class="pg-row">
        <label><span>확률적 학습 오류 L̂</span><b>{{ lhat.toFixed(3) }}</b></label>
        <input type="range" min="0" max="0.95" step="0.005" v-model.number="lhat" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="ln = 3.18; lkl = 4.35">n = 1500, KL/n = 14.8</button>
        <button class="alt" @click="ln = 5.107; lkl = 2.751">n = 128000, KL = 563.7</button>
      </div>
      <div class="pg-out">
        <div><span>KL / n</span><b>{{ (KL / n).toFixed(4) }}</b></div>
        <div><span>우변 c = (KL + log(2√n/δ)) / n</span><b>{{ c.toFixed(4) }}</b></div>
        <div><span>경계</span><b>{{ bound.toFixed(4) }}</b></div>
        <div><span>판정</span><b>{{ bound > 0.999 ? '공허 (1에 붙음)' : '비공허' }}</b></div>
      </div>
      <div class="pg-note">경계를 정하는 수는 KL/n 하나입니다. 1보다 훨씬 크면 kl의 역함수가 1로 포화합니다. KL을 0.4까지 줄여도 L̂이 0.9가 되면 경계는 그 위에 있습니다. 책의 두 번째 실패가 이 자리입니다. δ = 0.05입니다. 두 단추는 책의 n과 KL만 옮긴 것이고 L̂은 그대로 둡니다.</div>
    </div>
  </div>
</template>
