#!/usr/bin/env python3
"""
split_pdf.py — 통합본 PDF 에서 장별 PDF(chNN.pdf)를 잘라 낸다.

    python3 scripts/dlbook/split_pdf.py --pdf /path/to/main.pdf --out /path/to/pdfs ch05 ch06 apx-a

장의 시작·끝 쪽은 PDF 의 책갈피(목차)에서 읽는다 (제목은 notes/dlbook/chNN/meta.json 과 맞춘다). 결과물은 저장소의 main 에 넣지 않고
`dlbook-pdf` 브랜치에 올린다 (scripts/dlbook/README.md 의 "장 PDF" 참조).
필요: pip install pymupdf
"""
import argparse, json, re
from pathlib import Path
import pymupdf

ap = argparse.ArgumentParser()
ap.add_argument('--pdf', required=True, type=Path)
ap.add_argument('--out', required=True, type=Path)
ap.add_argument('units', nargs='+', help='변환된 단위의 폴더 이름: ch05, apx-a …')
a = ap.parse_args()

src = pymupdf.open(a.pdf)
tops = [(title, page) for level, title, page in src.get_toc() if level <= 2]   # 부·장 수준의 책갈피
# 장 제목은 변환기가 만든 notes/dlbook/chNN/meta.json 에서 읽어 책갈피 제목과 맞춘다.
ROOT = Path(__file__).resolve().parents[2] / 'notes' / 'dlbook'
def norm(t):
    return re.sub(r'[\s·$\\{}]|cdot', '', t)
starts = {}
for u in a.units:
    mp = ROOT / u / 'meta.json'
    if not mp.exists():
        raise SystemExit(f'{u} 는 아직 변환되지 않았다 ({mp} 없음)')
    want = norm(json.loads(mp.read_text(encoding='utf-8'))['title'])
    hits = [(i, t, p) for i, (t, p) in enumerate(tops) if norm(t) == want]
    if len(hits) != 1:
        raise SystemExit(f'{u} 의 제목과 맞는 책갈피가 {len(hits)}개다')
    starts[u] = hits[0]
a.out.mkdir(parents=True, exist_ok=True)
for u in a.units:
    i, title, page = starts[u]
    end = tops[i + 1][1] - 1 if i + 1 < len(tops) else src.page_count
    d = pymupdf.open()
    d.insert_pdf(src, from_page=page - 1, to_page=end - 1, links=False)
    out = a.out / f'{u}.pdf'
    d.save(out, garbage=4, deflate=True)
    print(f'{out.name}: {title} (PDF {page}–{end}쪽, {d.page_count}쪽, {out.stat().st_size/1e6:.1f} MB)')
