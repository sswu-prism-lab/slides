<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const sep = ref(2), m = ref(0), s = ref(1.5)
const G = 801, grid = Array.from({ length: G }, (_, i) => -8 + 16 * i / (G - 1)), dz = 16 / (G - 1)
const N = (z, mu, sd) => Math.exp(-((z - mu) ** 2) / (2 * sd * sd)) / Math.sqrt(2 * Math.PI * sd * sd)
const p = computed(() => grid.map(z => 0.3 * N(z, -sep.value, 0.6) + 0.7 * N(z, sep.value, 0.6)))
const qOf = (mu, sd) => grid.map(z => N(z, mu, sd))
const q = computed(() => qOf(m.value, s.value))
const kl = (a, b) => a.reduce((acc, v, i) => acc + (v > 1e-300 ? v * (Math.log(v) - Math.log(Math.max(b[i], 1e-300))) : 0), 0) * dz
const klqp = computed(() => kl(q.value, p.value)), klpq = computed(() => kl(p.value, q.value))
function momentMatch() { const mu = p.value.reduce((a, v, i) => a + v * grid[i], 0) * dz; const va = p.value.reduce((a, v, i) => a + v * (grid[i] - mu) ** 2, 0) * dz; m.value = Math.round(mu * 20) / 20; s.value = Math.round(Math.sqrt(va) * 20) / 20 }
function minimizeQP() { let best = [Infinity, 0, 1]; for (let mu = -4; mu <= 4.001; mu += 0.1) for (let sd = 0.2; sd <= 3.001; sd += 0.05) { const v = kl(qOf(mu, sd), p.value); if (v < best[0]) best = [v, mu, sd] } m.value = Math.round(best[1] * 20) / 20; s.value = Math.round(best[2] * 20) / 20 }
const sx = lin(-6, 6, 34, 430), sy = lin(0, 0.75, 276, 10)
const line = vals => path(vals.map((v, i) => [sx(grid[i]), sy(Math.min(v, 0.9))]).filter(pt => pt[0] >= 34 && pt[0] <= 430))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <defs><clipPath id="kl-clip"><rect x="34" y="10" width="396" height="266" /></clipPath></defs>
      <path class="pg-axis" d="M34 10 V276 H430" />
      <text class="pg-tick" x="34" y="290" text-anchor="middle">−6</text><text class="pg-tick" x="232" y="290" text-anchor="middle">0</text><text class="pg-tick" x="430" y="290" text-anchor="end">6</text>
      <g clip-path="url(#kl-clip)">
        <path :d="line(p) + ' V276 H34 Z'" fill="#4ba08f" style="fill-opacity:0.18" stroke="none" />
        <path :d="line(p)" fill="none" stroke="#4ba08f" stroke-width="2.2" />
        <path :d="line(q)" fill="none" stroke="#c2410c" stroke-width="2.2" />
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label>{{ t('Mode separation of p', 'p의 봉우리 간격') }} <b>±{{ sep.toFixed(1) }}</b></label><input type="range" min="0" max="3.5" step="0.1" v-model.number="sep" /></div>
      <div class="pg-row"><label>{{ t('Mean of q', 'q의 평균') }} <b>{{ m.toFixed(2) }}</b></label><input type="range" min="-4" max="4" step="0.05" v-model.number="m" /></div>
      <div class="pg-row"><label>{{ t('Std of q', 'q의 표준편차') }} <b>{{ s.toFixed(2) }}</b></label><input type="range" min="0.2" max="3" step="0.05" v-model.number="s" /></div>
      <div class="pg-btns">
        <button @click="minimizeQP">{{ t('Minimize KL(q‖p)', 'KL(q‖p) 최소화') }}</button>
        <button class="alt" @click="momentMatch">{{ t('Minimize KL(p‖q)', 'KL(p‖q) 최소화') }}</button>
      </div>
      <div class="pg-out">
        <div><span>KL(q‖p) — {{ t('variational inference', '변분 추론') }}</span><b>{{ klqp.toFixed(3) }}</b></div>
        <div><span>KL(p‖q) — {{ t('expectation propagation', '기대 전파') }}</span><b>{{ klpq.toFixed(3) }}</b></div>
      </div>
      <div class="pg-legend"><span><i style="border-color:#4ba08f"></i>p(z)</span><span><i style="border-color:#c2410c"></i>q(z)</span></div>
      <div class="pg-note">{{ t('KL(q‖p) is large when q puts mass where p has none, so its minimum hides in one mode. KL(p‖q) is large when q misses mass of p, so its minimum covers both.', 'KL(q‖p)는 p가 없는 곳에 q가 질량을 두면 커지므로 최소점이 한 봉우리 안에 숨습니다. KL(p‖q)는 q가 p의 질량을 놓치면 커지므로 최소점이 두 봉우리를 모두 덮습니다.') }}</div>
    </div>
  </div>
</template>
