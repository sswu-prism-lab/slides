<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng, normal, lin } from './pgutil.js'
// 표본 공분산 S = XᵀX/n 의 고윳값과 마르첸코–파스투르 분포 (책 44.1절). 모집단 스파이크 s 를 심을 수 있다.
const P = 60
const lam = ref(0.5), s = ref(0), seed = ref(1)
function eigSym(A, n) { // 야코비 회전
  for (let sweep = 0; sweep < 12; sweep++) { let off = 0; for (let p = 0; p < n; p++) for (let q = p + 1; q < n; q++) off += A[p * n + q] ** 2; if (off < 1e-18) break
    for (let p = 0; p < n; p++) for (let q = p + 1; q < n; q++) { const apq = A[p * n + q]; if (Math.abs(apq) < 1e-14) continue; const th = (A[q * n + q] - A[p * n + p]) / (2 * apq), t = Math.sign(th || 1) / (Math.abs(th) + Math.sqrt(th * th + 1)), c = 1 / Math.sqrt(t * t + 1), sn = t * c
      for (let k = 0; k < n; k++) { const akp = A[k * n + p], akq = A[k * n + q]; A[k * n + p] = c * akp - sn * akq; A[k * n + q] = sn * akp + c * akq }
      for (let k = 0; k < n; k++) { const apk = A[p * n + k], aqk = A[q * n + k]; A[p * n + k] = c * apk - sn * aqk; A[q * n + k] = sn * apk + c * aqk } } }
  return Array.from({ length: n }, (_, i) => A[i * n + i]).sort((a, b) => a - b)
}
const n = computed(() => Math.round(P / lam.value))
const ev = computed(() => { const r = rng(seed.value * 104729), S = new Float64Array(P * P), row = new Float64Array(P), g = Math.sqrt(1 + s.value); for (let i = 0; i < n.value; i++) { for (let j = 0; j < P; j++) row[j] = normal(r); row[0] *= g; for (let a = 0; a < P; a++) { const ra = row[a]; for (let b = a; b < P; b++) S[a * P + b] += ra * row[b] } } for (let a = 0; a < P; a++) for (let b = a; b < P; b++) { S[a * P + b] /= n.value; S[b * P + a] = S[a * P + b] } return eigSym(S, P) })
const lp = computed(() => (1 + Math.sqrt(lam.value)) ** 2), lm = computed(() => (1 - Math.sqrt(lam.value)) ** 2)
const pred = computed(() => (s.value > Math.sqrt(lam.value) ? (1 + s.value) * (1 + lam.value / s.value) : lp.value))
const XM = computed(() => Math.max(4.5, pred.value * 1.15, ev.value[P - 1] * 1.05))
const sx = computed(() => lin(0, XM.value, 34, 430)), sy = lin(0, 1.6, 262, 16)
const bins = computed(() => { const B = 36, w = XM.value / B, h = new Array(B).fill(0); for (const e of ev.value) h[Math.min(B - 1, Math.max(0, Math.floor(e / w)))]++; return h.map((c, i) => ({ x: i * w, w, d: c / (P * w) })) })
const mp = computed(() => { let d = ''; for (let i = 0; i <= 200; i++) { const x = lm.value + (lp.value - lm.value) * i / 200, v = Math.sqrt(Math.max((lp.value - x) * (x - lm.value), 0)) / (2 * Math.PI * lam.value * Math.max(x, 1e-6)); d += (i ? 'L' : 'M') + sx.value(x).toFixed(1) + ' ' + sy(Math.min(v, 1.6)).toFixed(1) + ' ' } return d })
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 16 V262 H430" />
      <rect v-for="(b, i) in bins" :key="i" :x="sx(b.x)" :y="sy(Math.min(b.d, 1.6))" :width="Math.max(0, sx(b.x + b.w) - sx(b.x) - 1)" :height="262 - sy(Math.min(b.d, 1.6))" fill="#5c60a8" fill-opacity="0.45" />
      <path :d="mp" fill="none" stroke="#c2410c" stroke-width="2" />
      <path :d="`M${sx(lp)} 262 V40`" stroke="#c2410c" stroke-dasharray="4 4" stroke-width="1" />
      <text class="pg-tick" :x="sx(lp)" y="34" text-anchor="middle">λ₊</text>
      <path v-if="s > Math.sqrt(lam)" :d="`M${sx(pred)} 262 V70`" stroke="#4ba08f" stroke-dasharray="4 4" stroke-width="1.2" />
      <text v-if="s > Math.sqrt(lam)" class="pg-tick" :x="sx(pred)" y="64" text-anchor="middle">예측 위치</text>
      <text class="pg-tick" x="34" y="278" text-anchor="middle">0</text><text class="pg-tick" x="430" y="278" text-anchor="end">{{ XM.toFixed(1) }}</text>
      <text class="pg-tick" x="232" y="292" text-anchor="middle">S의 고윳값</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>종횡비 λ = p / n (p = {{ P }})</span><b>{{ lam.toFixed(2) }} (n = {{ n }})</b></label><input type="range" min="0.05" max="1" step="0.01" v-model.number="lam" /></div>
      <div class="pg-row"><label><span>모집단 스파이크 세기 s</span><b>{{ s.toFixed(2) }}</b></label><input type="range" min="0" max="3" step="0.05" v-model.number="s" /></div>
      <div class="pg-btns"><button class="ghost" @click="seed++">다시 뽑기</button></div>
      <div class="pg-out">
        <div><span>벌크 끝 λ₋, λ₊</span><b>{{ lm.toFixed(3) }}, {{ lp.toFixed(3) }}</b></div>
        <div><span>검출 문턱 √λ</span><b>{{ Math.sqrt(lam).toFixed(3) }}</b></div>
        <div><span>최대 고윳값 (측정)</span><b>{{ ev[P - 1].toFixed(3) }}</b></div>
        <div><span>최대 고윳값 (식 44.6)</span><b>{{ pred.toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">주황색 곡선이 MP 밀도(σ² = 1)입니다. s가 √λ를 넘어야 최대 고윳값이 벌크에서 떨어져 나옵니다. p = {{ P }}로 작아서 가장자리가 λ₊ 주위에서 흔들립니다.</div>
    </div>
  </div>
</template>
