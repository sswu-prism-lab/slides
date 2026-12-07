<script setup lang="ts">
// AI융합개론 W12 · The Chinese room, played by the reader: follow a rule book over symbols you cannot read.
import { computed, ref } from 'vue'

const props = defineProps<{ lang?: string }>()
const t = (ko: string, en: string) => (props.lang === 'en' ? en : ko)

const rules = [
  { inp: '◆ ▲ ●', out: '■ ◆' },
  { inp: '▲ ▲ ◆', out: '● ■ ▲' },
  { inp: '● ◆', out: '▲ ●' },
  { inp: '■ ● ▲', out: '◆ ◆ ■' },
]
// rounds use rules 0, 2, 1; options are the outputs of all rules
const rounds = [0, 2, 1]
const meaning = [
  { qKo: '안녕하세요?', qEn: 'Hello, how are you?', aKo: '네, 잘 지내요.', aEn: 'I am fine, thank you.' },
  { qKo: '이름이 뭐예요?', qEn: 'What is your name?', aKo: '그건 비밀이에요.', aEn: 'That is a secret.' },
  { qKo: '오늘 날씨가 어때요?', qEn: 'How is the weather today?', aKo: '맑고 따뜻해요.', aEn: 'It is clear and warm.' },
]
const step = ref(0)
const wrong = ref(false)
const done = computed(() => step.value >= rounds.length)
const cur = computed(() => rules[rounds[Math.min(step.value, rounds.length - 1)]])
function pick(k: number) {
  if (rules[k].out === cur.value.out) {
    wrong.value = false
    step.value++
  } else wrong.value = true
}
function reset() {
  step.value = 0
  wrong.value = false
}
</script>

<template>
  <div class="pg">
    <div class="pg-title">{{ t('방 안의 사람이 되어 보기', 'Being the person in the room') }}</div>

    <div class="cr-grid">
      <div>
        <div class="pg-caption">{{ t('규칙 책', 'Rule book') }}</div>
        <table class="cr-rules">
          <thead><tr><th>{{ t('이런 쪽지가 들어오면', 'If this slip comes in') }}</th><th>{{ t('이 쪽지를 내보낸다', 'send out this slip') }}</th></tr></thead>
          <tbody>
            <tr v-for="(r, k) in rules" :key="k"><td class="sym">{{ r.inp }}</td><td class="sym">{{ r.out }}</td></tr>
          </tbody>
        </table>
      </div>
      <div>
        <div class="pg-caption">{{ t('방 안', 'Inside the room') }}</div>
        <template v-if="!done">
          <div class="cr-slip">{{ t('들어온 쪽지', 'Slip that came in') }} ({{ step + 1 }} / {{ rounds.length }}): <span class="sym big">{{ cur.inp }}</span></div>
          <div class="cr-ask">{{ t('규칙 책을 보고, 내보낼 쪽지를 고르세요.', 'Look at the rule book and choose the slip to send out.') }}</div>
          <div class="pg-controls">
            <button v-for="(r, k) in rules" :key="k" class="pg-btn sym" @click="pick(k)">{{ r.out }}</button>
          </div>
          <div v-if="wrong" class="cr-wrong">{{ t('규칙 책과 다릅니다. 다시 찾아보세요.', 'That does not match the rule book. Look again.') }}</div>
        </template>
        <template v-else>
          <div class="cr-ask"><b>{{ t('세 번 모두 규칙대로 답했습니다.', 'You answered by the rules all three times.') }}</b></div>
          <button class="pg-btn" @click="reset">{{ t('처음으로', 'Start over') }}</button>
        </template>
      </div>
    </div>

    <div v-if="done" class="pg-math cr-out">
      <div><b>{{ t('방 바깥에서 본 대화', 'The conversation as seen from outside the room') }}</b></div>
      <div v-for="(m, k) in meaning" :key="k">
        {{ t('바깥 사람', 'Outside') }}: {{ t(m.qKo, m.qEn) }} → {{ t('방', 'Room') }}: {{ t(m.aKo, m.aEn) }}
      </div>
      <div class="cr-q">{{ t('바깥 사람이 보기에 방은 말을 알아듣고 답했습니다. 그런데 당신은 이 대화를 이해했습니까?',
                              'To the person outside, the room understood and answered. But did you understand this conversation?') }}</div>
    </div>
    <div class="pg-note">
      {{ t('※ 기호와 그 뜻은 이 실험을 위해 지어낸 것입니다.', 'Note: the symbols and their meanings were invented for this experiment.') }}
    </div>
  </div>
</template>

<style scoped>
.cr-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 14px; margin: 8px 0; }
@media (max-width: 640px) { .cr-grid { grid-template-columns: 1fr; } }
.cr-rules { display: table; width: 100%; border-collapse: collapse; font-size: 13px; }
.cr-rules th, .cr-rules td { border: none; border-bottom: 1px solid var(--vp-c-divider); padding: 5px 8px; text-align: left; background: transparent; }
.cr-rules tr { background: transparent; border: none; }
.sym { font-family: var(--vp-font-family-mono); letter-spacing: 2px; }
.sym.big { font-size: 20px; font-weight: 700; margin-left: 6px; }
.cr-slip { font-size: 14px; margin: 6px 0; }
.cr-ask { font-size: 13px; margin: 6px 0; }
.cr-wrong { color: var(--pg-pos); font-size: 13px; }
.cr-out { font-family: var(--vp-font-family-base); }
.cr-q { margin-top: 6px; font-weight: 700; }
</style>
