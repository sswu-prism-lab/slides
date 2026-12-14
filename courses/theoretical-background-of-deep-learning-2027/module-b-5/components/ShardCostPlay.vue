<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 분할 재학습의 기대 비용 (책 명제 39.4.2): 즉시 처리 Q/C, 묶음 처리 1 - (1 - 1/C)^Q. 전체 재학습 한 번이 1.
const C = ref(32), lq = ref(1)
const Q = computed(() => Math.round(10 ** lq.value))
const now = q => q / C.value, batch = q => 1 - (1 - 1 / C.value) ** q
const sx = lin(0, 3, 44, 426), sy = lin(0, 2, 276, 14)
const curve = g => { let s = ''; for (let i = 0; i <= 180; i++) { const x = 3 * i / 180; s += (i ? 'L' : 'M') + sx(x).toFixed(1) + ' ' + Math.max(sy(g(10 ** x)), 14).toFixed(1) + ' ' } return s }
const cn = computed(() => curve(now)), cb = computed(() => curve(batch))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M44 14 V276 H426" />
      <path :d="`M44 ${sy(1)} H426`" stroke="#9aa0a6" stroke-width="1.2" stroke-dasharray="5 4" />
      <path :d="cn" fill="none" stroke="#c2410c" stroke-width="2.2" />
      <path :d="cb" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <path :d="`M${sx(lq)} 14 V276`" stroke="#4ba08f" stroke-width="1" stroke-dasharray="4 3" />
      <circle :cx="sx(lq)" :cy="Math.max(sy(now(Q)), 14)" r="5" fill="#c2410c" /><circle :cx="sx(lq)" :cy="sy(batch(Q))" r="5" fill="#5c60a8" />
      <text v-for="k in [0, 1, 2, 3]" :key="k" class="pg-tick" :x="sx(k)" y="290" text-anchor="middle">{{ 10 ** k }}</text>
      <text v-for="v in [0.5, 1, 1.5, 2]" :key="v" class="pg-tick" x="40" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="424" y="268" text-anchor="end">삭제 요청 수 Q (로그 눈금)</text>
      <text class="pg-tick" x="52" y="24" fill="#c2410c">즉시 처리 Q / C</text>
      <text class="pg-tick" x="52" y="40" fill="#5c60a8">묶음 처리 1 − (1 − 1/C)^Q</text>
      <text class="pg-tick" x="52" :y="sy(1) - 5" fill="#9aa0a6">전체 재학습 한 번</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>조각의 수 C</span><b>{{ C }}</b></label><input type="range" min="2" max="128" step="1" v-model.number="C" /></div>
      <div class="pg-row"><label><span>삭제 요청 수 Q</span><b>{{ Q }}</b></label><input type="range" min="0" max="3" step="0.01" v-model.number="lq" /></div>
      <div class="pg-out">
        <div><span>즉시 처리의 비용</span><b>{{ now(Q).toFixed(3) }}</b></div>
        <div><span>묶음 처리의 비용</span><b>{{ batch(Q).toFixed(3) }}</b></div>
        <div><span>Q / C</span><b>{{ (Q / C).toFixed(2) }}</b></div>
        <div><span>묶음 비용이 0.5가 되는 Q</span><b>{{ (Math.log(0.5) / Math.log(1 - 1 / C)).toFixed(1) }}</b></div>
      </div>
      <div class="pg-note">즉시 처리는 Q가 C를 넘으면 전체 재학습보다 비쌉니다. 묶음 처리는 1을 넘지 않지만 Q가 C쯤 되면 1에 붙습니다. 조각을 늘리면 두 곡선이 오른쪽으로 가는 대신, 책의 실습처럼 투표 정확도가 꼬리에서 먼저 떨어집니다.</div>
    </div>
  </div>
</template>
