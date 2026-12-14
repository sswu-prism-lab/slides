<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// EWC의 1차원 모형 (책 24.4.4항): l_A = a/2 (theta - mu)^2, l_B = b/2 (theta - nu)^2, 최소점 theta* = (b nu + lam a mu) / (b + lam a).
const MU = -1, NU = 1, ll = ref(0), a = ref(1), b = ref(1)
const lam = computed(() => 10 ** ll.value)
const star = computed(() => (b.value * NU + lam.value * a.value * MU) / (b.value + lam.value * a.value))
const lA = t => a.value / 2 * (t - MU) ** 2, lB = t => b.value / 2 * (t - NU) ** 2
const sx = lin(-2.2, 2.2, 44, 428), sy = lin(0, 6, 268, 20)
const cur = f => path(Array.from({ length: 221 }, (_, i) => { const t = -2.2 + 4.4 * i / 220; return [sx(t), sy(Math.min(6, f(t)))] }))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 20 V268 H428" />
      <path :d="cur(lA)" fill="none" stroke="#4ba08f" stroke-width="1.6" />
      <path :d="cur(lB)" fill="none" stroke="#c2410c" stroke-width="1.6" />
      <path :d="cur(t => lB(t) + lam * lA(t))" fill="none" stroke="#5c60a8" stroke-width="2.4" />
      <path :d="`M${sx(star)} 268 V20`" stroke="#5c60a8" stroke-width="1.2" stroke-dasharray="5 4" />
      <circle :cx="sx(star)" :cy="sy(Math.min(6, lB(star) + lam * lA(star)))" r="6" fill="#5c60a8" />
      <text class="pg-tick" :x="sx(MU)" y="284" text-anchor="middle" fill="#4ba08f">μ (옛 과제의 해)</text>
      <text class="pg-tick" :x="sx(NU)" y="284" text-anchor="middle" fill="#c2410c">ν (새 과제의 해)</text>
      <text class="pg-tick" x="426" y="32" text-anchor="end" fill="#4ba08f">초록: 옛 과제의 손실</text>
      <text class="pg-tick" x="426" y="48" text-anchor="end" fill="#c2410c">주황: 새 과제의 손실</text>
      <text class="pg-tick" x="426" y="64" text-anchor="end" fill="#5c60a8">파랑: 새 과제 + λ × 옛 과제의 벌점</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>벌점의 세기 λ (로그 눈금)</span><b>{{ lam.toFixed(2) }}</b></label><input type="range" min="-2" max="2" step="0.02" v-model.number="ll" /></div>
      <div class="pg-row"><label><span>옛 과제의 곡률 a (피셔)</span><b>{{ a.toFixed(2) }}</b></label><input type="range" min="0.1" max="5" step="0.05" v-model.number="a" /></div>
      <div class="pg-row"><label><span>새 과제의 곡률 b</span><b>{{ b.toFixed(2) }}</b></label><input type="range" min="0.1" max="5" step="0.05" v-model.number="b" /></div>
      <div class="pg-out">
        <div><span>최소점 θ*</span><b>{{ star.toFixed(3) }}</b></div>
        <div><span>λ a / b</span><b>{{ (lam * a / b).toFixed(2) }}</b></div>
        <div><span>옛 과제의 손실 (안정성)</span><b>{{ lA(star).toFixed(3) }}</b></div>
        <div><span>새 과제의 손실 (가소성)</span><b>{{ lB(star).toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">λ a / b 하나가 해의 위치를 정합니다. 크면 옛 과제의 해에 붙어 새 과제를 못 배우고, 작으면 새 과제의 해로 가서 옛 과제를 잊습니다. 옛 과제의 곡률이 큰 파라미터일수록 같은 λ에서 덜 움직입니다. 두 손실을 동시에 0으로 만드는 λ는 없습니다.</div>
    </div>
  </div>
</template>
