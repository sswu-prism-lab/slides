#!/usr/bin/env python3
"""빌드된 Slidev 덱에서 쓰이지 않는 글꼴 형식을 지운다.

KaTeX 는 글꼴마다 woff2 · woff · ttf 세 형식을 내놓고, CSS 는 이 순서로 나열한다.
브라우저는 처음으로 지원하는 형식(woff2) 하나만 받으므로 나머지 둘은 내려받지 않는다.
덱 162개에 같은 파일이 되풀이되어 배포 묶음에서 110 MB 쯤을 차지했다.

규칙 (글꼴 이름이 같은 파일끼리):
  - .woff2 파일이 있으면 .woff 와 .ttf 를 지운다.
  - .woff2 파일이 없고 .woff 가 있으면 .ttf 만 지운다
    (작은 woff2 는 Vite 가 CSS 안에 넣어 파일이 없다. 그때는 woff 를 남겨 둔다).

사용법: python3 scripts/prune_deck_fonts.py <덱 출력 폴더> [...]
"""
import re
import sys
from pathlib import Path

FONT = re.compile(r'^(?P<stem>.+)-[A-Za-z0-9_-]{8}\.(?P<ext>ttf|woff2?)$')


def prune(deck: Path) -> int:
    assets = deck / 'assets'
    if not assets.is_dir():
        return 0
    fonts = {}
    for f in assets.iterdir():
        m = FONT.match(f.name)
        if m:
            fonts.setdefault(m['stem'], {}).setdefault(m['ext'], []).append(f)
    freed = 0
    for kinds in fonts.values():
        drop = []
        if 'woff2' in kinds:
            drop = kinds.get('woff', []) + kinds.get('ttf', [])
        elif 'woff' in kinds:
            drop = kinds.get('ttf', [])
        for f in drop:
            freed += f.stat().st_size
            f.unlink()
    return freed


if __name__ == '__main__':
    total = sum(prune(Path(p)) for p in sys.argv[1:])
    print(f'  글꼴 정리: {total / 1e6:.2f} MB 삭제')
