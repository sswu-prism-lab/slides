<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { rng, normal } from './pgutil.js'
// 선형 분류기 앞에 입력 양자화를 붙인 "방어" (책 48.6.5항의 축소판). d = 48, 표본 500개. 세 공격을 같은 예산으로 건다.
const eps = ref(0.1), lv = ref(8), tries = ref(20), seed = ref(1)
const D = 48, N = 500
const data = computed(() => { const r = rng(seed.value * 3571 + 1), X = [], Y = []
  for (let i = 0; i < N; i++) { const y = r() < 0.5 ? -1 : 1; Y.push(y); X.push(Array.from({ length: D }, () => 0.5 + y * 0.6 / Math.sqrt(D) + 0.25 * normal(r))) } return { X, Y } })
const q = v => { const L = lv.value; return L === 0 ? v : Math.round(Math.max(0, Math.min(1, v)) * (L - 1)) / (L - 1) }
const ok = (x, y) => { let s = 0; for (let j = 0; j < D; j++) s += q(x[j]) - 0.5; return y * s > 0 }
const res = computed(() => { const { X, Y } = data.value, r = rng(seed.value * 811 + tries.value); let clean = 0, pgd = 0, rnd = 0, bpda = 0
  for (let i = 0; i < N; i++) { const x = X[i], y = Y[i], c = ok(x, y); if (c) clean++
    if (lv.value === 0 ? ok(x.map(v => v - eps.value * y), y) : c) pgd++            // 양자화의 도함수는 0 이므로 기울기 공격은 입력을 못 움직인다
    let surv = c; for (let t = 0; t < tries.value && surv; t++) surv = ok(x.map(v => v + (r() < 0.5 ? -eps.value : eps.value)), y); if (surv) rnd++
    if (ok(x.map(v => v - eps.value * y), y)) bpda++ }
  return [clean / N, pgd / N, rnd / N, bpda / N] })
const names = ['깨끗함', '기울기 공격', '무작위 공격', '적응적 공격'], cols = ['#9aa0a6', '#5c60a8', '#4ba08f', '#c2410c']
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M40 30 V250 H430" />
      <g v-for="(v, i) in res" :key="i">
        <rect :x="70 + i * 90" :y="250 - 220 * v" width="56" :height="220 * v" :style="{ fill: cols[i] }" />
        <text class="pg-tick" :x="98 + i * 90" :y="244 - 220 * v" text-anchor="middle">{{ v.toFixed(3) }}</text>
        <text class="pg-tick" :x="98 + i * 90" y="268" text-anchor="middle">{{ names[i] }}</text>
      </g>
      <text v-for="v in [0, 0.5, 1]" :key="v" class="pg-tick" x="36" :y="250 - 220 * v + 3" text-anchor="end">{{ v }}</text>
      <text class="pg-tick" x="235" y="290" text-anchor="middle">같은 모델, 같은 예산에서의 정확도</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>예산 ε</span><b>{{ eps.toFixed(3) }}</b></label>
        <input type="range" min="0" max="0.3" step="0.005" v-model.number="eps" />
      </div>
      <div class="pg-row">
        <label><span>양자화 단계 수 (0은 방어 없음)</span><b>{{ lv === 0 ? '방어 없음' : lv }}</b></label>
        <input type="range" min="0" max="16" step="1" v-model.number="lv" />
      </div>
      <div class="pg-row">
        <label><span>무작위 공격의 시도 횟수</span><b>{{ tries }}</b></label>
        <input type="range" min="1" max="200" step="1" v-model.number="tries" />
      </div>
      <div class="pg-btns"><button class="ghost" @click="seed++">다시 뽑기</button></div>
      <div class="pg-out">
        <div><span>기울기 공격으로 잰 "강건 정확도"</span><b>{{ res[1].toFixed(3) }}</b></div>
        <div><span>보고해야 하는 값 (가장 강한 공격)</span><b>{{ Math.min(res[1], res[2], res[3]).toFixed(3) }} 이하</b></div>
        <div><span>신호: 무작위 공격이 기울기 공격보다 강한가</span><b>{{ res[2] < res[1] - 1e-9 ? '예 (경고)' : '아니오' }}</b></div>
      </div>
      <div class="pg-note">양자화를 붙이면 기울기 공격 아래의 정확도가 깨끗한 정확도와 정확히 같아집니다. 입력 기울기가 0이라 공격이 한 발짝도 움직이지 못합니다. 시도 횟수를 늘리면 기울기를 쓰지 않는 무작위 공격이 그보다 강해집니다. 역전파에서만 양자화를 항등으로 본 적응적 공격은 방어가 없을 때와 거의 같은 값을 냅니다. 단계 수를 2나 3으로 줄이면 깨끗한 정확도부터 무너집니다.</div>
    </div>
  </div>
</template>
