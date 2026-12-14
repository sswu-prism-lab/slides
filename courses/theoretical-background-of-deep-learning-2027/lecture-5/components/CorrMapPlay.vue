<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 무한 폭 tanh 망의 상관 사상 c → F(c) (책 7.4절, 43.3절). χ = F'(1), ξ = -1/log χ.
const sw = ref(1.12), sb = ref(0.05), c0 = ref(0.6)
const M = 61, Z = Array.from({ length: M }, (_, i) => -6 + 12 * i / (M - 1))
const W = (() => { const w = Z.map(z => Math.exp(-z * z / 2)), s = w.reduce((a, v) => a + v, 0); return w.map(v => v / s) })()
const q = computed(() => { let v = 1; for (let k = 0; k < 400; k++) { let e = 0; const r = Math.sqrt(v); for (let i = 0; i < M; i++) { const t = Math.tanh(r * Z[i]); e += W[i] * t * t } v = sw.value ** 2 * e + sb.value ** 2 } return v })
const chi = computed(() => { let e = 0; const r = Math.sqrt(q.value); for (let i = 0; i < M; i++) { const t = Math.tanh(r * Z[i]); e += W[i] * (1 - t * t) ** 2 } return sw.value ** 2 * e })
function Fc(c) { const r = Math.sqrt(q.value), s = Math.sqrt(Math.max(1 - c * c, 0)); let e = 0; for (let i = 0; i < M; i++) { const ta = Math.tanh(r * Z[i]); let inner = 0; for (let j = 0; j < M; j++) inner += W[j] * Math.tanh(r * (c * Z[i] + s * Z[j])); e += W[i] * ta * inner } return Math.min(1, (sw.value ** 2 * e + sb.value ** 2) / q.value) }
const sx = lin(0, 1, 34, 430), sy = lin(0, 1, 276, 10)
const pts = computed(() => Array.from({ length: 41 }, (_, i) => [i / 40, Fc(i / 40)]))
const curve = computed(() => pts.value.map((p, i) => (i ? 'L' : 'M') + sx(p[0]).toFixed(1) + ' ' + sy(p[1]).toFixed(1)).join(' '))
const traj = computed(() => { const out = [c0.value]; for (let l = 0; l < 30; l++) out.push(Fc(out[out.length - 1])); return out })
const cob = computed(() => { let s = `M${sx(traj.value[0])} ${sy(0)}`; for (let l = 0; l < 12; l++) { const a = traj.value[l], b = traj.value[l + 1]; s += ` L${sx(a).toFixed(1)} ${sy(b).toFixed(1)} L${sx(b).toFixed(1)} ${sy(b).toFixed(1)}` } return s })
const phase = computed(() => (Math.abs(chi.value - 1) < 0.01 ? '가장자리 (χ ≈ 1)' : chi.value < 1 ? '질서 상 (χ < 1)' : '혼돈 상 (χ > 1)'))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 10 V276 H430" />
      <path :d="`M${sx(0)} ${sy(0)} L${sx(1)} ${sy(1)}`" stroke="#9aa0a6" stroke-width="1.2" stroke-dasharray="5 4" />
      <path :d="curve" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <path :d="cob" fill="none" stroke="#c2410c" stroke-width="1.2" />
      <text class="pg-tick" x="426" y="290" text-anchor="end">c (층 l)</text>
      <text class="pg-tick" x="40" y="20">F(c) (층 l + 1)</text>
      <text class="pg-tick" x="30" y="280" text-anchor="end">0</text><text class="pg-tick" x="430" y="290" text-anchor="middle"></text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>가중치 표준편차 σ_w</span><b>{{ sw.toFixed(2) }}</b></label><input type="range" min="0.5" max="3" step="0.01" v-model.number="sw" /></div>
      <div class="pg-row"><label><span>편향 표준편차 σ_b</span><b>{{ sb.toFixed(2) }}</b></label><input type="range" min="0" max="1" step="0.01" v-model.number="sb" /></div>
      <div class="pg-row"><label><span>두 입력의 처음 상관 c⁰</span><b>{{ c0.toFixed(2) }}</b></label><input type="range" min="0" max="0.99" step="0.01" v-model.number="c0" /></div>
      <div class="pg-out">
        <div><span>길이 고정점 q*</span><b>{{ q.toFixed(3) }}</b></div>
        <div><span>χ = F′(1)</span><b>{{ chi.toFixed(3) }}</b></div>
        <div><span>log χ (리아푸노프 지수)</span><b>{{ Math.log(chi).toFixed(3) }}</b></div>
        <div><span>상관 길이 ξ = −1/log χ</span><b>{{ chi < 1 ? (-1 / Math.log(chi)).toFixed(1) : '—' }}</b></div>
        <div><span>30층 뒤의 상관</span><b>{{ traj[30].toFixed(3) }}</b></div>
        <div><span>상</span><b>{{ phase }}</b></div>
      </div>
      <div class="pg-note">주황색 선이 층을 따라가는 상관의 궤적입니다. 질서 상에서는 1로, 혼돈 상에서는 1보다 작은 고정점으로 갑니다. χ = 1 근처에서만 처음 상관이 오래 남습니다.</div>
    </div>
  </div>
</template>
