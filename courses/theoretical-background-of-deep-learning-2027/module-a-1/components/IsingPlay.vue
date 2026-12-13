<script setup>
import { ref, onMounted, onBeforeUnmount } from 'vue'
import './pg.css'
import { rng } from './pgutil.js'
// 2차원 이징 모델(J = 1, h = 0, 주기 경계)의 메트로폴리스 시뮬레이션. 책 42.1.5항은 임계 감속 때문에 울프 무리 갱신을 쓴다.
const N = 48, TC = 2 / Math.log(1 + Math.SQRT2)
const T = ref(2.27), running = ref(false), sweeps = ref(0), mag = ref(1), ene = ref(-2)
const cv = ref(null)
let s = new Int8Array(N * N).fill(1), r = rng(42), raf = 0
function sweep() {
  const beta = 1 / T.value
  for (let k = 0; k < N * N; k++) {
    const i = (r() * N) | 0, j = (r() * N) | 0, c = i * N + j
    const nb = s[((i + 1) % N) * N + j] + s[((i + N - 1) % N) * N + j] + s[i * N + (j + 1) % N] + s[i * N + (j + N - 1) % N]
    const dE = 2 * s[c] * nb
    if (dE <= 0 || r() < Math.exp(-beta * dE)) s[c] = -s[c]
  }
  sweeps.value++
}
function measure() {
  let m = 0, e = 0
  for (let i = 0; i < N; i++) for (let j = 0; j < N; j++) { const c = i * N + j; m += s[c]; e -= s[c] * (s[((i + 1) % N) * N + j] + s[i * N + (j + 1) % N]) }
  mag.value = Math.abs(m) / (N * N); ene.value = e / (N * N)
}
function draw() {
  const el = cv.value; if (!el) return
  const ctx = el.getContext('2d'), img = ctx.createImageData(N, N)
  for (let c = 0; c < N * N; c++) { const up = s[c] > 0; img.data[4 * c] = up ? 92 : 235; img.data[4 * c + 1] = up ? 96 : 236; img.data[4 * c + 2] = up ? 168 : 240; img.data[4 * c + 3] = 255 }
  ctx.putImageData(img, 0, 0)
}
function loop() { if (!running.value) return; sweep(); sweep(); measure(); draw(); raf = requestAnimationFrame(loop) }
function toggle() { running.value = !running.value; if (running.value) loop() }
function step(n) { for (let i = 0; i < n; i++) sweep(); measure(); draw() }
function reset(hot) { r = rng(42); for (let c = 0; c < N * N; c++) s[c] = hot ? (r() < 0.5 ? 1 : -1) : 1; sweeps.value = 0; measure(); draw() }
onMounted(() => { measure(); draw() })
onBeforeUnmount(() => { running.value = false; cancelAnimationFrame(raf) })
</script>

<template>
  <div class="pg">
    <div style="border: 1px solid rgba(128,128,128,0.35); border-radius: 8px; padding: 6px; background: rgba(128,128,128,0.05); text-align: center;">
      <canvas ref="cv" :width="N" :height="N" style="display: block; margin: 0 auto; width: 300px; height: 300px; image-rendering: pixelated;"></canvas>
    </div>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>온도 T (J = 1)</span><b>{{ T.toFixed(2) }}</b></label>
        <input type="range" min="1" max="4" step="0.01" v-model.number="T" />
      </div>
      <div class="pg-btns">
        <button @click="toggle">{{ running ? '정지' : '실행' }}</button>
        <button class="alt" @click="step(50)">50 훑기</button>
        <button class="ghost" @click="reset(false)">정렬 상태로</button>
        <button class="ghost" @click="reset(true)">무작위 상태로</button>
      </div>
      <div class="pg-out">
        <div><span>훑은 횟수</span><b>{{ sweeps }}</b></div>
        <div><span>자화 |m|</span><b>{{ mag.toFixed(3) }}</b></div>
        <div><span>자리당 에너지 e</span><b>{{ ene.toFixed(3) }}</b></div>
        <div><span>온사거 임계 온도 T_c</span><b>{{ TC.toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">{{ N }} × {{ N }} 격자, 단일 스핀 뒤집기입니다. T_c 아래에서는 한쪽으로 정렬하고 위에서는 자화가 사라집니다. T_c 근처에서는 덩어리가 모든 크기로 나타나고 변화가 느려집니다(임계 감속).</div>
    </div>
  </div>
</template>
