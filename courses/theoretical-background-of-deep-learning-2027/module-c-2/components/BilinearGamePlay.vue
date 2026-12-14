<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// min_x max_y xy 의 경사 갱신 (책 명제 28.1.3). 동시, 교대, 외삽 세 규칙.
const eta = ref(0.08), rule = ref('sim'), T = 400
const traj = computed(() => {
  let x = 1, y = 0.5; const h = eta.value, out = [[x, y]]
  for (let t = 0; t < T; t++) {
    if (rule.value === 'sim') [x, y] = [x - h * y, y + h * x]
    else if (rule.value === 'alt') { x = x - h * y; y = y + h * x }
    else { const xh = x - h * y, yh = y + h * x;[x, y] = [x - h * yh, y + h * xh] }
    out.push([x, y])
  }
  return out
})
const rad = p => Math.hypot(p[0], p[1])
const ratio = computed(() => rad(traj.value[T]) / rad(traj.value[0]))
const lim = 4.2, sx = lin(-lim, lim, 70, 370), sy = lin(-lim, lim, 300, 0)
const path = computed(() => { let s = ''; for (let i = 0; i <= T; i++) { const p = traj.value[i]; if (Math.abs(p[0]) > 2 * lim || Math.abs(p[1]) > 2 * lim) break; s += (i ? 'L' : 'M') + sx(p[0]).toFixed(1) + ' ' + sy(p[1]).toFixed(1) + ' ' } return s })
const theory = computed(() => rule.value === 'sim' ? Math.sqrt(1 + eta.value ** 2) : rule.value === 'alt' ? 1 : Math.sqrt((1 - eta.value ** 2) ** 2 + eta.value ** 2))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <defs><clipPath id="bgc"><rect x="70" y="0" width="300" height="300" /></clipPath></defs>
      <path class="pg-axis" :d="`M70 ${sy(0)} H370 M${sx(0)} 0 V300`" />
      <circle :cx="sx(0)" :cy="sy(0)" :r="sx(rad(traj[0])) - sx(0)" fill="none" stroke="#9aa0a6" stroke-dasharray="4 4" />
      <path :d="path" fill="none" stroke="#5c60a8" stroke-width="1.4" clip-path="url(#bgc)" />
      <circle :cx="sx(traj[0][0])" :cy="sy(traj[0][1])" r="4.5" fill="#4ba08f" />
      <circle v-if="rad(traj[T]) < 1.4 * lim" :cx="sx(traj[T][0])" :cy="sy(traj[T][1])" r="4.5" fill="#c2410c" />
      <text class="pg-tick" x="366" :y="sy(0) - 5" text-anchor="end">x (최소화하는 쪽)</text><text class="pg-tick" :x="sx(0) + 5" y="12">y (최대화하는 쪽)</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>학습률 η</span><b>{{ eta.toFixed(3) }}</b></label><input type="range" min="0.005" max="0.4" step="0.005" v-model.number="eta" /></div>
      <div class="pg-btns"><button :class="{ ghost: rule !== 'sim' }" @click="rule = 'sim'">동시</button><button :class="{ ghost: rule !== 'alt' }" @click="rule = 'alt'">교대</button><button :class="{ ghost: rule !== 'ext' }" @click="rule = 'ext'">외삽</button></div>
      <div class="pg-out">
        <div><span>400걸음 뒤 반지름의 배율</span><b>{{ ratio < 1e4 ? ratio.toFixed(4) : ratio.toExponential(2) }}</b></div>
        <div><span>한 걸음 고윳값의 크기</span><b>{{ theory.toFixed(6) }}</b></div>
        <div><span>그 400제곱</span><b>{{ theory ** T < 1e4 ? (theory ** T).toFixed(4) : (theory ** T).toExponential(2) }}</b></div>
      </div>
      <div class="pg-note">초록 점에서 출발합니다. 동시 갱신은 어떤 η에서도 바깥으로 감깁니다. 교대 갱신은 고윳값의 크기가 1이라 닫힌 곡선을 돌고(배율은 1 근처에서 조금 흔들립니다), 외삽 갱신은 안쪽으로 감깁니다. 균형점은 원점입니다.</div>
    </div>
  </div>
</template>
