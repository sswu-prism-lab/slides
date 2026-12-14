<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 켤레 모델 z ~ N(0,1), x|z ~ N(z,1). 참 사후 N(x/2, 1/2), log p(x) = log N(x; 0, 2). q = N(m, s²).
const x = ref(1.5), m = ref(0), s = ref(1)
const logp = computed(() => -0.5 * Math.log(2 * Math.PI * 2) - x.value ** 2 / 4)
const rec = computed(() => -0.5 * Math.log(2 * Math.PI) - 0.5 * ((x.value - m.value) ** 2 + s.value ** 2))
const kl = computed(() => 0.5 * (m.value ** 2 + s.value ** 2 - Math.log(s.value ** 2) - 1))
const elbo = computed(() => rec.value - kl.value)
const gap = computed(() => logp.value - elbo.value)
const N = (z, mu, sd) => Math.exp(-((z - mu) ** 2) / (2 * sd * sd)) / (sd * Math.sqrt(2 * Math.PI))
const zs = Array.from({ length: 321 }, (_, i) => -4 + i * 0.025)
const sx = lin(-4, 4, 30, 250), sy = lin(0, 1.3, 250, 40)
const dPost = computed(() => path(zs.map(z => [sx(z), sy(N(z, x.value / 2, Math.SQRT1_2))])))
const dQ = computed(() => path(zs.map(z => [sx(z), sy(Math.min(1.32, N(z, m.value, s.value)))])))
const dPrior = path(zs.map(z => [sx(z), sy(N(z, 0, 1))]))
const by = lin(-6, 0, 250, 40)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M30 250 H250" />
      <path :d="dPrior" style="fill: none; stroke: #9aa0a6; stroke-width: 1.4; stroke-dasharray: 4 3" />
      <path :d="dPost" style="fill: none; stroke: #4ba08f; stroke-width: 2" />
      <path :d="dQ" style="fill: none; stroke: #c2410c; stroke-width: 2.2" />
      <text class="pg-tick" x="34" y="20" style="fill: #4ba08f">참 사후 p(z|x)</text>
      <text class="pg-tick" x="120" y="20" style="fill: #c2410c">근사 q(z|x)</text>
      <text class="pg-tick" x="190" y="20" style="fill: #9aa0a6">사전 p(z)</text>
      <text class="pg-tick" x="140" y="268" text-anchor="middle">잠재 z</text>
      <path class="pg-axis" d="M290 40 V250" />
      <rect x="310" :y="by(0)" width="34" :height="Math.max(by(Math.max(-6, logp)) - by(0), 1)" style="fill: #9aa0a6" />
      <rect x="360" :y="by(0)" width="34" :height="Math.max(by(Math.max(-6, elbo)) - by(0), 1)" style="fill: #5c60a8" />
      <rect x="360" :y="by(Math.max(-6, elbo))" width="34" :height="Math.max(by(Math.max(-6, logp)) - by(Math.max(-6, elbo)), 0)" style="fill: #c2410c; opacity: 0.5" />
      <text class="pg-tick" x="327" y="268" text-anchor="middle">log p(x)</text>
      <text class="pg-tick" x="377" y="268" text-anchor="middle">ELBO</text>
      <text class="pg-tick" x="286" y="44" text-anchor="end">0</text>
      <text class="pg-tick" x="286" y="254" text-anchor="end">−6</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>관측 x</span><b>{{ x.toFixed(2) }}</b></label>
        <input type="range" min="-3" max="3" step="0.05" v-model.number="x" />
      </div>
      <div class="pg-row">
        <label><span>q의 평균 m</span><b>{{ m.toFixed(2) }}</b></label>
        <input type="range" min="-3" max="3" step="0.01" v-model.number="m" />
      </div>
      <div class="pg-row">
        <label><span>q의 표준편차 s</span><b>{{ s.toFixed(2) }}</b></label>
        <input type="range" min="0.1" max="2" step="0.01" v-model.number="s" />
      </div>
      <div class="pg-btns">
        <button class="ghost" @click="m = 0; s = 1">q = 사전분포 (붕괴)</button>
        <button class="alt" @click="m = +(x / 2).toFixed(2); s = 0.71">q = 참 사후</button>
      </div>
      <div class="pg-out">
        <div><span>재구성 항 / KL 항</span><b>{{ rec.toFixed(3) }} / {{ kl.toFixed(3) }}</b></div>
        <div><span>ELBO</span><b>{{ elbo.toFixed(3) }}</b></div>
        <div><span>log p(x)</span><b>{{ logp.toFixed(3) }}</b></div>
        <div><span>격차 = KL(q‖참 사후)</span><b>{{ gap.toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">회색 막대(log p)는 q를 바꿔도 움직이지 않습니다. 움직이는 것은 ELBO와 격차(주황)이고 둘의 합이 언제나 log p입니다. q를 참 사후에 맞추면 격차가 0입니다. q를 사전분포에 두면 KL 항은 0이지만 재구성 항이 나쁩니다. 디코더가 고정된 켤레 모델입니다.</div>
    </div>
  </div>
</template>
