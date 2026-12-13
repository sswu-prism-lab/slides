<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 1차원 이징의 소거 변환 tanh K' = (tanh K)^2 (책 정리 45.5.1). 상관 길이 ξ = -1/log tanh K 는 한 번에 절반이 된다.
const K0 = ref(2), steps = 8
const step = K => Math.atanh(Math.tanh(K) ** 2)
const flow = computed(() => { const out = [K0.value]; for (let i = 0; i < steps; i++) out.push(step(out[out.length - 1])); return out })
const xi = K => -1 / Math.log(Math.tanh(K))
const sx = lin(0, 3, 34, 430), sy = lin(0, 3, 276, 10)
const curve = computed(() => { let s = ''; for (let i = 0; i <= 150; i++) { const K = 3 * i / 150; s += (i ? 'L' : 'M') + sx(K).toFixed(1) + ' ' + sy(step(K)).toFixed(1) + ' ' } return s })
const cob = computed(() => { let s = `M${sx(flow.value[0])} ${sy(0)}`; for (let i = 0; i < steps; i++) { const a = flow.value[i], b = flow.value[i + 1]; s += ` L${sx(a).toFixed(1)} ${sy(b).toFixed(1)} L${sx(b).toFixed(1)} ${sy(b).toFixed(1)}` } return s })
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 10 V276 H430" />
      <path :d="`M${sx(0)} ${sy(0)} L${sx(3)} ${sy(3)}`" stroke="#9aa0a6" stroke-width="1.2" stroke-dasharray="5 4" />
      <path :d="curve" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <path :d="cob" fill="none" stroke="#c2410c" stroke-width="1.3" />
      <circle :cx="sx(0)" :cy="sy(0)" r="5" fill="#4ba08f" />
      <text class="pg-tick" x="428" y="292" text-anchor="end">K</text><text class="pg-tick" x="40" y="20">K′ = R(K)</text>
      <text class="pg-tick" x="46" y="268">안정한 고정점 K* = 0</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>처음 결합 상수 K₀ = J / T</span><b>{{ K0.toFixed(2) }}</b></label><input type="range" min="0.1" max="3" step="0.01" v-model.number="K0" /></div>
      <div class="pg-out">
        <div v-for="i in [0, 1, 2, 3, 4, 5]" :key="i"><span>{{ i }}번 소거: K, ξ</span><b>{{ flow[i].toFixed(4) }}, {{ xi(flow[i]).toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">곡선이 언제나 대각선 아래에 있으므로 유한한 K는 모두 K = 0으로 흐릅니다. 유한 온도에 고정점이 없다는 것이 1차원에 상전이가 없다는 뜻입니다. ξ는 소거 한 번에 정확히 절반이 됩니다.</div>
    </div>
  </div>
</template>
