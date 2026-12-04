<script setup>
import { ref, computed, watch } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// Definite clauses about a car. Base symbols can be switched on and off as facts.
const N = {
  Battery: { x: 62, y: 44 }, Key: { x: 62, y: 104 }, Power: { x: 186, y: 74 }, Fuel: { x: 186, y: 150 },
  EngineRuns: { x: 304, y: 120 }, GearDrive: { x: 304, y: 200 }, Moves: { x: 388, y: 262 },
  Lights: { x: 304, y: 34 }, Night: { x: 62, y: 262 }, Visible: { x: 200, y: 262 },
}
const RULES = [[['Battery', 'Key'], 'Power'], [['Power', 'Fuel'], 'EngineRuns'], [['EngineRuns', 'GearDrive'], 'Moves'], [['Power'], 'Lights'], [['Lights', 'Night'], 'Visible']]
const BASE = ['Battery', 'Key', 'Fuel', 'GearDrive', 'Night']
const on = ref({ Battery: true, Key: true, Fuel: true, GearDrive: true, Night: false })
const step = ref(0)
const facts = computed(() => BASE.filter(b => on.value[b]))
// Run forward chaining once and keep a snapshot after every symbol taken from the agenda.
const trace = computed(() => {
  const count = RULES.map(r => r[0].length); const inferred = []; const agenda = [...facts.value]
  const snaps = [{ cur: null, count: [...count], inferred: [], agenda: [...agenda], fired: [] }]
  while (agenda.length) {
    const p = agenda.shift(); if (inferred.includes(p)) continue
    inferred.push(p); const fired = []
    RULES.forEach((r, i) => { if (r[0].includes(p)) { count[i]--; if (count[i] === 0) { agenda.push(r[1]); fired.push(i) } } })
    snaps.push({ cur: p, count: [...count], inferred: [...inferred], agenda: [...agenda], fired })
  }
  return snaps
})
watch(facts, () => { step.value = 0 })
const last = computed(() => trace.value.length - 1)
const cur = computed(() => trace.value[Math.min(step.value, last.value)])
const known = id => cur.value.inferred.includes(id)
const queued = id => cur.value.agenda.includes(id)
const mid = r => { const a = r[0].map(p => N[p]); return { x: (a.reduce((s, p) => s + p.x, 0) / a.length + N[r[1]].x) / 2, y: (a.reduce((s, p) => s + p.y, 0) / a.length + N[r[1]].y) / 2 } }
const yes = b => (b ? t('entailed', '함축됨') : t('not derived', '유도되지 않음'))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <g v-for="(r, i) in RULES" :key="'r' + i">
        <path v-for="p in r[0]" :key="p" :d="`M${N[p].x} ${N[p].y} L${mid(r).x} ${mid(r).y}`" :style="{ stroke: known(p) ? '#5c60a8' : '#9aa0a6', strokeWidth: known(p) ? 2.4 : 1.4, fill: 'none' }" />
        <path :d="`M${mid(r).x} ${mid(r).y} L${N[r[1]].x} ${N[r[1]].y}`" :style="{ stroke: cur.count[i] === 0 ? '#5c60a8' : '#9aa0a6', strokeWidth: cur.count[i] === 0 ? 2.4 : 1.4, fill: 'none', strokeDasharray: cur.count[i] === 0 ? 'none' : '4 3' }" />
        <circle :cx="mid(r).x" :cy="mid(r).y" r="10" :style="{ fill: cur.count[i] === 0 ? '#5c60a8' : '#ffffff', stroke: cur.fired.includes(i) ? '#c2410c' : '#6b7280', strokeWidth: cur.fired.includes(i) ? 3 : 1.4 }" />
        <text :x="mid(r).x" :y="mid(r).y + 4" text-anchor="middle" :style="{ fontSize: '11px', fontWeight: 700, fill: cur.count[i] === 0 ? '#ffffff' : '#374151' }">{{ cur.count[i] }}</text>
      </g>
      <g v-for="(n, id) in N" :key="id" :data-sym="id" :style="{ cursor: BASE.includes(id) ? 'pointer' : 'default' }" @click="BASE.includes(id) && (on = { ...on, [id]: !on[id] })">
        <rect :x="n.x - 40" :y="n.y - 13" width="80" height="26" rx="7" :style="{ fill: known(id) ? '#5c60a8' : (queued(id) ? '#fde68a' : '#f3f4f6'), stroke: cur.cur === id ? '#c2410c' : (BASE.includes(id) && on[id] ? '#4ba08f' : '#6b7280'), strokeWidth: cur.cur === id ? 3.5 : (BASE.includes(id) && on[id] ? 2.5 : 1.2) }" />
        <text :x="n.x" :y="n.y + 4" text-anchor="middle" :style="{ fontSize: '11.5px', fontWeight: 700, fill: known(id) ? '#ffffff' : '#374151', pointerEvents: 'none' }">{{ id }}</text>
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button :disabled="step >= last" @click="step = Math.min(last, step + 1)">{{ t('Step', '한 단계') }}</button>
        <button @click="step = last">{{ t('Run to the end', '끝까지 실행') }}</button>
        <button class="ghost" @click="step = 0">{{ t('Reset', '초기화') }}</button>
      </div>
      <div class="pg-out">
        <div><span>{{ t('Step', '단계') }}</span><b>{{ Math.min(step, last) }} / {{ last }}</b></div>
        <div><span>{{ t('Taken from the agenda', '의제에서 꺼낸 기호') }}</span><b>{{ cur.cur || '–' }}</b></div>
        <div><span>{{ t('Agenda', '의제') }}</span><b>{{ cur.agenda.join(', ') || '–' }}</b></div>
        <div><span>{{ t('Known symbols', '알려진 기호') }}</span><b>{{ cur.inferred.length }}</b></div>
        <div><span>Moves</span><b :style="{ color: known('Moves') ? '#4ba08f' : '#6b7280' }">{{ yes(known('Moves')) }}</b></div>
        <div><span>Visible</span><b :style="{ color: known('Visible') ? '#4ba08f' : '#6b7280' }">{{ yes(known('Visible')) }}</b></div>
      </div>
      <div class="pg-note">{{ t('Forward chaining on the car knowledge base. Each circle is a rule, and its number is the count of premises that are not yet known. Yellow symbols wait in the agenda, and purple symbols are known. Click one of the five base symbols (Battery, Key, Fuel, GearDrive, Night) to add or remove it as a fact, then step through the algorithm. What happens without Key? What is needed for Visible?', '자동차 지식 베이스에서의 전방 연쇄입니다. 원 하나가 규칙 하나이고, 원 안의 수는 아직 알려지지 않은 전제의 개수입니다. 노란 기호는 의제에서 기다리는 중이고, 보라색 기호는 알려진 것입니다. 기본 기호 다섯 개(Battery, Key, Fuel, GearDrive, Night)를 클릭해서 사실로 넣거나 빼고, 알고리즘을 한 단계씩 실행해 보세요. Key가 없으면 어떻게 될까요? Visible에는 무엇이 필요할까요?') }}</div>
    </div>
  </div>
</template>
