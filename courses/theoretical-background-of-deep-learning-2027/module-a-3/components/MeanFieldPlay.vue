<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 평균장 자기무모순 방정식 m = tanh((m + h)/T), Jz = 1 (책 43.2절). 교점이 해이고 기울기가 안정성을 정한다.
const T = ref(0.6), h = ref(0)
const sx = lin(-1.2, 1.2, 34, 430), sy = lin(-1.2, 1.2, 276, 10)
const F = m => Math.tanh((m + h.value) / T.value)
const curve = computed(() => { let s = ''; for (let i = 0; i <= 240; i++) { const m = -1.2 + 2.4 * i / 240; s += (i ? 'L' : 'M') + sx(m).toFixed(1) + ' ' + sy(F(m)).toFixed(1) + ' ' } return s })
const roots = computed(() => {
  const out = [], g = m => F(m) - m, n = 4800
  let a = -1.2, ga = g(a)
  for (let i = 1; i <= n; i++) { const b = -1.2 + 2.4 * i / n, gb = g(b); if (ga === 0 || ga * gb < 0) { let lo = a, hi = b; for (let k = 0; k < 50; k++) { const mid = (lo + hi) / 2; if (g(lo) * g(mid) <= 0) hi = mid; else lo = mid } const m = (lo + hi) / 2, slope = (1 - F(m) ** 2) / T.value; if (!out.length || Math.abs(out[out.length - 1].m - m) > 1e-3) out.push({ m, stable: slope < 1 }) } a = b; ga = gb }
  return out
})
const hc = computed(() => { if (T.value >= 1) return 0; const ms = Math.sqrt(1 - T.value); return Math.abs(T.value * Math.atanh(ms) - ms) })
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 143 H430 M232 10 V276" />
      <path :d="`M${sx(-1.2)} ${sy(-1.2)} L${sx(1.2)} ${sy(1.2)}`" stroke="#9aa0a6" stroke-width="1.2" stroke-dasharray="5 4" />
      <path :d="curve" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <circle v-for="(r, i) in roots" :key="i" :cx="sx(r.m)" :cy="sy(r.m)" r="5" :fill="r.stable ? '#4ba08f' : '#fff'" :stroke="r.stable ? '#4ba08f' : '#c2410c'" stroke-width="2" />
      <text class="pg-tick" x="426" y="138" text-anchor="end">m</text>
      <text class="pg-tick" x="238" y="20">tanh((m + h)/T)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>온도 T (T_c = Jz = 1)</span><b>{{ T.toFixed(2) }}</b></label>
        <input type="range" min="0.3" max="1.8" step="0.01" v-model.number="T" />
      </div>
      <div class="pg-row">
        <label><span>외부장 h</span><b>{{ h.toFixed(2) }}</b></label>
        <input type="range" min="-0.5" max="0.5" step="0.01" v-model.number="h" />
      </div>
      <div class="pg-out">
        <div><span>해의 개수</span><b>{{ roots.length }}</b></div>
        <div><span>해 m</span><b>{{ roots.map(r => r.m.toFixed(3)).join(', ') }}</b></div>
        <div><span>원점 기울기 F′(0) (h = 0)</span><b>{{ (1 / T).toFixed(2) }}</b></div>
        <div><span>해가 사라지는 장 |h_c|</span><b>{{ hc.toFixed(3) }}</b></div>
      </div>
      <div class="pg-legend"><span><i style="border-color:#4ba08f"></i>안정한 해 (기울기 &lt; 1)</span><span><i style="border-color:#c2410c"></i>불안정한 해</span></div>
      <div class="pg-note">h = 0에서 T를 1 아래로 내리면 해가 하나에서 셋으로 갈라집니다(갈퀴 분기). T &lt; 1에서 h를 키우면 두 해가 만나 사라집니다(안장–마디 분기).</div>
    </div>
  </div>
</template>
