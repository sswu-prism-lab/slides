// 노트 사이트(VitePress)를 세 부분으로 나누어 빌드하고 notes/.vitepress/dist 하나로 합친다.
// 사용법: node scripts/build-notes.mjs
// 한 번에 빌드하면 쪽 수(1,600여 쪽)에 비례해 메모리가 늘어 12 GB 힙으로도 실패한다 (2026-12-25 배포).
// 어느 부분에 어느 쪽이 들어가는지는 notes/.vitepress/config.mts 의 PART_EXCLUDE 가 정한다.
import { spawnSync } from 'node:child_process'
import { cpSync, existsSync, readFileSync, readdirSync, rmSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'

const root = 'notes/.vitepress'
const out = join(root, 'dist')
const parts = ['notes', 'dlbook', 'dlbook-en']

const pages = (dir, ext) =>
  readdirSync(dir, { recursive: true }).filter((f) => f.endsWith(ext) && !f.startsWith('.vitepress')).length

rmSync(out, { recursive: true, force: true })
const hashmap = {}
for (const part of parts) {
  console.log(`\n=== ${part} ===`)
  const dir = join(root, `dist-${part}`)
  rmSync(dir, { recursive: true, force: true })
  const r = spawnSync('npx', ['vitepress', 'build', 'notes'], {
    stdio: 'inherit',
    env: { ...process.env, NOTES_PART: part },
  })
  if (r.status !== 0) process.exit(r.status ?? 1)
  Object.assign(hashmap, JSON.parse(readFileSync(join(dir, 'hashmap.json'), 'utf8')))
  // 자산 이름에는 내용 해시가 붙으므로 합쳐도 서로 덮어쓰지 않는다.
  cpSync(dir, out, { recursive: true })
  rmSync(dir, { recursive: true, force: true })
}
writeFileSync(join(out, 'hashmap.json'), JSON.stringify(hashmap))

// 빠진 쪽이 없는지: 원본 .md 수 + 404.html 하나 = .html 수
const want = pages('notes', '.md') + 1
const got = pages(out, '.html')
if (want !== got || !existsSync(join(out, 'index.html'))) {
  console.error(`쪽 수가 맞지 않습니다: 원본 ${want}, 결과 ${got}`)
  process.exit(1)
}
console.log(`\n${got} pages`)
