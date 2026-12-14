<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 두 분류기의 불일치와 오차 (책 명제 49.6.1). 오차의 상관이 rho 이면 불일치율 = 2 eps (1 - eps)(1 - rho). 상관 항은 이 플레이그라운드가 덧붙인 모형이다.
const eps = ref(0.15), rho = ref(0.3)
const dis = (e, r) => 2 * e * (1 - e) * (1 - r)
const est = computed(() => (1 - Math.sqrt(Math.max(0, 1 - 2 * dis(eps.value, rho.value)))) / 2)
const sx = lin(0, 0.5, 48, 428), sy = lin(0, 0.5, 268, 20)
const cur = r => path(Array.from({ length: 101 }, (_, i) => { const e = 0.5 * i / 100; return [sx(e), sy(dis(e, r))] }))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M48 20 V268 H428" />
      <path :d="cur(0)" fill="none" stroke="#9aa0a6" stroke-width="1.6" stroke-dasharray="5 4" />
      <path :d="cur(rho)" fill="none" stroke="#5c60a8" stroke-width="2.4" />
      <path :d="`M${sx(eps)} ${sy(dis(eps, rho))} H${sx(est)} V268`" fill="none" stroke="#c2410c" stroke-width="1.2" stroke-dasharray="3 3" />
      <circle :cx="sx(eps)" :cy="sy(dis(eps, rho))" r="6" fill="#5c60a8" />
      <circle :cx="sx(est)" :cy="sy(dis(eps, rho))" r="5" fill="#c2410c" />
      <text v-for="v in [0, 0.1, 0.2, 0.3, 0.4, 0.5]" :key="v" class="pg-tick" :x="sx(v)" y="282" text-anchor="middle">{{ v }}</text>
      <text v-for="v in [0, 0.25, 0.5]" :key="v" class="pg-tick" x="44" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">실제 오차율 ε</text>
      <text class="pg-tick" x="54" y="30">불일치율</text>
      <text class="pg-tick" x="426" y="250" text-anchor="end" fill="#9aa0a6">점선: 독립일 때 2ε(1 − ε)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>실제 오차율 ε</span><b>{{ eps.toFixed(3) }}</b></label><input type="range" min="0.01" max="0.5" step="0.005" v-model.number="eps" /></div>
      <div class="pg-row"><label><span>두 모델의 오차의 상관 ρ</span><b>{{ rho.toFixed(2) }}</b></label><input type="range" min="0" max="1" step="0.01" v-model.number="rho" /></div>
      <div class="pg-out">
        <div><span>관측되는 불일치율</span><b>{{ dis(eps, rho).toFixed(4) }}</b></div>
        <div><span>독립 가정으로 읽은 오차율</span><b>{{ est.toFixed(4) }}</b></div>
        <div><span>과소평가</span><b>{{ (eps - est).toFixed(4) }}</b></div>
      </div>
      <div class="pg-note">파란 점이 실제이고 주황 점이 불일치율을 독립 가정으로 되읽은 값입니다. 상관이 0이면 둘이 겹칩니다. 상관을 올리면 같은 오차율에서 불일치가 줄어 오차를 작게 읽습니다. 상관 1은 두 모델이 똑같이 틀리는 경우이고 불일치가 0입니다. 붕괴한 모델이 이 끝에 있습니다.</div>
    </div>
  </div>
</template>
