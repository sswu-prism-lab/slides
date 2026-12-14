<script setup>
import { ref, computed } from 'vue'
import './pg.css'
// KV 캐시 (책 식 54.5): M = 2 n_l n_ctx h_kv d_h (b / 8) B. 처음 값은 예제 54.6.1 (n_l = 32, d = 4096, 헤드 32, fp16, 문맥 4096, 예산 60 GB).
const nl = ref(32), ld = ref(12), lctx = ref(12), bits = ref(16), heads = 32, groups = ref(32), budget = ref(60)
const d = computed(() => 2 ** ld.value), ctx = computed(() => 2 ** lctx.value)
const per = computed(() => 2 * nl.value * ctx.value * (groups.value / heads) * d.value * bits.value / 8 / 1e9)
const seqs = computed(() => Math.floor(budget.value / per.value))
const base = computed(() => 2 * nl.value * ctx.value * d.value * 2 / 1e9)
const dots = computed(() => Math.min(seqs.value, 240))
</script>

<template>
  <div class="pg">
    <svg viewBox="0 0 440 300">
      <text class="pg-tick" x="20" y="22">캐시 예산에 들어가는 시퀀스 (칸 하나가 시퀀스 하나{{ seqs > 240 ? ', 240개까지만 그림' : '' }})</text>
      <rect v-for="i in dots" :key="i" :x="20 + ((i - 1) % 24) * 16.6" :y="32 + Math.floor((i - 1) / 24) * 16.6" width="14.6" height="14.6" rx="2" style="fill: #4ba08f; opacity: 0.85" />
      <rect x="20" y="216" width="400" height="20" style="fill: #9aa0a6; opacity: 0.25" />
      <rect x="20" y="216" :width="Math.min(400, 400 * per / base)" height="20" style="fill: #5c60a8; opacity: 0.85" />
      <text class="pg-tick" x="20" y="252">시퀀스 하나의 캐시: 표준 다중 헤드 fp16의 {{ (100 * per / base).toFixed(0) }}%</text>
    </svg>
    <div class="pg-ctrl">
      <div class="pg-row"><label><span>층 수</span><b>{{ nl }}</b></label><input type="range" min="8" max="64" step="4" v-model.number="nl" /></div>
      <div class="pg-row"><label><span>모델 폭 d</span><b>{{ d }}</b></label><input type="range" min="9" max="13" step="1" v-model.number="ld" /></div>
      <div class="pg-row"><label><span>문맥 길이</span><b>{{ ctx }}</b></label><input type="range" min="9" max="17" step="1" v-model.number="lctx" /></div>
      <div class="pg-row"><label><span>캐시 예산 (GB)</span><b>{{ budget }}</b></label><input type="range" min="10" max="200" step="5" v-model.number="budget" /></div>
      <div class="pg-btns">
        <button v-for="g in [32, 8, 1]" :key="g" :class="{ ghost: groups !== g }" @click="groups = g">{{ g === 32 ? '다중 헤드' : g === 8 ? '그룹 질의 (8)' : '다중 질의 (1)' }}</button>
        <button v-for="b in [16, 8, 4]" :key="'b' + b" class="alt" :class="{ ghost: bits !== b }" @click="bits = b">{{ b }}비트</button>
      </div>
      <div class="pg-out">
        <div><span>시퀀스 하나의 캐시</span><b>{{ per.toFixed(2) }} GB</b></div>
        <div><span>동시 시퀀스 수</span><b>{{ seqs }}</b></div>
      </div>
      <div class="pg-note">처음 값은 예제 54.6.1입니다(2.15 GB, 27개). 그룹 질의로 바꾸면 0.54 GB, 111개입니다. 문맥을 두 배로 늘리면 동시 시퀀스가 절반이 됩니다. 캐시는 문맥, 층 수, 동시 시퀀스 수에 각각 선형입니다. 비트 수를 줄이는 것과 토큰을 버리는 것은 품질에 미치는 영향이 다릅니다.</div>
    </div>
  </div>
</template>
