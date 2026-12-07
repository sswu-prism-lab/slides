<script setup lang="ts">
// AI융합개론 W11 · How much memory do a model's weights take? memory = parameters × bits per parameter / 8.
import { computed, ref } from 'vue'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const sizes = [1, 3, 7, 13, 34, 70] // billions of parameters
const bitsList = [16, 8, 4]
const si = ref(2)
const bits = ref(16)
const params = computed(() => sizes[si.value])
const gb = computed(() => (params.value * bits.value) / 8) // 1e9 params × bits/8 bytes = that many GB
const devices = [
  { ko: '휴대전화', en: 'Phone', mem: 8 },
  { ko: '노트북', en: 'Laptop', mem: 16 },
  { ko: '고급 그래픽 카드 한 장', en: 'One high-end graphics card', mem: 24 },
  { ko: '서버용 가속기 한 장', en: 'One server accelerator', mem: 80 },
]
const MAXBAR = 140
const w = (v: number) => Math.min(100, (v / MAXBAR) * 100)
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('모델의 크기와 필요한 메모리', 'Model size and the memory it needs') }}</div>

    <div class="pg-controls">
      <label>
        {{ t('매개변수 수', 'parameters') }}
        <input v-model.number="si" type="range" min="0" :max="sizes.length - 1" step="1" />
        <span class="pg-val">{{ params }}{{ t('0억 개', ' billion') }}</span>
      </label>
      <label>
        {{ t('매개변수 하나에 쓰는 비트 수', 'bits per parameter') }}
        <select v-model.number="bits">
          <option v-for="b in bitsList" :key="b" :value="b">{{ b }}</option>
        </select>
      </label>
    </div>

    <div class="pg-math">
      <div>{{ params }} × 10⁹ {{ t('개', 'parameters') }} × {{ bits }} {{ t('비트', 'bits') }} ÷ 8 = <b>{{ gb.toFixed(1) }} GB</b></div>
    </div>

    <table class="sz">
      <tbody>
        <tr>
          <td><b>{{ t('이 모델의 가중치', 'This model\'s weights') }}</b></td>
          <td><div class="bar-wrap"><div class="bar model" :style="{ width: w(gb) + '%' }"></div></div><span class="mono">{{ gb.toFixed(1) }} GB</span></td>
          <td></td>
        </tr>
        <tr v-for="(d, k) in devices" :key="k">
          <td>{{ t(d.ko, d.en) }}</td>
          <td><div class="bar-wrap"><div class="bar dev" :style="{ width: w(d.mem) + '%' }"></div></div><span class="mono">{{ d.mem }} GB</span></td>
          <td :class="gb <= d.mem ? 'yes' : 'no'">{{ gb <= d.mem ? t('들어간다', 'fits') : t('안 들어간다', 'does not fit') }}</td>
        </tr>
      </tbody>
    </table>
    <div class="pg-note">
      {{ t('가중치를 올려 두는 데 필요한 양만 계산한 것입니다. 실제로 실행하려면 이보다 더 필요합니다. 기기의 메모리 크기는 대표적인 예이며 제품마다 다릅니다.',
           'This counts only what is needed to hold the weights. Actually running the model takes more. The device memory sizes are typical examples and vary by product.') }}
    </div>
  </div>
</template>

<style scoped>
.sz { display: table; width: 100%; border-collapse: collapse; font-size: 13px; margin: 6px 0; }
.sz td { border: none; border-bottom: 1px solid var(--vp-c-divider); padding: 5px 8px; background: transparent; }
.sz tr { background: transparent; border: none; }
.mono { font-family: var(--vp-font-family-mono); font-variant-numeric: tabular-nums; }
.bar-wrap { display: inline-block; width: 150px; max-width: 30vw; height: 12px; background: var(--vp-c-bg); border: 1px solid var(--vp-c-divider); border-radius: 6px; overflow: hidden; vertical-align: middle; margin-right: 8px; }
.bar { height: 100%; transition: width 0.12s; }
.bar.model { background: var(--pg-accent); }
.bar.dev { background: var(--vp-c-text-3); }
.yes { color: var(--pg-accent); font-weight: 700; }
.no { color: var(--pg-pos); }
</style>
