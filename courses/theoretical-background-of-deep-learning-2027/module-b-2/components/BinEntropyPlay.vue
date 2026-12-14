<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng, normal, lin } from './pgutil.js'
// 결정론적 사상에서 이산화한 상호정보는 H(bin_b(T))이다 (책 식 37.4). 활성이 포화하면 점유 칸이 줄어 값이 내려간다.
const n = 512, r = rng(7), H0 = Array.from({ length: n }, () => normal(r))
const g = ref(1), b = ref(12), act = ref('tanh')
const T = computed(() => H0.map(h => act.value === 'tanh' ? Math.tanh(g.value * h) : Math.max(0, g.value * h)))
const counts = computed(() => {
  const t = T.value, lo = act.value === 'tanh' ? -1 : 0, hi = act.value === 'tanh' ? 1 : Math.max(...t), c = new Array(b.value).fill(0)
  for (const v of t) c[Math.min(b.value - 1, Math.floor((v - lo) / (hi - lo) * b.value))]++
  return c
})
const ent = computed(() => counts.value.reduce((s, c) => c ? s - (c / n) * Math.log(c / n) : s, 0))
const occ = computed(() => counts.value.filter(c => c > 0).length)
const sat = computed(() => T.value.filter(v => Math.abs(v) > 0.9).length / n)
const sx = lin(0, 1, 34, 430), sy = computed(() => lin(0, Math.max(...counts.value), 276, 30))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 14 V276 H430" />
      <rect v-for="(c, i) in counts" :key="i" :x="sx(i / b) + 0.5" :y="sy(c)" :width="Math.max(sx((i + 1) / b) - sx(i / b) - 1, 1)" :height="276 - sy(c)" :style="{ fill: c ? '#5c60a8' : 'none', opacity: 0.75 }" />
      <text class="pg-tick" x="428" y="292" text-anchor="end">활성 T의 등폭 칸 ({{ act === 'tanh' ? '−1에서 1' : '0에서 최댓값' }})</text>
      <text class="pg-tick" x="40" y="24">칸마다 들어간 입력의 수 (n = 512)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>활성 전 값의 크기 (이득)</span><b>{{ g.toFixed(2) }}</b></label><input type="range" min="0.2" max="8" step="0.05" v-model.number="g" /></div>
      <div class="pg-row"><label><span>칸의 수 b</span><b>{{ b }}</b></label><input type="range" min="2" max="64" step="1" v-model.number="b" /></div>
      <div class="pg-btns"><button :class="{ ghost: act !== 'tanh' }" @click="act = 'tanh'">tanh</button><button :class="{ ghost: act !== 'relu' }" @click="act = 'relu'">ReLU</button></div>
      <div class="pg-out">
        <div><span>H(bin(T)) (내트)</span><b>{{ ent.toFixed(3) }}</b></div>
        <div><span>log(점유된 칸의 수)</span><b>{{ Math.log(occ).toFixed(3) }} ({{ occ }}칸)</b></div>
        <div><span>천장 log n</span><b>{{ Math.log(n).toFixed(3) }}</b></div>
        <div><span>|T| &gt; 0.9인 비율</span><b>{{ sat.toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">입력 512개는 그대로이고 사상은 일대일입니다. tanh에서 이득을 키우면 활성이 ±1의 두 칸으로 몰려 엔트로피가 내려갑니다. 칸의 수를 바꾸면 같은 활성의 값이 달라집니다. 이 장난감의 ReLU는 범위를 최댓값에 맞추므로 이득을 바꿔도 값이 같습니다.</div>
    </div>
  </div>
</template>
