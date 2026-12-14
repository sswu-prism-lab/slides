<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 전이 이득의 분해 (책 식 24.1): G = (A_tr - A_pi) + (A_pi - A_sc). 처음 값은 24.1.4항의 실측 (theta = 20도, n = 30).
const tr = ref(0.898), pi = ref(0.821), sc = ref(0.707)
const G = computed(() => tr.value - sc.value), rep = computed(() => tr.value - pi.value), opt = computed(() => pi.value - sc.value)
const sx = lin(0.5, 1, 60, 420)
const share = computed(() => Math.abs(G.value) < 1e-9 ? 0 : 100 * opt.value / G.value)
const pp = v => (v >= 0 ? '+' : '') + (100 * v).toFixed(1) + '%p'
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M60 250 H420" />
      <text v-for="v in [0.5, 0.6, 0.7, 0.8, 0.9, 1]" :key="v" class="pg-tick" :x="sx(v)" y="266" text-anchor="middle">{{ v }}</text>
      <text class="pg-tick" x="420" y="284" text-anchor="end">목표 과제의 성능</text>
      <g v-for="(row, i) in [['기본 초기화', sc, '#9aa0a6'], ['층 내 셔플', pi, '#4ba08f'], ['사전학습', tr, '#5c60a8']]" :key="i">
        <rect x="60" :y="44 + 44 * i" :width="Math.max(0, sx(row[1]) - 60)" height="26" :fill="row[2]" fill-opacity="0.85" />
        <text class="pg-tick" x="66" :y="38 + 44 * i">{{ row[0] }}  {{ row[1].toFixed(3) }}</text>
      </g>
      <rect :x="sx(Math.min(sc, pi))" y="190" :width="Math.abs(sx(pi) - sx(sc))" height="22" fill="#c2410c" fill-opacity="0.8" />
      <rect :x="sx(Math.min(pi, tr))" y="190" :width="Math.abs(sx(tr) - sx(pi))" height="22" fill="#5c60a8" fill-opacity="0.8" />
      <text class="pg-tick" x="66" y="184">전이 이득: <tspan fill="#c2410c">최적화의 몫</tspan> + <tspan fill="#5c60a8">표현의 몫</tspan></text>
      <text class="pg-tick" :x="(sx(sc) + sx(pi)) / 2" y="228" text-anchor="middle" fill="#c2410c">{{ pp(opt) }}</text>
      <text class="pg-tick" :x="(sx(pi) + sx(tr)) / 2" y="228" text-anchor="middle" fill="#5c60a8">{{ pp(rep) }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>사전학습으로 초기화 A_tr</span><b>{{ tr.toFixed(3) }}</b></label><input type="range" min="0.5" max="1" step="0.001" v-model.number="tr" /></div>
      <div class="pg-row"><label><span>층 내 셔플로 초기화 A_π</span><b>{{ pi.toFixed(3) }}</b></label><input type="range" min="0.5" max="1" step="0.001" v-model.number="pi" /></div>
      <div class="pg-row"><label><span>기본 초기화 A_sc</span><b>{{ sc.toFixed(3) }}</b></label><input type="range" min="0.5" max="1" step="0.001" v-model.number="sc" /></div>
      <div class="pg-out">
        <div><span>전이 이득 G</span><b>{{ pp(G) }}</b></div>
        <div><span>표현의 몫 A_tr − A_π</span><b>{{ pp(rep) }}</b></div>
        <div><span>최적화의 몫 A_π − A_sc</span><b>{{ pp(opt) }}</b></div>
        <div><span>이득 가운데 최적화의 몫</span><b>{{ share.toFixed(0) }}%</b></div>
      </div>
      <div class="pg-note">처음 값은 책의 실측입니다. 이득 +19.1%p만 보고하면 전부 표현의 힘으로 읽힙니다. 셔플한 초깃값은 구조를 지우고 통계만 남기므로, 그것이 기본 초기화를 이기는 만큼이 스케일의 몫입니다. 사전학습을 기본 초기화 아래로 내리면 부정적 전이입니다.</div>
    </div>
  </div>
</template>
