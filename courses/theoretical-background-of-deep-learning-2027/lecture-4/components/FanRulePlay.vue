<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// ReLU 망의 층별 전방·역방 분산 배율 (책 식 7.2, 7.3, 예제 7.1.1). 규칙마다 v_l 이 다르다.
const rule = ref('in'), shape = ref(0)
const shapes = [
  { name: '예제 7.1.1 (64→128→32→10)', w: [64, 128, 32, 10] },
  { name: '좁아지는 망 (512→256→128→64→32)', w: [512, 256, 128, 64, 32] },
  { name: '넓어지는 망 (16→64→256→1024)', w: [16, 64, 256, 1024] },
  { name: '폭 일정 (128→128→128→128)', w: [128, 128, 128, 128] },
]
const W = computed(() => shapes[shape.value].w)
const v = (a, b) => (rule.value === 'in' ? 2 / a : rule.value === 'out' ? 2 / b : 4 / (a + b))   // ReLU용 Xavier 변형: 이득 1/2 반영
const layers = computed(() => W.value.slice(1).map((b, i) => { const a = W.value[i]; return { a, b, fwd: a * v(a, b) / 2, bwd: b * v(a, b) / 2 } }))
const totF = computed(() => layers.value.reduce((p, l) => p * l.fwd, 1)), totB = computed(() => layers.value.reduce((p, l) => p * l.bwd, 1))
const sy = lin(-2, 2, 250, 40)       // log2 배율
const bw = computed(() => 340 / layers.value.length)
const bar = (val) => { const y = sy(Math.max(-2.2, Math.min(2.2, Math.log2(val)))); return { y: Math.min(y, sy(0)), h: Math.abs(y - sy(0)) } }
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M50 30 V260" />
      <path :d="`M50 ${sy(0)} H430`" style="fill: none; stroke: #9aa0a6; stroke-width: 1.2" />
      <template v-for="t in [-2, -1, 0, 1, 2]" :key="t"><text class="pg-tick" x="46" :y="sy(t) + 4" text-anchor="end">{{ t === 0 ? '1' : t > 0 ? '×' + 2 ** t : '×1/' + 2 ** -t }}</text></template>
      <g v-for="(l, i) in layers" :key="i">
        <rect :x="70 + i * bw" :y="bar(l.fwd).y" :width="bw * 0.3" :height="Math.max(bar(l.fwd).h, 1.5)" style="fill: #5c60a8" />
        <rect :x="70 + i * bw + bw * 0.36" :y="bar(l.bwd).y" :width="bw * 0.3" :height="Math.max(bar(l.bwd).h, 1.5)" style="fill: #c2410c" />
        <text class="pg-tick" :x="70 + i * bw + bw * 0.33" y="276" text-anchor="middle">{{ l.a }}→{{ l.b }}</text>
      </g>
      <text class="pg-tick" x="60" y="22" style="fill: #5c60a8">전방 배율 (활성 2차 모멘트)</text>
      <text class="pg-tick" x="250" y="22" style="fill: #c2410c">역방 배율 (기울기 분산)</text>
      <text class="pg-tick" x="240" y="292" text-anchor="middle">층 (팬인→팬아웃)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row">
        <label><span>망의 모양</span><b>{{ shapes[shape].name }}</b></label>
        <input type="range" min="0" max="3" step="1" v-model.number="shape" />
      </div>
      <div class="pg-btns">
        <button :class="rule === 'in' ? 'alt' : 'ghost'" @click="rule = 'in'">팬인 He</button>
        <button :class="rule === 'out' ? 'alt' : 'ghost'" @click="rule = 'out'">팬아웃 He</button>
        <button :class="rule === 'avg' ? 'alt' : 'ghost'" @click="rule = 'avg'">평균 절충</button>
      </div>
      <div class="pg-out">
        <div><span>전방: 전체 배율</span><b>{{ totF.toFixed(3) }}</b></div>
        <div><span>역방: 전체 배율</span><b>{{ totB.toFixed(3) }}</b></div>
        <div><span>출력 폭 / 입력 폭</span><b>{{ (W[W.length - 1] / W[0]).toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">팬인 He는 전방을 정확히 1로 두고 역방이 층마다 (팬아웃/팬인)배 어긋납니다. 전체 어긋남은 중간 폭이 상쇄되어 출력 폭/입력 폭입니다. 팬아웃 He는 반대입니다. 평균 절충은 v = 4/(팬인+팬아웃)으로, Xavier의 조화평균에 ReLU의 이득 1/2을 넣은 것입니다. 폭이 일정하면 세 규칙이 같습니다.</div>
    </div>
  </div>
</template>
