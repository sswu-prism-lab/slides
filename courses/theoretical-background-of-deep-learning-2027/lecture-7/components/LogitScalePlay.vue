<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, rng, normal } from './pgutil.js'
// 로짓 q·k 의 분산이 d 에 비례한다 (책 명제 13.2.1). √d 스케일 유무에 따른 소프트맥스의 포화.
const ld = ref(6), lT = ref(5), scaled = ref(true), seed = ref(1)   // d = 2^ld, T = 2^lT
const d = computed(() => 2 ** ld.value), T = computed(() => 2 ** lT.value)
const sm = (z, s) => { const m = Math.max(...z), e = z.map(v => Math.exp((v - m) / s)), t = e.reduce((a, b) => a + b, 0); return e.map(v => v / t) }
const sim = computed(() => {
  const r = rng(seed.value * 2654435761 + ld.value * 97 + lT.value), sd = Math.sqrt(d.value)
  // q·k 는 d 개 항의 합이므로 큰 d 에서 N(0, d) 로 뽑는다 (중심극한정리)
  const rows = Array.from({ length: 200 }, () => Array.from({ length: T.value }, () => normal(r) * sd))
  const stat = s => { let H = 0, J = 0, mx = 0; for (const z of rows) { const a = sm(z, s); H += -a.reduce((x, v) => x + (v > 1e-300 ? v * Math.log(v) : 0), 0); J += a.reduce((x, v) => x + v * (1 - v), 0); mx += Math.max(...a) } return { H: H / 200, J: J / 200, mx: mx / 200 } }
  return { raw: stat(1), sc: stat(sd), one: [...sm(rows[0], scaled.value ? sd : 1)].sort((x, y) => y - x) }
})
const cur = computed(() => (scaled.value ? sim.value.sc : sim.value.raw))
const by = lin(0, 1, 250, 40)
const bw = computed(() => 380 / Math.min(T.value, 32))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M40 40 V250 H430" />
      <text class="pg-tick" x="36" y="44" text-anchor="end">1</text>
      <text class="pg-tick" x="36" y="254" text-anchor="end">0</text>
      <rect v-for="(a, j) in sim.one.slice(0, 32)" :key="j" :x="44 + j * bw" :y="by(a)" :width="Math.max(bw - 2, 1)" :height="Math.max(250 - by(a), 0.6)" style="fill: #5c60a8" />
      <text class="pg-tick" x="46" y="28">질의 하나의 어텐션 가중치 (큰 순서, 앞 32개)</text>
      <text class="pg-tick" x="236" y="270" text-anchor="middle">키 (가중치가 큰 순서)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>차원 d</span><b>{{ d }}</b></label>
        <input type="range" min="2" max="10" step="1" v-model.number="ld" />
      </div>
      <div class="pg-row">
        <label><span>키의 수 T</span><b>{{ T }}</b></label>
        <input type="range" min="2" max="9" step="1" v-model.number="lT" />
      </div>
      <div class="pg-btns">
        <button :class="scaled ? 'alt' : 'ghost'" @click="scaled = true">√d로 나눔</button>
        <button :class="!scaled ? 'alt' : 'ghost'" @click="scaled = false">나누지 않음</button>
        <button class="ghost" @click="seed++">다시 뽑기</button>
      </div>
      <div class="pg-out">
        <div><span>로짓의 표준편차</span><b>{{ scaled ? '1.00' : Math.sqrt(d).toFixed(1) }}</b></div>
        <div><span>엔트로피 (최대 {{ Math.log(T).toFixed(2) }})</span><b>{{ cur.H.toFixed(2) }}</b></div>
        <div><span>가장 큰 가중치의 평균</span><b>{{ cur.mx.toFixed(3) }}</b></div>
        <div><span>야코비안 질량 Σ α(1−α)</span><b>{{ cur.J.toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">나누지 않으면 d가 커질수록 가중치가 키 하나에 몰리고 야코비안 질량이 0으로 갑니다. 그쪽으로는 기울기가 흐르지 않습니다. 나누면 d와 무관합니다. 키의 수를 늘리면 스케일이 있어도 질량이 옅어집니다. 로짓은 N(0, d)에서 뽑은 것이고 질의 200개의 평균입니다.</div>
    </div>
  </div>
</template>
