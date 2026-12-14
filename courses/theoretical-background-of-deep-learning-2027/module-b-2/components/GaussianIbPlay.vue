<script setup>
import { ref, computed } from 'vue'
import './pg.css'
import { lin } from './pgutil.js'
// 가우시안 정보 병목의 폐형식 (책 정리 37.3.1, 연습 37.3.1). 정준상관은 책 37.3.5항의 (0.95, 0.80, 0.55, 0.25).
const RHO = [0.95, 0.80, 0.55, 0.25], e = ref(0.544)
const beta = computed(() => 10 ** e.value)
const u = (b, r) => Math.max(0, (b * r * r - 1) / (r * r * (b - 1)))
const ixt = b => RHO.reduce((s, r) => s - 0.5 * Math.log(1 - u(b, r)), 0)
const ity = b => RHO.reduce((s, r) => s - 0.5 * Math.log(1 - r * r * u(b, r)), 0)
const total = RHO.reduce((s, r) => s - 0.5 * Math.log(1 - r * r), 0)
const sx = lin(0, 6, 40, 430), sy = lin(0, 2, 276, 14)
const curve = (() => { let s = 'M' + sx(0) + ' ' + sy(0) + ' '; for (let i = 1; i <= 400; i++) { const b = 10 ** (4 * i / 400); if (b <= 1.0001) continue; const x = ixt(b); if (x > 6) break; s += 'L' + sx(x).toFixed(1) + ' ' + sy(ity(b)).toFixed(1) + ' ' } return s })()
const kinks = RHO.map(r => { const b = 1 / (r * r) + 1e-9; return [ixt(b), ity(b), 1 / (r * r)] })
const on = computed(() => RHO.filter(r => beta.value > 1 / (r * r)).length)
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <path class="pg-axis" d="M40 14 V276 H430" />
      <path :d="`M40 ${sy(total)} H430`" stroke="#9aa0a6" stroke-width="1" stroke-dasharray="5 4" />
      <text class="pg-tick" x="426" :y="sy(total) - 5" text-anchor="end">천장 I(X;Y) = {{ total.toFixed(4) }}</text>
      <path :d="curve" fill="none" stroke="#5c60a8" stroke-width="2.2" />
      <circle v-for="(k, i) in kinks" :key="i" :cx="sx(k[0])" :cy="sy(k[1])" r="3.5" fill="#4ba08f" />
      <circle :cx="sx(Math.min(ixt(beta), 6))" :cy="sy(ity(beta))" r="6" fill="#c2410c" />
      <text class="pg-tick" x="426" y="268" text-anchor="end">I(X;T) (내트)</text><text class="pg-tick" x="46" y="24">I(T;Y) (내트)</text>
      <text v-for="v in [0, 2, 4, 6]" :key="v" class="pg-tick" :x="sx(v)" y="290" text-anchor="middle">{{ v }}</text>
      <text v-for="v in [0.5, 1, 1.5]" :key="'y' + v" class="pg-tick" x="36" :y="sy(v) + 3" text-anchor="end">{{ v }}</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>교환 계수 β (식 37.10, 로그 눈금)</span><b>{{ beta.toFixed(beta < 10 ? 3 : 1) }}</b></label><input type="range" min="0.005" max="2.7" step="0.005" v-model.number="e" /></div>
      <div class="pg-out">
        <div><span>켜진 방향의 수</span><b>{{ on }} / 4</b></div>
        <div><span>I(X;T)</span><b>{{ ixt(beta).toFixed(3) }}</b></div>
        <div><span>I(T;Y)</span><b>{{ ity(beta).toFixed(3) }}</b></div>
        <div><span>I(T;Y) / I(X;Y)</span><b>{{ (100 * ity(beta) / total).toFixed(1) }}%</b></div>
        <div v-for="(k, i) in kinks" :key="i"><span>방향 {{ i + 1 }} (ρ = {{ RHO[i].toFixed(2) }})의 임계 β</span><b>{{ k[2].toFixed(3) }}</b></div>
      </div>
      <div class="pg-note">초록 점은 새 방향이 켜지는 자리이고 곡선의 기울기가 거기서 꺾입니다. β가 1.108보다 작으면 원점에 머뭅니다. β를 키우면 천장에 다가가지만 I(X;T)는 끝없이 커집니다.</div>
    </div>
  </div>
</template>
