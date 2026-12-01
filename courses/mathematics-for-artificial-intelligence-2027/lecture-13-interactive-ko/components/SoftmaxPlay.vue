<script setup lang="ts">
// Softmax turns three scores (logits) into probabilities; cross-entropy scores them.
import { computed, reactive, ref } from 'vue'
import { fmt } from '../playground/usePlayer'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const z = reactive([2, 1, 0])
const target = ref(0)
const ez = computed(() => z.map((v) => Math.exp(v)))
const sum = computed(() => ez.value.reduce((s, v) => s + v, 0))
const p = computed(() => ez.value.map((v) => v / sum.value))
const loss = computed(() => -Math.log(p.value[target.value]))
const grad = computed(() => p.value.map((v, k) => v - (k === target.value ? 1 : 0)))
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('소프트맥스와 교차 엔트로피', 'Softmax and cross-entropy') }}</div>

    <table class="sm">
      <thead>
        <tr>
          <th>{{ t('클래스', 'class') }} k</th>
          <th>{{ t('점수(로짓) z', 'score (logit) z') }}</th>
          <th>e^z</th>
          <th>{{ t('확률 p = e^z / Σe^z', 'probability p = e^z / Σe^z') }}</th>
          <th>{{ t('정답', 'target') }}</th>
          <th>∂L/∂z = p − y</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="k in [0, 1, 2]" :key="k">
          <td>{{ k }}</td>
          <td>
            <input v-model.number="z[k]" type="range" min="-4" max="4" step="0.1" />
            <span class="pg-val">{{ fmt(z[k], 1) }}</span>
          </td>
          <td class="mono">{{ fmt(ez[k], 3) }}</td>
          <td>
            <div class="bar-wrap"><div class="bar" :class="{ hit: k === target }" :style="{ width: p[k] * 100 + '%' }"></div></div>
            <span class="mono">{{ fmt(p[k], 3) }}</span>
          </td>
          <td><input v-model="target" type="radio" :value="k" /></td>
          <td class="mono grad">{{ fmt(grad[k], 3) }}</td>
        </tr>
      </tbody>
    </table>

    <div class="pg-math">
      <div>Σ e^z = {{ fmt(ez[0], 3) }} + {{ fmt(ez[1], 3) }} + {{ fmt(ez[2], 3) }} = {{ fmt(sum, 3) }}</div>
      <div>L = −ln p[{{ target }}] = −ln({{ fmt(p[target], 3) }}) = {{ fmt(loss, 4) }}</div>
    </div>
    <div class="pg-note">
      {{ t('정답 클래스의 점수를 올리면 손실이 0에 가까워지고, 내리면 손실이 급격히 커집니다. 세 점수에 같은 수를 더해도 확률은 변하지 않습니다.',
           'Raising the score of the target class drives the loss toward 0; lowering it makes the loss blow up. Adding the same constant to all three scores leaves the probabilities unchanged.') }}
    </div>
  </div>
</template>

<style scoped>
.sm {
  display: table;
  width: 100%;
  margin: 6px 0;
  border-collapse: collapse;
  font-size: 13px;
}
.sm th,
.sm td {
  border: none;
  border-bottom: 1px solid var(--vp-c-divider);
  padding: 5px 8px;
  text-align: left;
  background: transparent;
  white-space: nowrap;
}
.sm tr {
  background: transparent;
  border: none;
}
.sm input[type='range'] {
  width: 110px;
  vertical-align: middle;
  accent-color: var(--vp-c-brand-1);
}
.mono {
  font-family: var(--vp-font-family-mono);
  font-variant-numeric: tabular-nums;
}
.bar-wrap {
  display: inline-block;
  width: 120px;
  height: 12px;
  background: var(--vp-c-bg);
  border: 1px solid var(--vp-c-divider);
  border-radius: 6px;
  overflow: hidden;
  vertical-align: middle;
  margin-right: 8px;
}
.bar {
  height: 100%;
  background: var(--vp-c-brand-1);
  transition: width 0.15s;
}
.bar.hit {
  background: var(--pg-accent);
}
.grad {
  color: var(--pg-grad);
  font-weight: 700;
}
</style>
