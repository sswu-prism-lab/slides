<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 데이터가 ±a의 두 점, 잡음이 N(0,1), 선형 경로일 때의 주변 벡터장 u_t(x) = E[x1 - x0 | x_t = x] (책 식 31.7).
const a = ref(1.5), lN = ref(0), show = ref('both')
const N = computed(() => 2 ** lN.value)
const u = (x, t) => { let sw = 0, su = 0; for (const x1 of [-a.value, a.value]) { const x0 = (x - t * x1) / (1 - t), w = Math.exp(-0.5 * x0 * x0); sw += w; su += w * (x1 - x0) } return sw > 0 ? su / sw : 0 }
const starts = [-1.9, -1.4, -1.0, -0.65, -0.35, -0.1, 0.1, 0.35, 0.65, 1.0, 1.4, 1.9]
const sx = lin(0, 1, 34, 420), sy = lin(-3.2, 3.2, 286, 14)
const fine = computed(() => starts.map(x0 => { const M = 400; let x = x0, s = `M${sx(0)} ${sy(x).toFixed(1)}`, S = 0; const pts = [x]; for (let i = 0; i < M; i++) { const t = i / M; x += u(x, t) / M; pts.push(x); if (i % 8 === 7) s += ` L${sx((i + 1) / M).toFixed(1)} ${sy(x).toFixed(1)}` } const disp = x - x0; for (let i = 0; i < M; i++) S += ((pts[i + 1] - pts[i]) * M - disp) ** 2 / M; return { s, end: x, S: S / (disp * disp) } }))
const coarse = computed(() => starts.map(x0 => { let x = x0; for (let i = 0; i < N.value; i++) x += u(x, i / N.value) / N.value; return x }))
const err = computed(() => coarse.value.reduce((s, x, i) => s + Math.abs(x - fine.value[i].end), 0) / starts.length)
const S = computed(() => fine.value.reduce((s, f) => s + f.S, 0) / starts.length)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 14 V286 M420 14 V286" />
      <g v-if="show !== 'marg'"><template v-for="x0 in starts" :key="x0"><path v-for="x1 in [-a, a]" :key="x1" :d="`M${sx(0)} ${sy(x0)} L${sx(1)} ${sy(x1)}`" stroke="#9aa0a6" stroke-width="0.8" stroke-opacity="0.7" /></template></g>
      <g v-if="show !== 'cond'"><path v-for="(f, i) in fine" :key="i" :d="f.s" fill="none" stroke="#5c60a8" stroke-width="1.8" /></g>
      <circle v-for="(x, i) in coarse" :key="'c' + i" :cx="sx(1) + 8" :cy="sy(x)" r="3.2" fill="#c2410c" />
      <circle v-for="x1 in [-a, a]" :key="'d' + x1" :cx="sx(1)" :cy="sy(x1)" r="5" fill="#4ba08f" />
      <text class="pg-tick" x="38" y="296">t = 0 (잡음)</text><text class="pg-tick" x="416" y="296" text-anchor="end">t = 1 (데이터)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>데이터 두 점의 위치 ±a</span><b>{{ a.toFixed(2) }}</b></label><input type="range" min="0.3" max="2.8" step="0.01" v-model.number="a" /></div>
      <div class="pg-row"><label><span>오일러 걸음 수 (주황 점)</span><b>{{ N }}</b></label><input type="range" min="0" max="6" step="1" v-model.number="lN" /></div>
      <div class="pg-btns"><button :class="{ ghost: show !== 'both' }" @click="show = 'both'">둘 다</button><button :class="{ ghost: show !== 'cond' }" @click="show = 'cond'">조건부 직선</button><button :class="{ ghost: show !== 'marg' }" @click="show = 'marg'">주변 궤적</button></div>
      <div class="pg-out">
        <div><span>주변 궤적의 직선성 결손 S</span><b>{{ S.toFixed(3) }}</b></div>
        <div><span>오일러 {{ N }}걸음 끝점의 평균 오차</span><b>{{ err.toFixed(4) }}</b></div>
        <div><span>t = 0의 벡터장 u₀(x)</span><b>−x</b></div>
      </div>
      <div class="pg-note">회색 직선은 조건부 경로이고 서로 교차합니다. 파란 곡선은 주변 벡터장을 따라간 궤적이고 교차하지 않습니다. 처음에는 모두 평균 0 쪽으로 가다가 갈라져 휩니다. 한 걸음이면 주황 점이 모두 0에 놓입니다.</div>
    </div>
  </div>
</template>
