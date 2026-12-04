<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
const key = (x, y) => x + ',' + y
const SQ = []; for (let y = 4; y >= 1; y--) for (let x = 1; x <= 4; x++) SQ.push({ x, y, id: key(x, y) })
const adj = id => { const [x, y] = id.split(',').map(Number); return [[x - 1, y], [x + 1, y], [x, y - 1], [x, y + 1]].filter(([a, b]) => a >= 1 && a <= 4 && b >= 1 && b <= 4).map(([a, b]) => key(a, b)) }
const DEFAULT = { pits: ['1,3', '3,3', '4,2'], wumpus: '3,1', gold: '2,3' }
const world = ref(DEFAULT), visited = ref(['1,1']), dead = ref(''), reveal = ref(false)
function reset(w) { world.value = w; visited.value = ['1,1']; dead.value = ''; reveal.value = false }
function randomCave() {
  const free = SQ.map(s => s.id).filter(id => !['1,1', '1,2', '2,1'].includes(id))
  const pits = free.filter(() => Math.random() < 0.2)
  const rest = SQ.map(s => s.id).filter(id => id !== '1,1' && !pits.includes(id))
  const wumpus = rest.filter(id => !['1,2', '2,1'].includes(id))[Math.floor(Math.random() * (rest.length - 2))] || '4,4'
  const golds = rest.filter(id => id !== wumpus)
  reset({ pits, wumpus, gold: golds[Math.floor(Math.random() * golds.length)] })
}
const breeze = id => adj(id).some(n => world.value.pits.includes(n))
const stench = id => adj(id).includes(world.value.wumpus)
const isVisited = id => visited.value.includes(id)
const frontier = computed(() => SQ.map(s => s.id).filter(id => !isVisited(id) && adj(id).some(isVisited)))
// Model checking: enumerate every placement of pits on the frontier and every position of the wumpus,
// and keep the ones that agree with all percepts so far.
const know = computed(() => {
  const F = frontier.value, vis = visited.value
  let nModels = 0; const pitCount = {}; F.forEach(f => { pitCount[f] = 0 })
  for (let mask = 0; mask < (1 << F.length); mask++) {
    const pit = id => { const i = F.indexOf(id); return i >= 0 && ((mask >> i) & 1) === 1 }
    if (vis.every(v => breeze(v) === adj(v).some(pit))) { nModels++; F.forEach(f => { if (pit(f)) pitCount[f]++ }) }
  }
  const elsewhere = SQ.some(s => !isVisited(s.id) && !F.includes(s.id))
  const wCand = F.filter(f => vis.every(v => stench(v) === adj(v).includes(f)))
  const wElse = elsewhere && vis.every(v => !stench(v))
  const info = {}
  F.forEach(f => {
    const noPit = pitCount[f] === 0, surePit = pitCount[f] === nModels
    const noW = !wCand.includes(f), sureW = wCand.length === 1 && wCand[0] === f && !wElse
    info[f] = { noPit, surePit, noW, sureW, safe: noPit && noW, pits: pitCount[f] }
  })
  return { nModels, info, nSafe: F.filter(f => info[f].safe).length }
})
function visit(id) {
  if (dead.value || !frontier.value.includes(id)) return
  visited.value = [...visited.value, id]
  if (world.value.pits.includes(id)) dead.value = 'pit'
  else if (world.value.wumpus === id) dead.value = 'wumpus'
}
const gotGold = computed(() => !dead.value && isVisited(world.value.gold))
const status = computed(() => {
  if (dead.value === 'pit') return t('fell into a pit', '구덩이에 빠짐')
  if (dead.value === 'wumpus') return t('eaten by the wumpus', '웜퍼스에게 잡힘')
  if (gotGold.value) return t('found the gold', '금을 찾음')
  return know.value.nSafe ? t('a safe square is known', '안전한 칸이 있음') : t('no square is proved safe', '안전이 증명된 칸이 없음')
})
const C = 66, X0 = 88, Y0 = 8
const px = s => X0 + (s.x - 1) * C, py = s => Y0 + (4 - s.y) * C
function lines(s) {
  const id = s.id, out = []
  const show = reveal.value || dead.value
  if (isVisited(id)) {
    if (world.value.pits.includes(id)) out.push([t('Pit', '구덩이'), '#dc2626'])
    else if (world.value.wumpus === id) out.push([t('Wumpus', '웜퍼스'), '#dc2626'])
    else {
      if (breeze(id)) out.push([t('breeze', '미풍'), '#4a6fa5'])
      if (stench(id)) out.push([t('stench', '악취'), '#4ba08f'])
      if (world.value.gold === id) out.push([t('Gold', '금'), '#b08900'])
      if (!out.length) out.push(['–', '#9aa0a6'])
    }
    return out
  }
  if (show) {
    if (world.value.pits.includes(id)) out.push([t('Pit', '구덩이'), '#374151'])
    if (world.value.wumpus === id) out.push([t('Wumpus', '웜퍼스'), '#c2410c'])
    if (world.value.gold === id) out.push([t('Gold', '금'), '#b08900'])
    return out
  }
  const k = know.value.info[id]
  if (!k) return out
  if (k.safe) out.push([t('safe', '안전'), '#4ba08f'])
  else {
    if (k.surePit) out.push([t('pit!', '구덩이!'), '#dc2626'])
    else if (!k.noPit) out.push([t(`pit: ${k.pits}/${know.value.nModels}`, `구덩이 ${k.pits}/${know.value.nModels}`), '#6b7280'])
    if (k.sureW) out.push([t('wumpus!', '웜퍼스!'), '#dc2626'])
    else if (!k.noW) out.push([t('wumpus?', '웜퍼스?'), '#6b7280'])
  }
  return out
}
const fill = s => isVisited(s.id) ? '#eef2ff' : (know.value.info[s.id] && !reveal.value && !dead.value ? (know.value.info[s.id].safe ? '#ecfdf5' : '#fff7ed') : '#ffffff')
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 296">
      <g v-for="s in SQ" :key="s.id" :data-sq="s.id" :style="{ cursor: frontier.includes(s.id) && !dead ? 'pointer' : 'default' }" @click="visit(s.id)">
        <rect :x="px(s)" :y="py(s)" :width="C" :height="C" :style="{ fill: fill(s), stroke: '#6b7280', strokeWidth: 1 }" />
        <text v-for="(l, i) in lines(s)" :key="i" :x="px(s) + C / 2" :y="py(s) + C / 2 + 4 + (i - (lines(s).length - 1) / 2) * 15" text-anchor="middle" :style="{ fontSize: '11.5px', fontWeight: 700, fill: l[1], pointerEvents: 'none' }">{{ l[0] }}</text>
      </g>
      <text v-for="i in 4" :key="'x' + i" :x="X0 + (i - 1) * C + C / 2" :y="Y0 + 4 * C + 16" text-anchor="middle" class="pg-tick">{{ i }}</text>
      <text v-for="i in 4" :key="'y' + i" :x="X0 - 12" :y="Y0 + (4 - i) * C + C / 2 + 4" text-anchor="middle" class="pg-tick">{{ i }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button class="ghost" @click="reset(world)">{{ t('Restart', '다시 시작') }}</button>
        <button class="alt" @click="randomCave()">{{ t('New cave', '새 동굴') }}</button>
        <button class="ghost" @click="reset(DEFAULT)">{{ t('Lecture cave', '강의의 동굴') }}</button>
        <button class="ghost" @click="reveal = !reveal">{{ reveal ? t('Hide the cave', '동굴 숨기기') : t('Show the cave', '동굴 보기') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Visited squares', '방문한 칸') }}</span><b>{{ visited.length }}</b></div>
        <div><span>{{ t('Pit models that fit the percepts', '지각과 맞는 구덩이 모델') }}</span><b>{{ dead ? '–' : know.nModels }}</b></div>
        <div><span>{{ t('Squares proved safe', '안전이 증명된 칸') }}</span><b>{{ dead ? '–' : know.nSafe }}</b></div>
        <div><span>{{ t('Status', '상태') }}</span><b :style="{ color: dead ? '#dc2626' : '#4ba08f' }">{{ status }}</b></div>
      </div>
      <div class="pg-note">{{ t('Click a colored square next to a visited one to move there. The playground enumerates every placement of pits and of the wumpus on those squares that agrees with all percepts (model checking). "safe" means that no model has a pit or the wumpus there, so safety is entailed. "pit: 2/3" means that 2 of the 3 remaining models have a pit there. Try to reach the gold by entering proved-safe squares only. In some caves that is impossible.', '방문한 칸 옆의 색칠된 칸을 클릭하면 그 칸으로 이동합니다. Playground는 그 칸들에 구덩이와 웜퍼스를 놓는 모든 경우 중 지금까지의 지각과 맞는 것을 열거합니다(모델 점검). "안전"은 어떤 모델에서도 그 칸에 구덩이나 웜퍼스가 없다는 뜻, 즉 안전이 함축된다는 뜻입니다. "구덩이 2/3"은 남은 모델 3개 중 2개에서 그 칸에 구덩이가 있다는 뜻입니다. 안전이 증명된 칸으로만 이동해서 금까지 가 보세요. 그것이 불가능한 동굴도 있습니다.') }}</div>
    </div>
  </div>
</template>
