<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 사인 층의 분산 재귀 q -> (nV / 2)(1 - exp(-2 q)) (책 식 16.2)와 거미줄 그림.
const nV = ref(2), q0 = ref(0.15), depth = 8
const F = q => nV.value / 2 * (1 - Math.exp(-2 * q))
const qmax = computed(() => Math.max(1.6, nV.value / 2 * 1.15, q0.value * 1.1))
const sx = computed(() => lin(0, qmax.value, 44, 428)), sy = computed(() => lin(0, qmax.value, 272, 16))
const curve = computed(() => path(Array.from({ length: 201 }, (_, i) => { const q = qmax.value * i / 200; return [sx.value(q), sy.value(F(q))] })))
const seq = computed(() => { const s = [q0.value]; for (let l = 0; l < depth; l++) s.push(F(s[l])); return s })
const web = computed(() => { const p = [[sx.value(q0.value), sy.value(0)]]; for (let l = 0; l < depth; l++) { p.push([sx.value(seq.value[l]), sy.value(seq.value[l + 1])]); p.push([sx.value(seq.value[l + 1]), sy.value(seq.value[l + 1])]) } return path(p) })
const fix = computed(() => { let q = 1; for (let i = 0; i < 4000; i++) q = F(q); return q })
const slope = computed(() => nV.value * Math.exp(-2 * fix.value))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 16 V272 H428" />
      <path :d="`M${sx(0)} ${sy(0)} L${sx(qmax)} ${sy(qmax)}`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <path :d="curve" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <path :d="web" fill="none" stroke="#c2410c" stroke-width="1.3" />
      <circle v-if="fix > 1e-3" :cx="sx(fix)" :cy="sy(fix)" r="5" fill="#4ba08f" />
      <circle :cx="sx(q0)" :cy="sy(0)" r="4" fill="#c2410c" />
      <text class="pg-tick" x="426" y="288" text-anchor="end">층에 들어오는 분산 q_in</text>
      <text class="pg-tick" x="50" y="26">층을 나가는 분산 q_out</text>
      <text class="pg-tick" :x="sx(qmax)" y="288" text-anchor="end" dy="-18">{{ qmax.toFixed(1) }}</text>
      <text class="pg-tick" x="40" y="276" text-anchor="end">0</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>팬인 × 가중치 분산 nV</span><b>{{ nV.toFixed(2) }}</b></label><input type="range" min="0.5" max="6" step="0.05" v-model.number="nV" /></div>
      <div class="pg-row"><label><span>첫 분산 q₀</span><b>{{ q0.toFixed(2) }}</b></label><input type="range" min="0.02" max="3" step="0.01" v-model.number="q0" /></div>
      <div class="pg-out">
        <div><span>고정점 q*</span><b>{{ fix > 1e-3 ? fix.toFixed(3) : '0 (신호가 줄어듭니다)' }}</b></div>
        <div><span>고정점의 기울기 nV e^(−2q*)</span><b>{{ slope.toFixed(3) }}</b></div>
        <div><span>8층 뒤의 분산</span><b>{{ seq[depth].toFixed(3) }}</b></div>
        <div><span>초기화 배율 c = √(nV / 2)</span><b>{{ Math.sqrt(nV / 2).toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">곡선과 대각선이 만나는 초록 점이 고정점이고, 주황 계단이 층을 지나는 분산입니다. nV = 2이면 고정점이 0.797입니다. nV가 1 이하이면 0만 고정점이라 분산이 느리게 줄어듭니다. nV를 키우면 고정점이 nV / 2에 붙고 사인이 여러 주기에 걸칩니다.</div>
    </div>
  </div>
</template>
