<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin, path } from './pgutil.js'
// 배치 내 음성의 두 얼굴 (책 22.2.2항): 천장 log B 와 앵커당 기대 거짓 음성 (B - 1) / C.
const lb = ref(8), lc = ref(Math.log10(10))
const B = computed(() => Math.round(2 ** lb.value)), C = computed(() => Math.round(10 ** lc.value))
const fn = b => (b - 1) / C.value
const sx = lin(3, 15, 48, 428), sy = lin(-4, 4, 268, 20)
const curve = computed(() => path(Array.from({ length: 121 }, (_, i) => { const e = 3 + 12 * i / 120; return [sx(e), sy(Math.max(-4, Math.min(4, Math.log10(fn(2 ** e)))))] })))
const fmt = v => v >= 1e6 ? (v / 1e6).toFixed(1) + '백만' : v >= 1e4 ? (v / 1e4).toFixed(1) + '만' : v >= 100 ? Math.round(v).toString() : v >= 1 ? v.toFixed(1) : v.toFixed(3)
const verdict = computed(() => fn(B.value) > 3 ? '완화가 필요합니다' : fn(B.value) > 1 ? '경계입니다' : '거짓 음성이 드뭅니다')
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M48 20 V268 H428" />
      <rect x="48" :y="sy(4)" width="380" :height="sy(0) - sy(4)" fill="#c2410c" fill-opacity="0.07" />
      <path :d="`M48 ${sy(0)} H428`" stroke="#c2410c" stroke-width="1.2" stroke-dasharray="5 4" />
      <path :d="curve" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <circle :cx="sx(lb)" :cy="sy(Math.max(-4, Math.min(4, Math.log10(fn(B)))))" r="6" fill="#c2410c" />
      <text v-for="e in [3, 6, 9, 12, 15]" :key="e" class="pg-tick" :x="sx(e)" y="282" text-anchor="middle">{{ 2 ** e }}</text>
      <text v-for="e in [-4, -2, 0, 2, 4]" :key="e" class="pg-tick" x="44" :y="sy(e) + 3" text-anchor="end">{{ e === 0 ? '1' : '10^' + e }}</text>
      <text class="pg-tick" x="426" y="296" text-anchor="end">배치 크기 B (로그 눈금)</text>
      <text class="pg-tick" x="54" y="32">앵커 하나당 기대 거짓 음성 (B − 1) / C</text>
      <text class="pg-tick" x="426" :y="sy(0) - 5" text-anchor="end" fill="#c2410c">1개</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>배치 크기 B</span><b>{{ B }}</b></label><input type="range" min="3" max="15" step="1" v-model.number="lb" /></div>
      <div class="pg-row"><label><span>개념의 수 C (로그 눈금)</span><b>{{ fmt(C) }}</b></label><input type="range" min="1" max="7" step="0.05" v-model.number="lc" /></div>
      <div class="pg-out">
        <div><span>앵커당 기대 거짓 음성</span><b>{{ fmt(fn(B)) }}</b></div>
        <div><span>배치 전체의 거짓 음성 쌍</span><b>{{ fmt(B * (B - 1) / C) }}</b></div>
        <div><span>상호정보의 천장 log B</span><b>{{ Math.log(B).toFixed(2) }}내트</b></div>
        <div><span>판정</span><b>{{ verdict }}</b></div>
      </div>
      <div class="pg-note">처음 값은 22.2.5항의 설정입니다(배치 256, 클래스 10: 25.5개, 6,528쌍). 배치를 키우면 천장은 로그로 오르고 거짓 음성은 선형으로 늡니다. 개념 수를 백만으로 올리면 배치 32768도 붉은 영역 아래에 있습니다. 판정의 문턱(1과 3)은 어림입니다.</div>
    </div>
  </div>
</template>
