<script setup>
import { ref } from 'vue'

// side: 코드(왼쪽)와 실행 결과(오른쪽)를 나란히 배치한다. 긴 코드는 코드 영역 안에서 스크롤된다.
defineProps({ side: { type: Boolean, default: false } })

const codeEl = ref(null)
const output = ref('')
const running = ref(false)
const pyodideReady = ref(false)
let pyodide = null

async function ensurePyodide() {
  if (pyodide) return pyodide

  if (!window.loadPyodide) {
    await new Promise((resolve, reject) => {
      const script = document.createElement('script')
      script.src = 'https://cdn.jsdelivr.net/pyodide/v0.26.1/full/pyodide.js'
      script.onload = resolve
      script.onerror = () => reject(new Error('Failed to load Pyodide script'))
      document.head.appendChild(script)
    })
  }

  pyodide = await window.loadPyodide({
    indexURL: 'https://cdn.jsdelivr.net/pyodide/v0.26.1/full/',
  })
  await pyodide.loadPackage('numpy')
  pyodideReady.value = true
  return pyodide
}

async function run() {
  if (running.value) return
  running.value = true
  output.value = pyodideReady.value ? '' : '⏳ Loading Python runtime (only needed once)...'

  try {
    const py = await ensurePyodide()
    const code = codeEl.value ? codeEl.value.textContent.trim() : ''

    let buffer = ''
    py.setStdout({
      batched: (s) => {
        buffer += s + '\n'
        output.value = buffer
      },
    })
    py.setStderr({
      batched: (s) => {
        buffer += s + '\n'
        output.value = buffer
      },
    })

    await py.runPythonAsync(code)
  } catch (e) {
    output.value += '\n[Error] ' + e.message
  } finally {
    running.value = false
  }
}
</script>

<template>
  <div class="py-runner" :class="{ side }">
    <div ref="codeEl" class="py-runner-code"><slot /></div>
    <div class="py-runner-panel">
      <button class="py-runner-btn" :disabled="running" @click="run">
        {{ running ? (pyodideReady ? 'Running…' : 'Loading Python…') : '▶ Run' }}
      </button>
      <pre v-if="output" class="py-runner-output">{{ output }}</pre>
    </div>
  </div>
</template>

<style scoped>
.py-runner {
  text-align: left;
  margin: 0 auto;
  width: 85%;
}
.py-runner.side {
  width: 100%;
  display: grid;
  grid-template-columns: minmax(0, 1.55fr) minmax(0, 1fr);
  column-gap: 0.8rem;
  align-items: start;
}
.py-runner-code {
  font-size: 0.6em;
}
.py-runner.side .py-runner-code {
  max-height: 25rem;
  overflow: auto;
  font-size: 0.56em;
}
.py-runner-code :deep(pre),
.py-runner-code :deep(code) {
  font-size: 1.0em !important;
  line-height: 1.1 !important;
}
.py-runner-code :deep(.slidev-code-wrapper) {
  margin: 0 !important;
}
.py-runner-btn {
  background: #4ba08f;
  color: white;
  border: none;
  padding: 0.1em 0.8em;
  border-radius: 6px;
  cursor: pointer;
  font-weight: bold;
  font-size: 0.6em;
}
.py-runner-btn:disabled {
  opacity: 0.6;
  cursor: default;
}
.py-runner-output {
  background: #f2f9f7;
  border: 1px solid #4ba08f;
  color: #1a1a2e;
  padding: 0.1em 0.8em;
  border-radius: 6px;
  margin-top: 0.6em;
  white-space: pre-wrap;
  font-size: 0.6em;
}
.py-runner.side .py-runner-output {
  max-height: 22.5rem;
  overflow: auto;
  font-size: 0.52em;
  line-height: 1.35;
}
</style>
