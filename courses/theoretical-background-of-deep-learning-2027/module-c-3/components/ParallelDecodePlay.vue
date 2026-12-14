<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 열린 이징 사슬 p(x) ∝ exp(J Σ x_i x_{i+1})을 세 방식으로 뽑을 때 참 분포와의 KL.
// 한 걸음(모두 독립): (L-1) I1. 두 걸음(짝수 자리 독립, 홀수 자리는 정확히): (L/2 - 1) I2. L걸음: 0.
const J = ref(0.5), L = ref(8)
const hb = p => (p <= 0 || p >= 1) ? 0 : -p * Math.log(p) - (1 - p) * Math.log(1 - p)
const I1 = j => Math.LN2 - hb((1 + Math.tanh(j)) / 2), I2 = j => Math.LN2 - hb((1 + Math.tanh(j) ** 2) / 2)
const one = j => (L.value - 1) * I1(j), two = j => (L.value / 2 - 1) * I2(j)
const sx = lin(0, 2, 44, 426), sy = computed(() => lin(0, (L.value - 1) * Math.LN2, 276, 14))
const curve = f => { let o = ''; for (let i = 0; i <= 160; i++) { const j = 2 * i / 160; o += (i ? 'L' : 'M') + sx(j).toFixed(1) + ' ' + sy.value(f(j)).toFixed(1) + ' ' } return o }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 14 V276 H426" />
      <path :d="curve(one)" fill="none" stroke="#c2410c" stroke-width="2.2" />
      <path :d="curve(two)" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <path d="M44 276 H426" stroke="#4ba08f" stroke-width="2.2" />
      <path :d="`M${sx(J)} 14 V276`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 3" />
      <circle :cx="sx(J)" :cy="sy(one(J))" r="5" fill="#c2410c" /><circle :cx="sx(J)" :cy="sy(two(J))" r="5" fill="#5c60a8" />
      <text v-for="v in [0, 0.5, 1, 1.5, 2]" :key="v" class="pg-tick" :x="sx(v)" y="290" text-anchor="middle">{{ v }}</text>
      <text class="pg-tick" x="424" y="268" text-anchor="end">이웃 토큰 사이의 결합 J</text>
      <text class="pg-tick" x="52" y="24" fill="#c2410c">한 걸음: 모든 토큰을 독립으로</text>
      <text class="pg-tick" x="52" y="40" fill="#5c60a8">두 걸음: 짝수 자리 먼저, 홀수 자리 나중</text>
      <text class="pg-tick" x="52" y="56" fill="#4ba08f">L걸음: 한 번에 하나씩 (KL = 0)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>결합 J</span><b>{{ J.toFixed(2) }}</b></label><input type="range" min="0" max="2" step="0.01" v-model.number="J" /></div>
      <div class="pg-row"><label><span>수열의 길이 L</span><b>{{ L }}</b></label><input type="range" min="4" max="32" step="2" v-model.number="L" /></div>
      <div class="pg-out">
        <div><span>KL, 한 걸음 (신경망 호출 1회)</span><b>{{ one(J).toFixed(4) }}</b></div>
        <div><span>KL, 두 걸음 (호출 2회)</span><b>{{ two(J).toFixed(4) }}</b></div>
        <div><span>KL, L걸음 (호출 {{ L }}회)</span><b>0.0000</b></div>
        <div><span>이웃 사이의 상호정보</span><b>{{ I1(J).toFixed(4) }}</b></div>
        <div><span>한 칸 건너의 상호정보</span><b>{{ I2(J).toFixed(4) }}</b></div>
      </div>
      <div class="pg-note">모델이 조건부를 정확히 안다고 가정한 계산입니다. 남는 KL은 함께 뽑힌 토큰들 사이의 총 상관입니다. J = 0이면 병렬화가 공짜이고, J가 클수록 비쌉니다. 서로 먼 자리를 함께 뽑으면 값이 줄어듭니다.</div>
    </div>
  </div>
</template>
