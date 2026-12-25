# PRISM Lab 강의 자료 (slides)

성신여자대학교 AI융합학과 PRISM Lab(고원준 교수)의 강의 슬라이드, 강의노트, 교재 『딥러닝의 이론적 배경』 웹판을 한곳에서 만들고 배포하는 저장소입니다. `main` 에 올리면 GitHub Actions 가 전체를 빌드해 GitHub Pages 로 내보냅니다.

| 무엇 | 주소 | 원본 위치 | 도구 |
|---|---|---|---|
| 강의 슬라이드 (8개 과목) | <https://sswu-prism-lab.github.io/slides/> | `courses/` | [Slidev](https://sli.dev/) |
| 강의노트 (7개 과목) | <https://sswu-prism-lab.github.io/slides/notes/> | `notes/` | [VitePress](https://vitepress.dev/) |
| 『딥러닝의 이론적 배경』 웹판 | <https://sswu-prism-lab.github.io/slides/notes/dlbook/> | `notes/dlbook/` (자동 생성) | VitePress + 변환기 |
| CV | <https://sswu-prism-lab.github.io/slides/cv/> | `cv/` | RenderCV |

## 폴더 구성

```
courses/<과목>/<강의>/      슬라이드 덱 하나 (slides.md, layouts/, components/)
courses/<과목>/title.txt    과목 목록에 보일 이름 (없으면 폴더 이름에서 만든다)
notes/<과목>/               그 과목의 강의노트 (마크다운)
notes/dlbook/               교재 웹판. 손으로 고치지 않는다 (아래 참고)
notes/.vitepress/           노트 사이트 설정(config.mts)과 테마
images/                     슬라이드·노트가 쓰는 그림
scripts/                    빌드 보조 스크립트
scripts/dlbook/             교재 변환기와 그 설명서
cv/                         CV 원본(YAML)과 웹 화면 생성기
.github/workflows/deploy.yml  빌드와 배포
```

과목 폴더 이름은 `courses/` 와 `notes/` 에서 같습니다.

| 폴더 | 과목 |
|---|---|
| `advanced-machine-learning-2027` | Advanced Machine Learning |
| `artificial-intelligence-2027` | Artificial Intelligence |
| `cpp-programming-2027` | C++ Programming |
| `data-structure-2027` | Data Structures |
| `data-structures-and-applications-2027` | Data Structures and Applications |
| `introduction-to-ai-convergence-2027` | Introduction to AI Convergence |
| `mathematics-for-artificial-intelligence-2027` | Mathematics for Artificial Intelligence |
| `theoretical-background-of-deep-learning-2027` | 딥러닝의 이론적 배경 특강 (슬라이드만 있음. 교재는 `notes/dlbook/`) |

## 처음 준비

```bash
npm install
npx playwright install chromium   # 슬라이드 PDF 내보내기에 쓴다
```

## 슬라이드

덱 하나는 폴더 하나입니다. 영어판은 `lecture-N/`, 한국어판은 `lecture-N-ko/` 이며, 한국어판은 과목 목록에는 나오지 않고 덱 안의 언어 전환이나 주소로 엽니다.

```bash
# 미리 보기: 덱 폴더 안으로 들어가서 실행한다
cd courses/advanced-machine-learning-2027/lecture-1 && npx slidev --open

# 자주 쓰는 덱은 package.json 에 단축 명령이 있다
npm run dev:aml-lec1
```

새 강의를 추가할 때는 같은 과목의 기존 덱 폴더를 복사해 `slides.md` 를 고칩니다. `layouts/prism.vue` 와 `components/` 의 실행기(PyRunner, CppRunner 등)는 덱마다 사본이 들어 있으므로, 공통 레이아웃을 고치려면 모든 덱의 사본을 함께 바꿔야 합니다.

덱의 머리말에 `download: true` 가 있으면 빌드할 때 PDF 도 함께 만들어져 덱 화면에서 내려받을 수 있습니다.

## 강의노트

```bash
npm run notes:dev      # 미리 보기
npm run notes:build    # 빌드 (강의노트·책 두 판을 따로 빌드해 notes/.vitepress/dist 로 합침)
```

- 새 쪽은 `notes/<과목>/` 아래에 마크다운으로 추가하고, `notes/.vitepress/config.mts` 의 사이드바에 등록합니다.
- 수식은 `$…$`, `$$…$$` 로 쓰며 빌드할 때 MathJax 가 SVG 로 바꿉니다.
- 전체 빌드는 메모리를 많이 씁니다. 로컬에서 `JavaScript heap out of memory` 가 나면 `NODE_OPTIONS=--max-old-space-size=8192 npm run notes:build` 처럼 한도를 올립니다.

## 『딥러닝의 이론적 배경』 웹판

`notes/dlbook/` 의 쪽은 LaTeX 원고에서 `scripts/dlbook/tex2vitepress.py` 가 만든 것입니다. **이 폴더의 파일을 직접 고치지 마세요.** 다음 변환에서 덮어쓰입니다. 원고를 고친 뒤 변환기를 다시 돌립니다. 원고 자체는 이 저장소에 없습니다.

- 변환·검사 방법, 지원하는 LaTeX 구성: [`scripts/dlbook/README.md`](scripts/dlbook/README.md)
- 책 첫 쪽의 일러두기·저작권·버전 목록: `scripts/dlbook/about.md`
- 책 전체 PDF(`DLBook.pdf`, 영문판 `DLBook-en.pdf`)는 크기 때문에 `main` 이 아니라 `dlbook-book-pdf` 브랜치에 있고, 배포할 때 사이트로 복사됩니다. 원고를 다시 조판하면 그 브랜치의 파일을 바꿉니다.

## 배포

`main` 에 푸시(또는 PR 병합)하면 `.github/workflows/deploy.yml` 이 다음을 차례로 합니다.

1. `courses/` 의 덱을 하나씩 빌드해 `dist/<과목>/<강의>/` 에 둔다.
2. 노트 사이트를 빌드해 `dist/notes/` 에 둔다.
3. `dlbook-book-pdf` 브랜치에서 책 PDF 를 가져온다.
4. CV 를 PDF 와 웹 화면으로 만든다.
5. `dist/` 를 GitHub Pages 에 올린다.

알아 둘 것:

- **덱 빌드 캐시.** 덱마다 폴더 내용과 빌드 도구 버전으로 해시를 내어, 바뀌지 않은 덱은 지난 빌드 결과를 씁니다. 전부 다시 빌드하려면 워크플로의 `DECK_CACHE_VERSION` 숫자를 올립니다. 워크플로 파일을 고친 배포도 전부 다시 빌드합니다.
- **글꼴 정리.** 빌드된 덱에서 브라우저가 받지 않는 KaTeX 글꼴 형식(woff, ttf)은 `scripts/prune_deck_fonts.py` 가 지웁니다.
- **사이트 크기.** GitHub Pages 의 게시 사이트 상한은 1 GB 입니다. 배포 로그의 `Final size is … bytes` 가 배포 묶음의 크기입니다.
- **노트 빌드 메모리.** 노트 사이트가 1,100쪽을 넘어 Node 힙 한도를 12 GB 로 올려 두었습니다(러너 메모리 16 GB). 쪽이 크게 늘어 다시 실패하면 한도를 더 올리기 어려우니 쪽당 메모리를 줄여야 합니다.
- **배포가 실패하면** 그 전에 올라가 있던 사이트가 그대로 남습니다.

## 브랜치

- `main`: 배포되는 내용
- `dlbook-book-pdf`: 책 전체 PDF 만 담은, 이력이 분리된 브랜치
- 그 밖의 브랜치는 병합이 끝난 작업 브랜치입니다.
