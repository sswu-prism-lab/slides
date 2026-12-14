<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 정지 분포 p_l = h_l prod_{j<l}(1 - h_j) (책 식 17.3), 기대 계산량 (식 17.4), 배치의 최댓값 (17.5.6항). 4층, h_4 = 1.
const h1 = ref(0.3), h2 = ref(0.5), h3 = ref(0.8), lb = ref(0), L = 4
const B = computed(() => Math.round(2 ** lb.value))
const st = computed(() => {
  const h = [h1.value, h2.value, h3.value, 1], T = [1]; for (let l = 0; l < L - 1; l++) T.push(T[l] * (1 - h[l]))
  const p = h.map((v, l) => v * T[l]), EC = T.reduce((s, v) => s + v, 0), E2 = p.reduce((s, v, l) => s + (l + 1) ** 2 * v, 0)
  let F = 0, EM = L; for (let l = 0; l < L - 1; l++) { F += p[l]; EM -= F ** B.value }
  return { T, p, EC, sd: Math.sqrt(Math.max(0, E2 - EC * EC)), EM }
})
const bx = lin(0, L, 60, 420), sy = lin(0, 1, 258, 24)
const stair = computed(() => path(st.value.T.flatMap((v, l) => [[bx(l), sy(v)], [bx(l + 1), sy(v)]])))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M50 24 V258 H430" />
      <g v-for="l in L" :key="l">
        <rect :x="bx(l - 1) + 24" :y="sy(st.p[l - 1])" width="42" :height="258 - sy(st.p[l - 1])" fill="#5c60a8" />
        <text class="pg-tick" :x="bx(l - 1) + 45" y="272" text-anchor="middle">층 {{ l }}</text>
        <text class="pg-tick" :x="bx(l - 1) + 45" :y="sy(st.p[l - 1]) - 4" text-anchor="middle">{{ st.p[l - 1].toFixed(3) }}</text>
      </g>
      <path :d="stair" fill="none" stroke="#c2410c" stroke-width="2" />
      <path :d="`M${bx(st.EC - 0.5)} 258 V24`" stroke="#4ba08f" stroke-width="1.3" stroke-dasharray="5 4" />
      <path :d="`M${bx(st.EM - 0.5)} 258 V24`" stroke="#9aa0a6" stroke-width="1.3" stroke-dasharray="2 4" />
      <text v-for="v in [0, 0.5, 1]" :key="v" class="pg-tick" x="46" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="426" y="290" text-anchor="end" fill="#c2410c">주황 계단: 생존 확률 T</text>
      <text class="pg-tick" x="56" y="290" fill="#4ba08f">초록 선: 평균, 회색 선: 배치의 최댓값</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>정지 신호 h₁</span><b>{{ h1.toFixed(2) }}</b></label><input type="range" min="0" max="1" step="0.01" v-model.number="h1" /></div>
      <div class="pg-row"><label><span>정지 신호 h₂</span><b>{{ h2.toFixed(2) }}</b></label><input type="range" min="0" max="1" step="0.01" v-model.number="h2" /></div>
      <div class="pg-row"><label><span>정지 신호 h₃</span><b>{{ h3.toFixed(2) }}</b></label><input type="range" min="0" max="1" step="0.01" v-model.number="h3" /></div>
      <div class="pg-row"><label><span>배치 크기 B</span><b>{{ B }}</b></label><input type="range" min="0" max="7" step="1" v-model.number="lb" /></div>
      <div class="pg-out">
        <div><span>기대 계산량 (표준편차)</span><b>{{ st.EC.toFixed(2) }}층 ({{ st.sd.toFixed(2) }})</b></div>
        <div><span>평균 기준의 절감</span><b>{{ (100 * (1 - st.EC / L)).toFixed(1) }}%</b></div>
        <div><span>배치에서 가장 늦은 표본</span><b>{{ st.EM.toFixed(2) }}층</b></div>
        <div><span>배치 기준의 절감</span><b>{{ (100 * (1 - st.EM / L)).toFixed(1) }}%</b></div>
      </div>
      <div class="pg-note">처음 값은 예제 17.5.1입니다. 배치를 키우면 가장 늦게 멈추는 표본이 4층에 붙어 절감이 사라집니다. 같은 평균이라도 분산이 클수록 평균과 최댓값의 차가 벌어집니다.</div>
    </div>
  </div>
</template>
