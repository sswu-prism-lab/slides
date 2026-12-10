# 『딥러닝의 이론적 배경』 웹판 변환기

LaTeX(kaobook) 원고를 VitePress 노트 사이트(`notes/dlbook/`)의 페이지로 바꾼다.
**원본은 TeX 원고**이고, `notes/dlbook/chNN/` 아래의 `.md`·`img/`·`meta.json` 과
`notes/.vitepress/dlbook.sidebar.json`, `notes/dlbook/index.md` 는 모두 생성물이다. 손으로 고치지 않는다.

## 쓰는 법

```bash
# 1) 변환 (원고 디렉터리 = main.tex 가 있는 곳, 통합본을 한 번 빌드해 .aux/.bcf 가 있어야 한다)
python3 scripts/dlbook/tex2vitepress.py --src /path/to/Neumann --chapter CH05 CH06 CH07 --pdf-dir /path/to/pdfs   # pdfs/ch05.pdf …

# 2) 누락 검사 (하나라도 어긋나면 종료 코드 1)
python3 scripts/dlbook/audit.py --src /path/to/Neumann --chapter CH06

# 3) 미리 보기
npm run notes:dev
```

필요한 도구: Python 3, `pdftocairo`(poppler), `xelatex` + TikZ, 글꼴 TeX Gyre Pagella · Noto Serif CJK KR.

## 무엇을 어떻게 옮기는가

| 원고 | 웹 |
|---|---|
| 절(`\section`) | 페이지 하나 (`chNN/6-1.md` …), 항(`\subsection`)은 페이지 안의 제목 |
| 번호 있는 `align`·`gather` | 줄마다 번호 (`\nonumber` 줄 제외) |
| 번호 (절·항·식·그림·표·리스팅·정리류) | 다시 세지 않고 `chapters/*.aux` 에서 읽는다 → PDF 와 같다 |
| 수식 | TeX 그대로 (main.tex 의 사용자 매크로만 전개), MathJax 가 조판 |
| `\refsec` `\refeq` `\reffig` … | 같은 문구의 링크. 다른 장도 이미 변환돼 있으면 링크로 잇고(`chNN/labels.json`), 아직 없는 장이면 점선 밑줄의 글자로 둔다 |
| 외부 그림(PDF) | `pdftocairo` 로 SVG (900 kB 를 넘으면 200 dpi PNG) |
| 본문 TikZ | 원고의 `\tikzset`·색 정의를 실어 독립 문서로 조판 → SVG |
| `\sidecite` | 본문에 번호, 올리면 여백 인용 문구, 쪽 끝에 서지. 번호는 `main.bcf` 의 첫 인용 순서(= `sorting=none`) |
| `\marginnote`, `marginfigure` | 넓은 화면에서 본문 오른쪽에 띄움, 좁은 화면에서 본문 안 |
| `\footnote` | 쪽 끝의 각주 (장 단위 번호) |
| `\index` | 보이지 않는 위치 표시 + 장 첫 쪽의 색인어 목록 |
| `\mycmt{…}` | 기존 노트의 `.gloss` (위첨자 영문 병기) |
| 정리류·증명·`kaobox`·`dlcaution` 등 | 같은 이름·번호의 상자 (`notes/.vitepress/theme/dlbook.css`) |
| `\clearpage` `\vfill` 등 조판 전용 명령 | 버린다. 개수는 `meta.json` 의 `dropped_layout_commands` 에 남는다 |

여러 장을 한 번에 넘기면 두 번 돌면서 장 사이 참조를 서로 잇는다. 새 장을 추가할 때는 이미 올라온 장도 함께 넘겨야
그 장들에서 새 장을 가리키는 참조가 링크로 바뀐다.

모르는 명령이나 환경을 만나면 변환기는 **건너뛰지 않고 실패한다**. 새 장을 돌리다 멈추면
`tex2vitepress.py` 의 `cmd()` / `env()` 에 처리를 추가한다.

## 아직 지원하지 않는 것 (5–7장에 없어서 만들지 않았다)

- `algorithm`(algorithm2e) 환경
- `\multicolumn`·`\cmidrule` 이 있는 표, `longtable`
- 부록(APX_*)과 부 마무리(P*_closing)
