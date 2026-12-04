<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// A network with 2 inputs, one hidden layer of sigmoid units and one sigmoid output, trained on XOR by batch gradient descent.
const X = [[0, 0], [0, 1], [1, 0], [1, 1]], Y = [0, 1, 1, 0]
const g = z => 1 / (1 + Math.exp(-z))
function mulberry32(a) { return () => { a = (a + 0x6D2B79F5) | 0; let x = Math.imul(a ^ (a >>> 15), 1 | a); x = (x + Math.imul(x ^ (x >>> 7), 61 | x)) ^ x; return ((x ^ (x >>> 14)) >>> 0) / 4294967296 } }
const hidden = ref(2), alpha = ref(0.5), seed = ref(1), steps = ref(0), history = ref([])
let W1 = [], W2 = []
const tick = ref(0)
function forward(x) { const h = W1.map(w => g(w[0] * x[0] + w[1] * x[1] + w[2])); const out = g(W2.reduce((s, w, j) => s + (j < h.length ? w * h[j] : w), 0)); return { h, out } }
function lossNow() { return X.reduce((s, x, i) => { const o = forward(x).out; return s - (Y[i] * Math.log(o) + (1 - Y[i]) * Math.log(1 - o)) }, 0) }
function reset() {
  const rnd = mulberry32(seed.value * 1000 + hidden.value)
  W1 = Array.from({ length: hidden.value }, () => [rnd() * 2 - 1, rnd() * 2 - 1, rnd() * 2 - 1])
  W2 = Array.from({ length: hidden.value + 1 }, () => rnd() * 2 - 1)
  steps.value = 0; history.value = [lossNow()]; tick.value++
}
function train(n) {
  const H = hidden.value
  for (let s = 0; s < n; s++) {
    const G1 = W1.map(() => [0, 0, 0]), G2 = new Array(H + 1).fill(0)
    X.forEach((x, i) => {
      const { h, out } = forward(x); const dOut = out - Y[i]
      for (let j = 0; j < H; j++) { const dH = dOut * W2[j] * h[j] * (1 - h[j]); G1[j][0] += dH * x[0]; G1[j][1] += dH * x[1]; G1[j][2] += dH; G2[j] += dOut * h[j] }
      G2[H] += dOut
    })
    W1 = W1.map((w, j) => w.map((v, c) => v - alpha.value * G1[j][c])); W2 = W2.map((v, j) => v - alpha.value * G2[j])
    steps.value++
    if (steps.value <= 200 || steps.value % 10 === 0) history.value.push(lossNow())
  }
  if (history.value.length > 1200) history.value = history.value.filter((_, i) => i % 2 === 0)
  tick.value++
}
reset()
const outs = computed(() => { tick.value; return X.map(x => forward(x).out) })
const loss = computed(() => { tick.value; return lossNow() })
const correct = computed(() => outs.value.filter((o, i) => (o > 0.5 ? 1 : 0) === Y[i]).length)
const N = 22, S0 = 16, SZ = 220
const cells = computed(() => {
  tick.value; const out = []
  for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) {
    const x = -0.25 + ((a + 0.5) / N) * 1.5, y = -0.25 + ((b + 0.5) / N) * 1.5; const o = forward([x, y]).out
    out.push({ x: S0 + (a / N) * SZ, y: S0 + SZ - ((b + 1) / N) * SZ, o })
  }
  return out
})
const qx = v => S0 + ((v + 0.25) / 1.5) * SZ, qy = v => S0 + SZ - ((v + 0.25) / 1.5) * SZ
const LX = 262, LY = 30, LW = 165, LH = 150
const curve = computed(() => {
  const hs = history.value; const m = Math.max(2.8, ...hs); let d = ''
  hs.forEach((v, i) => { d += (i ? 'L' : 'M') + (LX + (hs.length > 1 ? i / (hs.length - 1) : 0) * LW).toFixed(1) + ' ' + (LY + (1 - v / m) * LH).toFixed(1) + ' ' })
  return d
})
function setHidden(h) { hidden.value = h; reset() }
function newWeights() { seed.value = (seed.value % 5) + 1; reset() }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 290">
      <rect v-for="(c, i) in cells" :key="i" :x="c.x" :y="c.y" :width="SZ / N + 0.3" :height="SZ / N + 0.3" :style="{ fill: c.o > 0.5 ? '#4ba08f' : '#e2913b', fillOpacity: 0.08 + Math.abs(c.o - 0.5) * 1.3 }" />
      <rect :x="S0" :y="S0" :width="SZ" :height="SZ" style="fill: none; stroke: currentColor; stroke-opacity: 0.4;" />
      <g v-for="(x, i) in X" :key="'d' + i">
        <circle :cx="qx(x[0])" :cy="qy(x[1])" r="9" :style="{ fill: Y[i] ? '#4ba08f' : '#e2913b', stroke: '#ffffff', strokeWidth: 2 }" />
        <text :x="qx(x[0])" :y="qy(x[1]) + 3.5" text-anchor="middle" style="font-size: 10px; font-weight: 700; fill: #ffffff;">{{ Y[i] }}</text>
        <text :x="qx(x[0])" :y="qy(x[1]) + (x[1] ? -14 : 23)" text-anchor="middle" class="pg-tick">{{ outs[i].toFixed(2) }}</text>
      </g>
      <text :x="S0 + SZ / 2" :y="S0 + SZ + 14" text-anchor="middle" class="pg-tick">x1</text>
      <text :x="S0 + SZ + 6" :y="S0 + SZ / 2" class="pg-tick">x2</text>
      <text :x="S0" :y="S0 + SZ + 34" class="pg-tick">{{ t('output of the network: green above 0.5, orange below', '신경망의 출력: 0.5보다 크면 초록, 작으면 주황') }}</text>
      <path :d="`M${LX} ${LY} V${LY + LH} H${LX + LW}`" class="pg-axis" />
      <path :d="curve" style="stroke: #5c60a8; stroke-width: 2; fill: none;" />
      <text :x="LX" :y="LY - 8" class="pg-tick">{{ t('loss', '손실') }}</text>
      <text :x="LX + LW" :y="LY + LH + 14" text-anchor="end" class="pg-tick">{{ t('steps', '걸음') }}: {{ steps }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button v-for="h in [1, 2, 4]" :key="h" :class="{ ghost: hidden !== h }" @click="setHidden(h)">{{ t('hidden', '은닉') }} {{ h }}</button>
      </div>
      <div class="pg-btns">
        <button v-for="a in [0.1, 0.5, 2]" :key="a" :class="{ ghost: alpha !== a }" @click="alpha = a">α = {{ a }}</button>
      </div>
      <div class="pg-btns">
        <button @click="train(1)">+1</button><button @click="train(100)">+100</button><button @click="train(1000)">+1000</button>
        <button class="alt" @click="newWeights">{{ t('New weights', '새 가중치') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Steps', '걸음 수') }}</span><b>{{ steps }}</b></div>
        <div><span>{{ t('Loss', '손실') }}</span><b>{{ loss.toFixed(3) }}</b></div>
        <div><span>{{ t('Correct', '맞힌 수') }}</span><b>{{ correct }} / 4</b></div>
        <div><span>{{ t('Start number', '시작 번호') }}</span><b>{{ seed }}</b></div>
      </div>
      <div class="pg-note">{{ t('The four points are XOR: the output should be 1 when exactly one input is 1. Train with one hidden unit: the boundary stays a single line, and at most three points are right. Then use two or four hidden units. If the loss gets stuck, try new starting weights: the loss of a network is not a convex bowl. A large learning rate is faster and less steady.', '네 점은 XOR입니다. 입력 중 정확히 하나가 1일 때 출력이 1이어야 합니다. 은닉 유닛 하나로 훈련하면 경계가 직선 하나에 머물러 많아야 세 점만 맞습니다. 그다음 은닉 유닛을 둘이나 넷으로 하세요. 손실이 멈춰 있으면 새 가중치로 다시 시작해 보세요. 신경망의 손실은 볼록한 그릇 모양이 아닙니다. 학습률이 크면 빠르지만 덜 안정적입니다.') }}</div>
    </div>
  </div>
</template>
