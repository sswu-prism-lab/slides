<script setup>
import { ref, computed } from 'vue'
import './pg.css'
const props = defineProps({ lang: { type: String, default: 'en' } })
const t = (en, ko) => (props.lang === 'ko' ? ko : en)
// Fuel-gauge network: B (battery) -> G (gauge) <- F (fuel). obs: -1 unobserved, 0 or 1 observed.
const obs = ref({ B: -1, F: -1, G: -1 })
const pB = 0.9, pF = 0.9, pG = { '11': 0.8, '10': 0.2, '01': 0.2, '00': 0.1 }   // p(G=1 | B, F)
const post = computed(() => {
  const m = { B: 0, F: 0, G: 0 }; let Z = 0
  for (const B of [0, 1]) for (const F of [0, 1]) for (const G of [0, 1]) {
    const o = obs.value; if ((o.B >= 0 && o.B !== B) || (o.F >= 0 && o.F !== F) || (o.G >= 0 && o.G !== G)) continue
    const g1 = pG['' + B + F], p = (B ? pB : 1 - pB) * (F ? pF : 1 - pF) * (G ? g1 : 1 - g1)
    Z += p; if (!B) m.B += p; if (!F) m.F += p; if (!G) m.G += p
  }
  return { B: m.B / Z, F: m.F / Z, G: m.G / Z }
})
const nodes = [{ id: 'B', x: 110, y: 70 }, { id: 'F', x: 330, y: 70 }, { id: 'G', x: 220, y: 210 }]
const name = id => ({ B: t('Battery', '배터리'), F: t('Fuel', '연료'), G: t('Gauge', '계기판') }[id])
const cycle = id => { const v = obs.value[id]; obs.value = { ...obs.value, [id]: v === -1 ? 0 : v === 0 ? 1 : -1 } }
const label = v => (v === -1 ? t('unobserved', '미관측') : v === 0 ? t('observed = 0', '관측 = 0') : t('observed = 1', '관측 = 1'))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <line x1="128" y1="100" x2="193" y2="176" stroke="currentColor" stroke-width="1.6" /><polygon points="198,182 187.1,176.9 194.7,170.4" fill="currentColor" />
      <line x1="312" y1="100" x2="247" y2="176" stroke="currentColor" stroke-width="1.6" /><polygon points="242,182 245.3,170.4 252.9,176.9" fill="currentColor" />
      <g v-for="n in nodes" :key="n.id" @click="cycle(n.id)" style="cursor: pointer">
        <circle :cx="n.x" :cy="n.y" r="34" :fill="obs[n.id] === -1 ? 'none' : (obs[n.id] ? '#4ba08f' : '#5c60a8')" style="fill-opacity:0.85" stroke="currentColor" stroke-width="1.8" />
        <text :x="n.x" :y="n.y - 3" text-anchor="middle" style="font-size:15px; font-weight:700" :fill="obs[n.id] === -1 ? 'currentColor' : '#fff'">{{ n.id }}{{ obs[n.id] === -1 ? '' : ' = ' + obs[n.id] }}</text>
        <text :x="n.x" :y="n.y + 14" text-anchor="middle" style="font-size:10px" :fill="obs[n.id] === -1 ? 'currentColor' : '#fff'">{{ name(n.id) }}</text>
        <text class="pg-tick" :x="n.x" :y="n.id === 'G' ? n.y + 50 : n.y - 42" text-anchor="middle">{{ label(obs[n.id]) }}</text>
      </g>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-btns">
        <button @click="obs = { B: -1, F: -1, G: 0 }">G = 0</button>
        <button class="alt" @click="obs = { B: 0, F: -1, G: 0 }">G = 0, B = 0</button>
        <button class="ghost" @click="obs = { B: -1, F: -1, G: -1 }">{{ t('Reset', '초기화') }}</button>
      </div>
      <div class="pg-out">
        <div><span>p(F = 0 | {{ t('evidence', '관측') }}) — {{ t('tank empty', '연료 없음') }}</span><b>{{ post.F.toFixed(3) }}</b></div>
        <div><span>p(B = 0 | {{ t('evidence', '관측') }}) — {{ t('battery flat', '배터리 방전') }}</span><b>{{ post.B.toFixed(3) }}</b></div>
        <div><span>p(G = 0 | {{ t('evidence', '관측') }}) — {{ t('gauge reads empty', '계기판 0') }}</span><b>{{ post.G.toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">{{ t('Click a node to cycle unobserved → 0 → 1. Seeing G = 0 raises p(F = 0) from 0.1 to 0.257. Learning that the battery is flat lowers it to 0.111: the flat battery explains the reading away.', '노드를 클릭하면 미관측 → 0 → 1 순으로 바뀝니다. G = 0을 보면 p(F = 0)이 0.1에서 0.257로 오릅니다. 배터리가 방전된 것을 알면 0.111로 내려갑니다. 방전된 배터리가 계기판 값을 설명해 버리기 때문입니다.') }}</div>
    </div>
  </div>
</template>
