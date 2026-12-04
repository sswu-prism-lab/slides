<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// The tired / yawn model of the lecture.
const P0 = 0.3, TT = 0.7, RT = 0.2, YT = 0.8, YR = 0.1
const ev = ref([true, true, false, true, true])
const lik = (y, tired) => (y ? (tired ? YT : YR) : (tired ? 1 - YT : 1 - YR))
const r = computed(() => {
  const e = ev.value, n = e.length; const filt = []; let f = P0
  e.forEach(y => { const p = TT * f + RT * (1 - f); const a = lik(y, true) * p, b = lik(y, false) * (1 - p); f = a / (a + b); filt.push(f) })
  const sm = new Array(n); let b = [1, 1]
  for (let k = n - 1; k >= 0; k--) {
    const a = filt[k] * b[0], c = (1 - filt[k]) * b[1]; sm[k] = a / (a + c)
    const lt = lik(e[k], true) * b[0], lr = lik(e[k], false) * b[1]
    b = [lt * TT + lr * (1 - TT), lt * RT + lr * (1 - RT)]
  }
  // Viterbi
  let m = [P0, 1 - P0]; const ptr = []
  const tr = (prev, cur) => (cur === 0 ? (prev === 0 ? TT : RT) : (prev === 0 ? 1 - TT : 1 - RT))   // index 0 = tired
  e.forEach(y => { const best = [0, 1].map(x => (m[0] * tr(0, x) >= m[1] * tr(1, x) ? 0 : 1)); m = [0, 1].map(x => lik(y, x === 0) * m[best[x]] * tr(best[x], x)); ptr.push(best) })
  const path = []
  if (n) { let x = m[0] >= m[1] ? 0 : 1; path.unshift(x); for (let k = n - 1; k >= 1; k--) { x = ptr[k][x]; path.unshift(x) } }
  const last = n ? filt[n - 1] : P0
  return { filt, sm, path, last, next: TT * last + RT * (1 - last) }
})
const add = y => { if (ev.value.length < 10) ev.value = [...ev.value, y] }
const toggle = i => { const e = [...ev.value]; e[i] = !e[i]; ev.value = e }
const X0 = 38, Y0 = 26, H = 170, STEP = 39
const py = v => Y0 + (1 - v) * H
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 280">
      <path :d="`M${X0} ${Y0} L${X0} ${Y0 + H} L${X0 + 396} ${Y0 + H}`" class="pg-axis" />
      <g v-for="v in [0, 0.5, 1]" :key="v"><path :d="`M${X0 - 4} ${py(v)} L${X0 + 396} ${py(v)}`" style="stroke: currentColor; stroke-opacity: 0.12; fill: none;" /><text :x="X0 - 8" :y="py(v) + 3.5" text-anchor="end" class="pg-tick">{{ v }}</text></g>
      <text :x="X0 + 4" :y="Y0 - 10" class="pg-tick">P({{ t('tired', '피곤') }})</text>
      <g v-for="(y, i) in ev" :key="i">
        <rect :x="X0 + 6 + i * STEP" :y="py(r.filt[i])" width="13" :height="Y0 + H - py(r.filt[i])" style="fill: #5c60a8;" />
        <rect :x="X0 + 20 + i * STEP" :y="py(r.sm[i])" width="13" :height="Y0 + H - py(r.sm[i])" style="fill: #e2913b;" />
        <g :data-day="i" style="cursor: pointer;" @click="toggle(i)">
          <rect :x="X0 + 4 + i * STEP" :y="Y0 + H + 8" width="31" height="20" rx="4" :style="{ fill: y ? '#c2410c' : '#f3f4f6', stroke: '#6b7280', strokeWidth: 1 }" />
          <text :x="X0 + 19.5 + i * STEP" :y="Y0 + H + 22" text-anchor="middle" :style="{ fontSize: '10px', fontWeight: 700, fill: y ? '#ffffff' : '#374151', pointerEvents: 'none' }">{{ y ? t('yawn', '하품') : '–' }}</text>
        </g>
        <rect :x="X0 + 4 + i * STEP" :y="Y0 + H + 34" width="31" height="20" rx="4" :style="{ fill: r.path[i] === 0 ? '#5c60a8' : '#dbe3ea' }" />
        <text :x="X0 + 19.5 + i * STEP" :y="Y0 + H + 48" text-anchor="middle" :style="{ fontSize: '10px', fontWeight: 700, fill: r.path[i] === 0 ? '#ffffff' : '#374151' }">{{ r.path[i] === 0 ? t('tired', '피곤') : t('rested', '쉼') }}</text>
        <text :x="X0 + 19.5 + i * STEP" :y="Y0 + H + 72" text-anchor="middle" class="pg-tick">{{ i + 1 }}</text>
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button @click="add(true)">{{ t('+ yawn', '+ 하품') }}</button>
        <button class="alt" @click="add(false)">{{ t('+ no yawn', '+ 하품 없음') }}</button>
        <button class="ghost" @click="ev = ev.slice(0, -1)">{{ t('Remove last day', '마지막 날 지우기') }}</button>
        <button class="ghost" @click="ev = []">{{ t('Clear', '모두 지우기') }}</button>
      </div>
      <div class="pg-legend"><span><i style="border-color: #5c60a8;"></i>{{ t('filtered', '필터링') }}</span><span><i style="border-color: #e2913b;"></i>{{ t('smoothed', '평활화') }}</span></div>
      <div class="pg-out">
        <div><span>{{ t('Days observed', '관측한 날 수') }}</span><b>{{ ev.length }}</b></div>
        <div><span>{{ t('Filtered P(tired) today', '오늘의 필터링 P(피곤)') }}</span><b>{{ r.last.toFixed(3) }}</b></div>
        <div><span>{{ t('Prediction for tomorrow', '내일에 대한 예측') }}</span><b>{{ r.next.toFixed(3) }}</b></div>
        <div><span>{{ t('Filtered', '필터링') }}</span><b>{{ r.filt.map(v => v.toFixed(2)).join(' ') || '–' }}</b></div>
        <div><span>{{ t('Smoothed', '평활화') }}</span><b>{{ r.sm.map(v => v.toFixed(2)).join(' ') || '–' }}</b></div>
        <div><span>{{ t('Most likely sequence', '가장 그럴듯한 순서') }}</span><b>{{ r.path.map(x => (x === 0 ? 'T' : 'R')).join('') || '–' }}</b></div>
      </div>
      <div class="pg-note">{{ t('Each day the classmate yawns or not. Add days with the buttons, or click an evidence box under the chart to flip it. Purple bars use only the evidence up to that day, orange bars use all of it, and the bottom row is the Viterbi sequence (T = tired, R = rested). Flip day 3 and watch the smoothed values of its neighbors. When do the bottom row and the purple bars disagree?', '그 친구는 날마다 하품을 하거나 하지 않습니다. 버튼으로 날을 추가하거나, 그래프 아래의 증거 상자를 클릭해서 뒤집어 보세요. 보라색 막대는 그날까지의 증거만 쓰고, 주황색 막대는 모든 증거를 쓰며, 맨 아래 줄은 비터비 순서입니다(T = 피곤, R = 쉼). 3일을 뒤집고 이웃한 날의 평활화 값을 보세요. 맨 아래 줄과 보라색 막대가 어긋나는 것은 언제일까요?') }}</div>
    </div>
  </div>
</template>
