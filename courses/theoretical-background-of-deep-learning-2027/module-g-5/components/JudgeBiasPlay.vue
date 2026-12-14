<script setup>
import { ref, computed } from 'vue'
import './pg.css'
// 심판의 편향이 로짓 위에서 더해지는 모형 (책 56.4.2항, 명제 56.4.1). 항목의 품질 차 z ~ N(mu, 1), 심판이 A 를 고를 확률 sigma(z + 편향들).
// 통제: 순서 무작위화 = 위치 항의 부호를 반반으로, 길이 통제 = 길이 항 제거, 다른 계열 심판 = 자기 계열 항 제거. 책의 표 56.12 의 수치를 재현하는 모형은 아니다.
const mu = -1.2, pos = ref(0.6), len = ref(0.5), self = ref(1.4)
const cOrder = ref(false), cLen = ref(false), cJudge = ref(false)
const sig = z => 1 / (1 + Math.exp(-z))
const avg = shift => { let s = 0, w = 0; for (let k = -40; k <= 40; k++) { const t = k / 10, g = Math.exp(-t * t / 2); s += g * sig(mu + t + shift); w += g } return s / w }
const rate = (o, l, j) => { const base = (l ? 0 : len.value) + (j ? 0 : self.value); return o ? (avg(base + pos.value) + avg(base - pos.value)) / 2 : avg(base + pos.value) }
const truth = avg(0) > 0 ? (() => { let s = 0, w = 0; for (let k = -40; k <= 40; k++) { const t = k / 10, g = Math.exp(-t * t / 2); s += g * (mu + t > 0 ? 1 : 0); w += g } return s / w })() : 0
const rows = computed(() => [['그대로', rate(false, false, false)], ['+ 순서 무작위화', rate(true, false, false)], ['+ 길이 통제', rate(true, true, false)], ['+ 다른 계열 심판', rate(true, true, true)]])
const cur = computed(() => rate(cOrder.value, cLen.value, cJudge.value))
const x = v => 150 + 270 * v
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M150 24 V250 H420" />
      <path :d="`M${x(0.5)} 24 V250`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <path :d="`M${x(truth)} 24 V250`" stroke="#4ba08f" stroke-width="1.5" />
      <g v-for="(r, i) in rows" :key="r[0]">
        <rect x="150" :y="36 + i * 42" :width="x(r[1]) - 150" height="20" :style="{ fill: r[1] > 0.5 ? '#c2410c' : '#5c60a8', opacity: 0.8 }" />
        <text class="pg-tick" x="144" :y="50 + i * 42" text-anchor="end">{{ r[0] }}</text>
        <text class="pg-tick" :x="x(r[1]) + 4" :y="50 + i * 42">{{ r[1].toFixed(3) }}</text>
      </g>
      <rect x="150" y="212" :width="x(cur) - 150" height="24" :style="{ fill: cur > 0.5 ? '#c2410c' : '#5c60a8', opacity: 0.95 }" />
      <text class="pg-tick" x="144" y="228" text-anchor="end" style="font-weight: 700">고른 통제</text>
      <text class="pg-tick" :x="x(cur) + 4" y="228" style="font-weight: 700">{{ cur.toFixed(3) }}</text>
      <text v-for="v in [0, 0.25, 0.5, 0.75, 1]" :key="v" class="pg-tick" :x="x(v)" y="264" text-anchor="middle">{{ v }}</text>
      <text class="pg-tick" x="420" y="280" text-anchor="end">심판이 보고하는 A의 승률 (초록 선: 참 승률 {{ truth.toFixed(3) }})</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>위치 편향 (로짓)</span><b>{{ pos.toFixed(2) }}</b></label><input type="range" min="0" max="1.6" step="0.05" v-model.number="pos" /></div>
      <div class="pg-row"><label><span>길이 편향 (로짓)</span><b>{{ len.toFixed(2) }}</b></label><input type="range" min="0" max="1.6" step="0.05" v-model.number="len" /></div>
      <div class="pg-row"><label><span>자기 계열 선호 (로짓)</span><b>{{ self.toFixed(2) }}</b></label><input type="range" min="0" max="2" step="0.05" v-model.number="self" /></div>
      <div class="pg-btns">
        <button :class="{ ghost: !cOrder }" @click="cOrder = !cOrder">순서 무작위화</button>
        <button :class="{ ghost: !cLen }" @click="cLen = !cLen">길이 통제</button>
        <button :class="{ ghost: !cJudge }" @click="cJudge = !cJudge">다른 계열 심판</button>
      </div>
      <div class="pg-out">
        <div><span>고른 통제에서의 결론</span><b>{{ cur > 0.5 ? 'A가 낫다 (참과 반대)' : 'B가 낫다' }}</b></div>
      </div>
      <div class="pg-note">참으로는 B가 낫습니다. 주황 막대는 결론이 뒤집힌 상태입니다. 처음 값에서는 통제를 둘까지 걸어도 A가 이기고 셋째에서야 바뀝니다. 통제를 하나씩 켜고 꺼서 어느 것이 결정적인지 보세요. 설정에 따라 달라집니다. 책의 실습에서는 0.8075, 0.6558, 0.6133, 0.3923이었습니다.</div>
    </div>
  </div>
</template>
