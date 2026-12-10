import { ref, onBeforeUnmount, type Ref } from 'vue'

// Tiny "step / play / reset" controller shared by the playground components.
// `last` returns the index of the final step (it may change with the settings).
export function usePlayer(last: () => number, intervalMs = 700) {
  const step: Ref<number> = ref(0)
  const playing = ref(false)
  let timer: ReturnType<typeof setInterval> | null = null

  function stop() {
    playing.value = false
    if (timer) {
      clearInterval(timer)
      timer = null
    }
  }
  function next() {
    if (step.value < last()) step.value++
    else stop()
  }
  function prev() {
    stop()
    if (step.value > 0) step.value--
  }
  function reset() {
    stop()
    step.value = 0
  }
  function toggle() {
    if (playing.value) return stop()
    if (step.value >= last()) step.value = 0
    playing.value = true
    timer = setInterval(next, intervalMs)
  }
  onBeforeUnmount(stop)
  return { step, playing, next, prev, reset, toggle, stop }
}

export const fmt = (v: number, d = 3) => {
  if (!Number.isFinite(v)) return String(v)
  const s = v.toFixed(d)
  return s.replace(/^-0(\.0+)?$/, '0$1')
}
// compact: drop trailing zeros ("2.500" -> "2.5", "3.000" -> "3")
export const num = (v: number, d = 3) => {
  if (!Number.isFinite(v)) return String(v)
  return String(parseFloat(v.toFixed(d)))
}
// parenthesise negatives inside products: 3·(-2)
export const par = (v: number, d = 3) => (v < 0 ? `(${num(v, d)})` : num(v, d))
