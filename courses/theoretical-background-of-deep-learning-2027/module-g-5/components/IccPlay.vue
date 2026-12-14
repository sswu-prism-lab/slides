<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 2모수 로지스틱 문항 (책 식 56.10) 과 문항 정보 (식 56.11): P = sigma(a (theta - b)), I = a^2 P (1 - P).
const a = ref(1.8), b = ref(0), theta = ref(0)
const sig = z => 1 / (1 + Math.exp(-z))
const P = t => sig(a.value * (t - b.value)), I = t => a.value ** 2 * P(t) * (1 - P(t))
const sx = lin(-4, 4, 52, 428), syP = lin(0, 1, 150, 24), syI = lin(0, 1.6, 268, 176)
const cP = computed(() => path(Array.from({ length: 161 }, (_, k) => { const t = -4 + 8 * k / 160; return [sx(t), syP(P(t))] })))
const cI = computed(() => path(Array.from({ length: 161 }, (_, k) => { const t = -4 + 8 * k / 160; return [sx(t), syI(Math.min(1.6, I(t)))] })))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M52 24 V150 H428" />
      <path class="pg-axis" d="M52 176 V268 H428" />
      <path :d="`M52 ${syP(0.5)} H428`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="4 4" />
      <path :d="cP" fill="none" stroke="#5c60a8" stroke-width="2.4" />
      <path :d="cI" fill="none" stroke="#4ba08f" stroke-width="2.4" />
      <path :d="`M${sx(theta)} 24 V268`" stroke="#c2410c" stroke-width="1" stroke-dasharray="3 3" />
      <circle :cx="sx(theta)" :cy="syP(P(theta))" r="5" style="fill: #c2410c" />
      <circle :cx="sx(theta)" :cy="syI(Math.min(1.6, I(theta)))" r="5" style="fill: #c2410c" />
      <text v-for="v in [-4, -2, 0, 2, 4]" :key="v" class="pg-tick" :x="sx(v)" y="282" text-anchor="middle">{{ v }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">능력 θ</text>
      <text class="pg-tick" x="58" y="18">맞힐 확률 P(θ)</text>
      <text class="pg-tick" x="58" y="172">문항 정보 I(θ) (세로 0–1.6)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>변별도 a</span><b>{{ a.toFixed(2) }}</b></label><input type="range" min="0.05" max="2.5" step="0.05" v-model.number="a" /></div>
      <div class="pg-row"><label><span>난이도 b</span><b>{{ b.toFixed(1) }}</b></label><input type="range" min="-4" max="4" step="0.1" v-model.number="b" /></div>
      <div class="pg-row"><label><span>모델의 능력 θ</span><b>{{ theta.toFixed(1) }}</b></label><input type="range" min="-4" max="4" step="0.1" v-model.number="theta" /></div>
      <div class="pg-btns">
        <button class="ghost" @click="a = 2.0; b = 1.2">변별 문항</button>
        <button class="ghost" @click="a = 1.4; b = -3.2">포화 문항</button>
        <button class="ghost" @click="a = 0.05; b = 0">죽은 문항</button>
      </div>
      <div class="pg-out">
        <div><span>이 모델이 맞힐 확률</span><b>{{ P(theta).toFixed(3) }}</b></div>
        <div><span>이 모델에 주는 정보</span><b>{{ I(theta).toFixed(4) }}</b></div>
        <div><span>정보의 최댓값 a²/4 (θ = b에서)</span><b>{{ (a * a / 4).toFixed(4) }}</b></div>
      </div>
      <div class="pg-note">정보는 곡선이 가파른 곳, 곧 θ가 난이도 근처일 때만 큽니다. 포화 문항은 변별도가 1.4인데도 θ = 0인 모델에게 정보를 거의 주지 않습니다. 죽은 문항은 어디에서도 정보가 없습니다. 세 단추의 값은 표 56.17의 세 유형을 본뜬 것입니다.</div>
    </div>
  </div>
</template>
