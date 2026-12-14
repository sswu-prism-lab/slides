<script setup>
import { ref, computed } from 'vue'
import './pg.css'
// 퍼플렉시티의 희석 (책 54.1.7항): 길이 n 가운데 m 개 위치의 손실만 delta 오르면 전체 손실은 m delta / n 오른다.
// 답 위치의 정확도는 책의 식이 아니라 그림용 모형이다: 정답 로짓의 여유가 delta 만큼 줄어든다고 보고 sigmoid(여유 - delta).
const ln = ref(2), m = ref(2), delta = ref(2)
const n = computed(() => Math.round(10 ** ln.value)), mm = computed(() => Math.min(m.value, n.value))
const dL = computed(() => mm.value * delta.value / n.value)
const cells = computed(() => { const N = Math.min(n.value, 200); const k = Math.max(1, Math.round(mm.value * N / n.value)); return Array.from({ length: N }, (_, i) => i >= N - k) })
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <text class="pg-tick" x="20" y="24">시퀀스의 위치 (주황: 능력이 걸린 위치{{ n > 200 ? ', 200칸으로 줄여 그림' : '' }})</text>
      <rect v-for="(c, i) in cells" :key="i" :x="20 + (i % 25) * 16" :y="34 + Math.floor(i / 25) * 12" width="14" height="10" :style="{ fill: c ? '#c2410c' : '#9aa0a6', opacity: c ? 0.95 : 0.35 }" />
      <text class="pg-tick" x="20" y="158">퍼플렉시티의 배율 (로그 눈금)</text>
      <rect x="150" y="170" :width="Math.max(2, 260 * Math.min(1, dL / 6))" height="22" style="fill: #5c60a8; opacity: 0.85" />
      <text class="pg-tick" x="144" y="185" text-anchor="end">전체</text>
      <text class="pg-tick" :x="156 + 260 * Math.min(1, dL / 6)" y="185">{{ Math.exp(dL).toFixed(3) }}배</text>
      <rect x="150" y="204" :width="Math.max(2, 260 * Math.min(1, delta / 6))" height="22" style="fill: #c2410c; opacity: 0.85" />
      <text class="pg-tick" x="144" y="219" text-anchor="end">능력 위치만</text>
      <text class="pg-tick" :x="156 + 260 * Math.min(1, delta / 6)" y="219">{{ Math.exp(delta).toFixed(1) }}배</text>
      <path class="pg-axis" d="M150 236 H410" />
      <text v-for="v in [1, 7.4, 55, 403]" :key="v" class="pg-tick" :x="150 + 260 * Math.log(v) / 6" y="250" text-anchor="middle">{{ v }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>시퀀스 길이 n (로그 눈금)</span><b>{{ n }}</b></label><input type="range" min="1" max="4" step="0.01" v-model.number="ln" /></div>
      <div class="pg-row"><label><span>능력이 걸린 위치의 수 m</span><b>{{ mm }}</b></label><input type="range" min="1" max="20" step="1" v-model.number="m" /></div>
      <div class="pg-row"><label><span>그 위치의 손실 증가 δ (나트)</span><b>{{ delta.toFixed(1) }}</b></label><input type="range" min="0" max="6" step="0.1" v-model.number="delta" /></div>
      <div class="pg-out">
        <div><span>전체 손실의 증가 mδ/n</span><b>{{ dL.toFixed(4) }} 나트</b></div>
        <div><span>전체 퍼플렉시티</span><b>+{{ (100 * (Math.exp(dL) - 1)).toFixed(1) }}%</b></div>
        <div><span>능력 위치의 퍼플렉시티</span><b>{{ Math.exp(delta).toFixed(1) }}배</b></div>
      </div>
      <div class="pg-note">처음 값에서 능력 위치의 퍼플렉시티는 7.4배인데 전체는 4.1% 오릅니다. 시퀀스를 길게 할수록 전체 지표는 더 둔감해집니다. 책의 실습에서는 전체 +11%일 때 답 정확도가 1.000에서 0.883이었고, 2비트에서 답 위치의 퍼플렉시티가 47배였습니다.</div>
    </div>
  </div>
</template>
