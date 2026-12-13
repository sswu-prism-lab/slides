<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng } from './pgutil.js'
// 고전 홉필드 망 (책 42.6–42.7절): 헵 규칙으로 무작위 패턴 K개를 저장하고, 잡음 섞인 입력에서 비동기 갱신으로 복원한다.
const N = 100, S = 10
const K = ref(5), noise = ref(0.2), tick = ref(0)
let state = new Int8Array(N), sweeps = 0
const pats = computed(() => { const r = rng(7 + K.value * 131); return Array.from({ length: K.value }, () => Int8Array.from({ length: N }, () => (r() < 0.5 ? 1 : -1))) })
const W = computed(() => { const w = new Float32Array(N * N); for (const p of pats.value) for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) if (i !== j) w[i * N + j] += p[i] * p[j] / N; return w })
function corrupt() { const r = rng(99 + Math.round(noise.value * 1000) + K.value); state = Int8Array.from(pats.value[0], v => (r() < noise.value ? -v : v)); sweeps = 0; tick.value++ }
function field(i) { let h = 0; const w = W.value; for (let j = 0; j < N; j++) h += w[i * N + j] * state[j]; return h }
function sweep() { const r = rng(1234 + sweeps); let changed = 0; const order = Array.from({ length: N }, (_, i) => i); for (let i = N - 1; i > 0; i--) { const j = (r() * (i + 1)) | 0;[order[i], order[j]] = [order[j], order[i]] } for (const i of order) { const h = field(i); if (h !== 0) { const v = h > 0 ? 1 : -1; if (v !== state[i]) { state[i] = v; changed++ } } } sweeps++; tick.value++; return changed }
function run() { for (let k = 0; k < 30; k++) if (sweep() === 0) break }
const overlap = computed(() => { tick.value; let m = 0; const p = pats.value[0]; for (let i = 0; i < N; i++) m += p[i] * state[i]; return m / N })
const energy = computed(() => { tick.value; let e = 0; for (let i = 0; i < N; i++) e -= 0.5 * state[i] * field(i); return e })
const cells = computed(() => { tick.value; return Array.from(state) })
corrupt()
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 240">
      <text class="pg-tick" x="110" y="16" text-anchor="middle">저장한 패턴 ξ¹</text>
      <text class="pg-tick" x="330" y="16" text-anchor="middle">현재 상태 s</text>
      <g v-for="(v, i) in pats[0]" :key="'p' + i"><rect :x="10 + (i % S) * 20" :y="26 + Math.floor(i / S) * 20" width="19" height="19" :fill="v > 0 ? '#5c60a8' : '#e6e7ee'" /></g>
      <g v-for="(v, i) in cells" :key="'s' + i"><rect :x="230 + (i % S) * 20" :y="26 + Math.floor(i / S) * 20" width="19" height="19" :fill="v > 0 ? (v === pats[0][i] ? '#5c60a8' : '#c2410c') : (v === pats[0][i] ? '#e6e7ee' : '#f3b08f')" /></g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>저장 패턴 수 K (N = 100)</span><b>{{ K }} (α = {{ (K / N).toFixed(2) }})</b></label>
        <input type="range" min="1" max="30" step="1" v-model.number="K" @input="corrupt" />
      </div>
      <div class="pg-row">
        <label><span>입력에서 뒤집는 비율</span><b>{{ noise.toFixed(2) }}</b></label>
        <input type="range" min="0" max="0.5" step="0.01" v-model.number="noise" @input="corrupt" />
      </div>
      <div class="pg-btns">
        <button @click="corrupt">잡음 입력 만들기</button>
        <button class="alt" @click="sweep">한 번 훑기</button>
        <button class="ghost" @click="run">수렴까지</button>
      </div>
      <div class="pg-out">
        <div><span>겹침 m = ξ¹·s / N</span><b>{{ overlap.toFixed(2) }}</b></div>
        <div><span>에너지 E(s)</span><b>{{ energy.toFixed(2) }}</b></div>
      </div>
      <div class="pg-note">주황색 칸이 저장한 패턴과 다른 자리입니다. α가 0.138 아래이면 대개 m = 1로 돌아오고, 넘기면 다른 고정점으로 흘러갑니다. 갱신할 때 에너지는 오르지 않습니다.</div>
    </div>
  </div>
</template>
