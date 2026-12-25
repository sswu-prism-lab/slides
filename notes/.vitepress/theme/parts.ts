// 노트 사이트는 세 부분으로 나누어 빌드한다 (scripts/build-notes.mjs): 강의노트, 『딥러닝의 이론적 배경』
// 한국어판(/dlbook/), 영문판(/en/dlbook/). 부분마다 쪽 목록과 실행 코드가 따로여서, 다른 부분의 쪽은
// 화면 안에서 바꿔 끼울 수 없다. 그런 링크는 브라우저가 쪽을 새로 불러오게 한다.
import { withBase, type Router } from 'vitepress'

function partOf(path: string): string {
  if (path.startsWith(withBase('/en/'))) return 'dlbook-en'
  if (path.startsWith(withBase('/dlbook/'))) return 'dlbook'
  return 'notes'
}

export function reloadAcrossParts(router: Router) {
  if (typeof window === 'undefined' || !import.meta.env.PROD) return
  router.onBeforeRouteChange = (to) => {
    const url = new URL(to, location.href)
    if (partOf(url.pathname) === partOf(location.pathname)) return
    location.assign(url.href)
    return false
  }
}
