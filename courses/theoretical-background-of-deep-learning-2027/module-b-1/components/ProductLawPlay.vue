<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 곱의 법칙 A = q^k (책 식 36.4). q는 로그 규모에서 완만한 시그모이드이고, 전이 폭은 10%에서 90%까지의 배가 수로 잰다.
const k = ref(5), w = ref(0.52), x0 = 4
const q = x => 1 / (1 + Math.exp(-(x - x0) / w.value))
const logit = p => Math.log(p / (1 - p))
const sx = lin(0, 10, 34, 430), sy = lin(0, 1, 276, 14)
const curve = f => { let s = ''; for (let i = 0; i <= 200; i++) { const x = 10 * i / 200; s += (i ? 'L' : 'M') + sx(x).toFixed(1) + ' ' + sy(f(x)).toFixed(1) + ' ' } return s }
const pq = computed(() => curve(q)), pa = computed(() => curve(x => q(x) ** k.value))
const at = p => x0 + w.value * logit(p ** (1 / k.value))
const wq = computed(() => w.value * (logit(0.9) - logit(0.1)))
const wa = computed(() => at(0.9) - at(0.1))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M34 14 V276 H430" />
      <path v-for="p in [0.1, 0.9]" :key="p" :d="`M34 ${sy(p)} H430`" stroke="#9aa0a6" stroke-width="0.8" stroke-dasharray="3 4" />
      <path :d="`M${sx(at(0.1))} ${sy(0.1)} V276 M${sx(at(0.9))} ${sy(0.9)} V276`" stroke="#c2410c" stroke-width="0.8" stroke-dasharray="3 3" />
      <path :d="pq" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <path :d="pa" fill="none" stroke="#c2410c" stroke-width="2.2" />
      <text class="pg-tick" x="428" y="292" text-anchor="end">모델 규모 (배가 수, log₂ N)</text>
      <text class="pg-tick" x="42" y="70" fill="#5c60a8">부분별 정확도 q</text>
      <text class="pg-tick" x="42" y="86" fill="#c2410c">완전 일치 A = q^k</text>
      <text class="pg-tick" x="30" :y="sy(0.1) + 4" text-anchor="end">0.1</text><text class="pg-tick" x="30" :y="sy(0.9) + 4" text-anchor="end">0.9</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>부분 과제의 수 k</span><b>{{ k }}</b></label><input type="range" min="1" max="12" step="1" v-model.number="k" /></div>
      <div class="pg-row"><label><span>q의 완만함 (시그모이드 눈금)</span><b>{{ w.toFixed(2) }}</b></label><input type="range" min="0.2" max="1.5" step="0.01" v-model.number="w" /></div>
      <div class="pg-out">
        <div><span>q의 전이 폭 (10% → 90%)</span><b>{{ wq.toFixed(2) }} 배가</b></div>
        <div><span>A의 전이 폭 (10% → 90%)</span><b>{{ wa.toFixed(2) }} 배가</b></div>
        <div><span>전이 폭의 비 (q / A)</span><b>{{ (wq / wa).toFixed(2) }}</b></div>
        <div><span>A = 0.1일 때의 q</span><b>{{ (0.1 ** (1 / k)).toFixed(3) }}</b></div>
        <div><span>A = 0.9일 때의 q</span><b>{{ (0.9 ** (1 / k)).toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">k = 1이면 두 곡선이 같고 비가 1입니다. k를 키우면 q는 그대로인데 A만 가팔라지고 오른쪽으로 밀립니다. q를 더 완만하게 해도 비는 k만으로 정해집니다.</div>
    </div>
  </div>
</template>
