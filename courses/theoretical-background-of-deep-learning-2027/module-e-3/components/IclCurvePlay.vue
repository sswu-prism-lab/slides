<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 문맥 길이 k 에 따른 정규화 오차. 최소 노름 최소자승: 1 - k/d (책 식 24.17). 경사하강 한 걸음 (eta = 1/(k+d+1)): 1 - k/(k+d+1).
// 둘째 식은 가우시안 입력에서 이 플레이그라운드가 계산한 값이다. 빈 원은 책 24.6.5항의 4층 모델 실측 (d = 4).
const dim = ref(4), k = ref(3), KMAX = 20
const ls = kk => Math.max(0, 1 - kk / dim.value), gd = kk => 1 - kk / (kk + dim.value + 1)
const BOOK = [[0, 0.995], [3, 0.284], [6, 0.045], [9, 0.0191]]
const sx = lin(0, KMAX, 48, 428), sy = lin(0, 1, 268, 20)
const cur = f => path(Array.from({ length: KMAX + 1 }, (_, i) => [sx(i), sy(f(i))]))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M48 20 V268 H428" />
      <path :d="cur(gd)" fill="none" stroke="#c2410c" stroke-width="1.8" />
      <path :d="cur(ls)" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <path :d="`M${sx(dim)} 268 V20`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <g v-if="dim === 4"><circle v-for="p in BOOK" :key="p[0]" :cx="sx(p[0])" :cy="sy(p[1])" r="5" fill="none" stroke="#4ba08f" stroke-width="2" /></g>
      <circle :cx="sx(k)" :cy="sy(ls(k))" r="5" fill="#5c60a8" />
      <circle :cx="sx(k)" :cy="sy(gd(k))" r="5" fill="#c2410c" />
      <text v-for="v in [0, 5, 10, 15, 20]" :key="v" class="pg-tick" :x="sx(v)" y="282" text-anchor="middle">{{ v }}</text>
      <text v-for="v in [0, 0.5, 1]" :key="v" class="pg-tick" x="44" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">문맥의 예시 수 k</text>
      <text class="pg-tick" x="426" y="32" text-anchor="end" fill="#5c60a8">파랑: 최소 노름 최소자승</text>
      <text class="pg-tick" x="426" y="48" text-anchor="end" fill="#c2410c">주황: 경사하강 한 걸음</text>
      <text v-if="dim === 4" class="pg-tick" x="426" y="64" text-anchor="end" fill="#4ba08f">초록 원: 책의 4층 모델 실측</text>
      <text class="pg-tick" :x="sx(dim) + 4" y="80" fill="#9aa0a6">k = d</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>과제의 차원 d</span><b>{{ dim }}</b></label><input type="range" min="2" max="16" step="1" v-model.number="dim" /></div>
      <div class="pg-row"><label><span>문맥의 예시 수 k</span><b>{{ k }}</b></label><input type="range" min="0" max="20" step="1" v-model.number="k" /></div>
      <div class="pg-out">
        <div><span>최소자승의 정규화 오차</span><b>{{ ls(k).toFixed(3) }}</b></div>
        <div><span>경사하강 한 걸음의 오차</span><b>{{ gd(k).toFixed(3) }}</b></div>
        <div><span>오차를 0으로 만드는 문맥 길이</span><b>{{ dim }}</b></div>
      </div>
      <div class="pg-note">잡음 없는 선형 회귀입니다. 최적 예측기는 k = d에서 0에 닿는 직선입니다. 계단이 아닙니다. 선형 어텐션 한 층에 해당하는 경사하강 한 걸음은 같은 방향으로 내려가지만 0에 닿지 않습니다. d = 4에서 책의 학습된 4층 모델은 두 곡선 사이에 있고 최소자승 쪽에 가깝습니다.</div>
    </div>
  </div>
</template>
