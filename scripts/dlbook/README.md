# 『딥러닝의 이론적 배경』 웹판 변환기

LaTeX(kaobook) 원고를 VitePress 노트 사이트(`notes/dlbook/`)의 페이지로 바꾼다.
**원본은 TeX 원고**이고, `notes/dlbook/chNN/` 아래의 `.md`·`img/`·`meta.json` 과
`notes/.vitepress/dlbook.sidebar.json`, `notes/dlbook/index.md` 는 모두 생성물이다. 손으로 고치지 않는다.

## 쓰는 법

```bash
# 1) 변환 (원고 디렉터리 = main.tex 가 있는 곳, 통합본을 한 번 빌드해 .aux/.bcf 가 있어야 한다)
#    이미 올라온 장도 함께 넘긴다: 두 번 돌면서 장 사이 참조를 서로 링크로 잇는다.
python3 scripts/dlbook/tex2vitepress.py --src /path/to/Neumann --chapter CH05 CH06 P2_closing APX_A
#    단위 이름: CHnn(장), Pn_closing(부 마무리), APX_X(부록). 머리말 CH00 은 늘 함께 만든다.

# 2) 누락 검사 (하나라도 어긋나면 종료 코드 1)
python3 scripts/dlbook/audit.py --src /path/to/Neumann --chapter CH08

# 3) 미리 보기
npm run notes:dev
```

필요한 도구: Python 3, `pdftocairo`(poppler), `xelatex` + TikZ, 글꼴 TeX Gyre Pagella · Noto Serif CJK KR,
Node(`svgo` 4: 환경변수 `DLBOOK_SVGO` 나 저장소 `node_modules` 에 없으면 `npx` 로 받아 쓴다).

## 영문판 (Theoretical Foundations of Deep Learning)

영문 원고는 원고 저장소의 `manuscript/en/` 에 있다. `en/chapters/*.tex` 는 한국어 장을 같은 라벨·구조로 문단마다 옮긴
것이고, 번호는 다시 세지 않고 **한국어 통합본의** `.aux`·`main.bcf` 에서 읽는다. 같은 변환기에 `--lang en` 을 준다.

```bash
# --src: 한국어 원고 디렉터리(통합본 빌드 뒤), --tr: 영문 원고 디렉터리(기본 <src>/en)
python3 scripts/dlbook/tex2vitepress.py --src /path/to/Neumann --lang en --chapter CH06
python3 scripts/dlbook/audit.py --src /path/to/Neumann --lang en --chapter CH06
```

- 생성물: `notes/en/dlbook/…`, `notes/.vitepress/dlbook-en.sidebar.json`, `notes/.vitepress/dlbook-en.pages.json`(영문 쪽 목록). 손으로 고치지 않는다.
- 옮긴 장끼리의 참조는 영문 쪽으로, 아직 옮기지 않은 장을 가리키는 참조는 한국어판의 같은 자리로 링크한다(링크 제목 "Korean edition (not yet translated)").
- 첫 쪽의 일러두기·저작권·제작 방식·버전은 `scripts/dlbook/about-en.md`(손으로 고치는 글). 아직 옮기지 않은 장의 제목은 원고의 `en/chapter_titles.tsv` 에서 읽는다.
- 그림은 영문 원고의 `en/images/` 를 먼저 찾고, 없으면 한국어 그림(`images/`)을 쓴다(영문 PDF 조판과 같은 규칙).
- 한↔영 전환 링크는 `notes/.vitepress/theme/DlbookLangSwitch.vue` 가 `dlbook-en.pages.json` 을 보고 단다. 영문 쪽에는 늘 한국어 쪽 링크를, 한국어 쪽에는 영문 쪽이 있을 때만 영문 링크를 단다. 한국어 쪽은 다시 변환하지 않아도 된다.
- 영문 쪽의 `<html lang="en">` 과 화면 문구(On this page · Previous · Next)는 `config.mts` 의 `locales.en` 이 정한다. `label` 을 비워 두어 VitePress 내장 언어 메뉴는 나오지 않는다.
- 영문 책 전체 PDF(`DLBook-en.pdf`)도 `dlbook-book-pdf` 브랜치에 두고, 워크플로가 `notes/en/dlbook/pdf/` 로 복사한다. 첫 쪽의 쪽수·크기는 `<tr>/out/main-en.pdf` 가 있으면 거기서 읽는다.

## 책 전체 PDF

PDF 는 판마다 책 전체 한 파일(한국어판 `DLBook.pdf`, 영문판 `DLBook-en.pdf`)만 둔다. 장별로 자르면 파일마다 책 전체 기준의
한글 글꼴 조각이 되풀이해 들어가 66개에 529 MB 가 되었기 때문이다 (통합본은 47 MB).

파일은 `main` 에 넣지 않고 이력이 분리된 `dlbook-book-pdf` 브랜치에 두며, 배포 워크플로가 사이트의
`notes/dlbook/pdf/DLBook.pdf` 로 복사한다. 책 첫 쪽과 각 쪽 머리의 "책 전체 PDF 내려받기"가 그 파일을 가리킨다.
(`notes:dev` 로 미리 볼 때는 이 링크가 404 다.)

### 통합본 조판

원고의 `./build.sh all` 은 첫 pdflatex 가 0 이 아닌 값으로 끝나면 멈추는데, 원고에는 여백 항목을 흘려보내려고
`\clearpage` 앞에 둔 빈 `\marginpar` 때문에 `Float(s) lost` 오류가 12건 나서 늘 첫 패스에서 멈춘다. 그러면 biber 가
돌지 않아 인용이 키 그대로 찍히고 목차도 빠진다. 아래처럼 단계를 직접 이어 돌린다 (2026-12 기준 패스 하나에 15–18분).

```bash
# Ubuntu 24.04: apt-get install texlive-lang-korean texlive-lang-cjk biber texlive-bibtex-extra texlive-latex-extra \
#   texlive-science texlive-fonts-extra texlive-pictures texlive-publishers texlive-plain-generic
export extra_mem_top=10000000 extra_mem_bot=10000000
P="pdflatex -interaction=nonstopmode -file-line-error main.tex"
rm -f main.mw; $P; biber main
for i in 1 2 3; do rm -f main.mw; $P; done      # 목차가 들어가며 쪽이 밀린다. 쪽수가 멎을 때까지
makeindex main.idx; rm -f main.mw; $P            # 색인은 자동으로 다시 만들어지지 않는다
grep -c 'Citation.*undefined\|Reference.*undefined\|Please (re)run Biber' main.log   # 0 이어야 한다
```

```bash
# 통합본을 다시 조판했을 때: 브랜치의 파일을 바꿔 올린다
git fetch origin dlbook-book-pdf && git worktree add /tmp/dlbook-book-pdf FETCH_HEAD
cp /path/to/main.pdf /tmp/dlbook-book-pdf/DLBook.pdf && cd /tmp/dlbook-book-pdf
git add -A && git commit -m "Update book PDF" && git push origin HEAD:dlbook-book-pdf
```

올릴 때마다 브랜치 이력이 47 MB 씩 커진다. 부담이 되면 브랜치를 지우고 새 고아 커밋으로 다시 만든다.
`--no-pdf` 를 주면 내려받기 링크가 달리지 않는다.

## 무엇을 어떻게 옮기는가

| 원고 | 웹 |
|---|---|
| 절(`\section`) | 페이지 하나 (`chNN/6-1.md` …), 항(`\subsection`)은 페이지 안의 제목 |
| 번호 있는 `align`·`gather` | 줄마다 번호 (`\nonumber` 줄 제외) |
| 번호 (절·항·식·그림·표·리스팅·정리류) | 다시 세지 않고 `chapters/*.aux` 에서 읽는다 → PDF 와 같다 |
| 수식 | TeX 그대로 (main.tex 의 사용자 매크로만 전개), MathJax 가 조판 |
| `\refsec` `\refeq` `\reffig` … | 같은 문구의 링크. 다른 장도 이미 변환돼 있으면 링크로 잇고(`chNN/labels.json`), 아직 없는 장이면 점선 밑줄의 글자로 둔다 |
| 외부 그림(PDF) | `pdftocairo` 로 SVG → `svgo`(`svgo.config.mjs`, 좌표 소수 2자리)로 70% 안팎 줄임. 그래도 900 kB 를 넘으면 200 dpi PNG |
| 본문 TikZ | 원고의 `\tikzset`·색 정의를 실어 독립 문서로 조판 → SVG → `svgo` |
| 정리류 번호 | 원고에서 직접 세고(절마다 새로, 명제·보조정리·따름정리는 정리와 번호를 나눠 씀) `.aux` 목록과 대조. `.aux` 에 기록이 빠진 환경은 센 번호를 쓰고 `inferred.json` 에 적는다 |
| 부록 `APX_X.tex` | `notes/dlbook/apx-x/` (번호 A.1, 식 (A.1) …) |
| 부 마무리 `Pn_closing.tex` | `notes/dlbook/partn-closing/` 한 쪽. `\section*`·`\subsection*` 은 번호 없는 제목 |
| `longtable` | 보통 표와 같게 |
| `\sidecite` | 본문에 번호, 올리면 여백 인용 문구, 쪽 끝에 서지. 번호는 `main.bcf` 의 첫 인용 순서(= `sorting=none`) |
| `\marginnote`, `marginfigure` | 넓은 화면에서 본문 오른쪽에 띄움, 좁은 화면에서 본문 안 |
| `\footnote` | 쪽 끝의 각주 (장 단위 번호) |
| `\index` | 보이지 않는 위치 표시 + 장 첫 쪽의 색인어 목록 |
| `\mycmt{…}` | 기존 노트의 `.gloss` (위첨자 영문 병기) |
| 머리말 `CH00.tex` | `notes/dlbook/preface.md` (변환할 때마다 함께 만든다) |
| 책 첫 쪽의 일러두기·저작권·제작 방식·버전 | `scripts/dlbook/about.md` (손으로 고치는 글. 변환할 때 첫 쪽 끝에 붙는다) |
| 수식 모드에 싸인 참조 `$\refeq{…}$` | 본문 참조(링크)로 싣는다 |
| 그림 환경 안의 `\def\이름{…}` | TikZ 조판에 함께 넘긴다 |
| 표의 `\multicolumn`·`\cmidrule` | `colspan` 과 부분 밑줄 |
| 수식 안의 `\sidecite`·`\mycmt` | 번호 글자 `[n]` · 위첨자 글자 (인용은 쪽 끝 참고문헌에도 오른다) |
| TikZ 안의 `\refsec` 등 | 조판 전에 번호 문구로 바꾼다 |
| 알고리즘의 사용자 키워드 (`\SetKwBlock`, `\SetKwProg`, `\SetKwFunction`) | 정의한 이름의 블록·함수로 옮긴다 |
| TikZ 안에서 반복 변수로 만든 참조 (`\refsubsec{\r}`) | 조판 서문에 조회 매크로를 정의해 푼다 |
| 알고리즘의 `\Repeat`, `\Switch`·`\Case`·`\Other` | `repeat … until 조건`, `switch`/`case`/`otherwise` 블록 |
| 장 안에서 정의한 인자 없는 매크로 (`\providecommand{\gsame}{…}`) | 정의를 걷어 내고 쓰인 자리에 본문을 펼친다 (인자를 받는 정의는 실패) |
| `\hyperref[라벨]{글}` | 그 라벨로 가는 링크 |
| 제목 속 참조 (`\subsection{\refsubsec{…}와의 …}`) | 제목에서는 링크, 장 첫 쪽 목차에서는 글자만 |
| `\[ … \]` | 번호 없는 별행 수식 |
| 캡션 없는 `table` (8·9부 마무리) | 번호·캡션 없이 표만 |
| `center` 안의 `\captionof{table}` (49장) | `table` 과 같은 번호·캡션의 표 |
| `lstlisting` 의 `label={lst:…}` | `\ref*{lst:…}` 가 그 리스팅으로 가는 링크 |
| 수식이 든 상자 제목 | 제목 안에서도 수식으로 |
| `algorithm`(algorithm2e) | 글자로 옮긴 HTML (입력·출력, 줄 번호, 들여쓴 블록, `//` 주석). 줄 번호는 PDF 와 같다 |
| 정리류·증명·`kaobox`·`dlcaution` 등 | 같은 이름·번호의 상자 (`notes/.vitepress/theme/dlbook.css`) |
| `\clearpage` `\vfill` 등 조판 전용 명령 | 버린다. 개수는 `meta.json` 의 `dropped_layout_commands` 에 남는다 |

여러 장을 한 번에 넘기면 두 번 돌면서 장 사이 참조를 서로 잇는다. 새 장을 추가할 때는 이미 올라온 장도 함께 넘겨야
그 장들에서 새 장을 가리키는 참조가 링크로 바뀐다.

모르는 명령이나 환경을 만나면 변환기는 **건너뛰지 않고 실패한다**. 새 장을 돌리다 멈추면
`tex2vitepress.py` 의 `cmd()` / `env()` 에 처리를 추가한다.

## 빌드 메모리

수식이 많은 쪽은 MathJax 마크업이 1 MB 를 넘어, 그대로 두면 VitePress 빌드 메모리가 장 수에 비례해 불어난다.
`notes/.vitepress/config.mts` 의 `packDlbookMath` 가 책 쪽에 한해 글자 윤곽선을 쪽마다 한 번만 두고(`<defs>`/`<use>`),
수식 안쪽을 `v-html` 로 넘긴다. 화면은 같고, 1–18장 기준 필요한 힙이 2.5 GB 초과에서 2 GB 미만으로 내려갔다.

## 아직 지원하지 않는 것

- `longtable` 의 머리·꼬리 반복 줄(`\endhead` 등)
