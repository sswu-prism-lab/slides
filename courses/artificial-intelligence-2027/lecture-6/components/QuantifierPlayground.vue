<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// A model with three objects and one binary relation Likes. Click a cell to change the relation.
const P = [{ id: 'Ara', ko: '아라', x: 110, y: 52 }, { id: 'Bin', ko: '빈', x: 40, y: 172 }, { id: 'Chae', ko: '채', x: 180, y: 172 }]
const cycle = () => [[false, true, false], [false, false, true], [true, false, false]]
const L = ref(cycle())
function toggle(i, j) { const m = L.value.map(r => [...r]); m[i][j] = !m[i][j]; L.value = m }
function preset(name) {
  if (name === 'cycle') L.value = cycle()
  if (name === 'star') L.value = [[false, true, false], [false, true, false], [false, true, false]]
  if (name === 'none') L.value = [0, 1, 2].map(() => [false, false, false])
  if (name === 'all') L.value = [0, 1, 2].map(() => [true, true, true])
}
const I = [0, 1, 2]
const S = computed(() => [
  { f: '∀x ∃y Likes(x, y)', en: 'everyone likes someone', ko: '누구나 누군가를 좋아한다', v: I.every(x => I.some(y => L.value[x][y])) },
  { f: '∃y ∀x Likes(x, y)', en: 'someone is liked by everyone', ko: '모두가 좋아하는 사람이 있다', v: I.some(y => I.every(x => L.value[x][y])) },
  { f: '∀x Likes(x, x)', en: 'everyone likes themselves', ko: '누구나 자기 자신을 좋아한다', v: I.every(x => L.value[x][x]) },
  { f: '∃x ∀y ¬Likes(x, y)', en: 'someone likes no one', ko: '아무도 좋아하지 않는 사람이 있다', v: I.some(x => I.every(y => !L.value[x][y])) },
  { f: '∀x ∀y Likes(x, y) ⇒ Likes(y, x)', en: 'liking is always mutual', ko: '좋아함은 언제나 서로에게 성립한다', v: I.every(x => I.every(y => !L.value[x][y] || L.value[y][x])) },
])
const edge = (i, j) => { const a = P[i], b = P[j]; const dx = b.x - a.x, dy = b.y - a.y, d = Math.hypot(dx, dy); const ox = -dy / d * 7, oy = dx / d * 7; return `M${a.x + dx / d * 24 + ox} ${a.y + dy / d * 24 + oy} L${b.x - dx / d * 28 + ox} ${b.y - dy / d * 28 + oy}` }
const GX = 262, GY = 74, C = 44
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 240">
      <defs><marker id="q-arr" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0 L10 5 L0 10 z" style="fill: #5c60a8;" /></marker></defs>
      <template v-for="i in I" :key="'e' + i">
        <template v-for="j in I" :key="j">
          <path v-if="L[i][j] && i !== j" :d="edge(i, j)" marker-end="url(#q-arr)" style="stroke: #5c60a8; stroke-width: 2; fill: none;" />
          <circle v-if="L[i][j] && i === j" :cx="P[i].x" :cy="P[i].y - 26" r="11" style="stroke: #5c60a8; stroke-width: 2; fill: none;" />
        </template>
      </template>
      <g v-for="p in P" :key="p.id">
        <circle :cx="p.x" :cy="p.y" r="22" style="fill: #f3f4f6; stroke: #6b7280; stroke-width: 1.4;" />
        <text :x="p.x" :y="p.y + 4.5" text-anchor="middle" style="font-size: 12px; font-weight: 700; fill: #374151;">{{ t(p.id, p.ko) }}</text>
      </g>
      <text :x="GX + 1.5 * C" :y="GY - 34" text-anchor="middle" class="pg-tick">Likes(x, y): {{ t('row x likes column y', 'x행이 y열을 좋아함') }}</text>
      <text v-for="j in I" :key="'c' + j" :x="GX + j * C + C / 2" :y="GY - 8" text-anchor="middle" style="font-size: 11px; font-weight: 700; fill: currentColor;">{{ t(P[j].id, P[j].ko) }}</text>
      <text v-for="i in I" :key="'r' + i" :x="GX - 8" :y="GY + i * C + C / 2 + 4" text-anchor="end" style="font-size: 11px; font-weight: 700; fill: currentColor;">{{ t(P[i].id, P[i].ko) }}</text>
      <template v-for="i in I" :key="'g' + i">
        <g v-for="j in I" :key="j" :data-cell="i + '-' + j" style="cursor: pointer;" @click="toggle(i, j)">
          <rect :x="GX + j * C" :y="GY + i * C" :width="C" :height="C" :style="{ fill: L[i][j] ? '#5c60a8' : '#ffffff', stroke: '#6b7280', strokeWidth: 1 }" />
          <text :x="GX + j * C + C / 2" :y="GY + i * C + C / 2 + 4" text-anchor="middle" :style="{ fontSize: '12px', fontWeight: 700, fill: L[i][j] ? '#ffffff' : '#9aa0a6', pointerEvents: 'none' }">{{ L[i][j] ? 'T' : 'F' }}</text>
        </g>
      </template>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button class="ghost" @click="preset('cycle')">{{ t('Cycle', '순환') }}</button>
        <button class="ghost" @click="preset('star')">{{ t('Everyone likes Bin', '모두가 빈을 좋아함') }}</button>
        <button class="ghost" @click="preset('none')">{{ t('Nobody', '아무도 없음') }}</button>
        <button class="ghost" @click="preset('all')">{{ t('Everybody', '모두') }}</button>
      </div>
      <div class="pg-out">
        <div v-for="(s, i) in S" :key="i"><span><b style="color: inherit;">{{ s.f }}</b><br />{{ t(s.en, s.ko) }}</span><b :style="{ color: s.v ? '#4ba08f' : '#dc2626' }">{{ s.v ? t('true', '참') : t('false', '거짓') }}</b></div>
      </div>
      <div class="pg-note">{{ t('A model of first-order logic: the domain has three people, and the grid is the interpretation of the predicate Likes. Click a cell to change it, and watch which sentences are true in the model. Find a model in which the first sentence is true and the second is false. Can the second be true while the first is false?', '1차 논리의 모델입니다. 정의역에는 세 사람이 있고, 격자는 술어 Likes의 해석입니다. 칸을 클릭해서 바꾸면서 어느 문장이 이 모델에서 참인지 보세요. 첫째 문장이 참이고 둘째 문장이 거짓인 모델을 찾아보세요. 둘째가 참인데 첫째가 거짓일 수 있을까요?') }}</div>
    </div>
  </div>
</template>
