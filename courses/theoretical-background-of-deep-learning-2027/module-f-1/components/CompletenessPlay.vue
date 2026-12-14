<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 완전성 (책 식 47.6)과 같은 크기의 무작위 성분 대조군. 처음 값은 47.6.5항의 실측 (상위 8개 0.9227, 무작위 8개 0.5236, 전체 0.9959).
const only = ref(0.9227), full = ref(0.9959), rnd = ref(0.5236)
const comp = computed(() => only.value / full.value), ctrl = computed(() => rnd.value / full.value)
const sx = lin(0, 1, 70, 420)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M70 240 H420" />
      <text v-for="v in [0, 0.25, 0.5, 0.75, 1]" :key="v" class="pg-tick" :x="sx(v)" y="256" text-anchor="middle">{{ v }}</text>
      <text class="pg-tick" x="420" y="276" text-anchor="end">정확도</text>
      <g v-for="(row, i) in [['전체 모델', full, '#9aa0a6'], ['지목한 성분만', only, '#5c60a8'], ['같은 크기의 무작위 성분만', rnd, '#c2410c']]" :key="i">
        <rect x="70" :y="50 + 60 * i" :width="sx(row[1]) - 70" height="28" :style="{ fill: row[2], opacity: 0.85 }" />
        <text class="pg-tick" x="76" :y="44 + 60 * i">{{ row[0] }}  {{ row[1].toFixed(3) }}</text>
      </g>
      <path :d="`M${sx(rnd)} 200 V222 H${sx(only)} V140`" fill="none" stroke="#4ba08f" stroke-width="1.5" />
      <text class="pg-tick" :x="(sx(rnd) + sx(only)) / 2" y="234" text-anchor="middle" fill="#4ba08f">해석이 가져온 것</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>지목한 성분만 남긴 성능</span><b>{{ only.toFixed(3) }}</b></label><input type="range" min="0" max="1" step="0.001" v-model.number="only" /></div>
      <div class="pg-row"><label><span>같은 크기의 무작위 성분</span><b>{{ rnd.toFixed(3) }}</b></label><input type="range" min="0" max="1" step="0.001" v-model.number="rnd" /></div>
      <div class="pg-row"><label><span>전체 모델의 성능</span><b>{{ full.toFixed(3) }}</b></label><input type="range" min="0.5" max="1" step="0.001" v-model.number="full" /></div>
      <div class="pg-out">
        <div><span>완전성</span><b>{{ comp.toFixed(3) }}</b></div>
        <div><span>대조군의 완전성</span><b>{{ ctrl.toFixed(3) }}</b></div>
        <div><span>차이</span><b>{{ (comp - ctrl).toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">처음 값은 상위 8개 주파수의 실측입니다. 완전성 0.93은 무작위 8개가 0.53을 준다는 사실과 함께 볼 때만 뜻을 갖습니다. 무작위 성분의 성능을 올려 보세요. 상위 16개에서는 0.9949 대 0.8535로 차이가 0.14로 줄어듭니다. 많이 남길수록 무엇을 남겨도 잘 됩니다.</div>
    </div>
  </div>
</template>
