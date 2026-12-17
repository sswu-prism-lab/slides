#!/usr/bin/env python3
"""
audit.py — 변환 누락 검사. 원고(TeX)와 생성된 페이지(md)를 서로 독립적으로 읽어 대조한다.

    python3 scripts/dlbook/audit.py --src /path/to/Neumann --chapter CH06
    python3 scripts/dlbook/audit.py --src /path/to/Neumann --lang en --chapter CH06     # 영문판 (en/chapters ↔ notes/en/dlbook)

검사 항목 (하나라도 어긋나면 종료 코드 1)
  1. 한글·영문·숫자 낱말: 원고의 모든 낱말이 웹 페이지에 같은 횟수 이상 있는가
  2. 수식: 원고의 모든 $...$ 와 별행 수식이 웹 페이지에 있는가
  3. 코드: 리스팅의 모든 줄이 그대로 있는가
  4. 개수: 환경·명령별 개수가 원고와 변환 결과에서 같은가
  5. 그림: 참조하는 그림 파일이 모두 존재하는가
  6. 인용 번호: 원고에서 직접 센 첫 인용 순서와 main.bcf 의 순서가 같은가
"""
import argparse, json, re, sys
from collections import Counter
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
import tex2vitepress as T

ap = argparse.ArgumentParser()
ap.add_argument('--src', required=True, type=Path)
ap.add_argument('--chapter', required=True)
ap.add_argument('--lang', choices=['ko', 'en'], default='ko')
ap.add_argument('--tr', type=Path, help='영문판 원고 디렉터리 (기본: <src>/en)')
a = ap.parse_args()
T.set_lang(a.lang, a.src, a.tr)

conv = T.Converter(a.src, a.chapter)
raw = (T.CHAP_DIR / f'{a.chapter}.tex').read_text(encoding='utf-8')
tex = conv.preprocess(raw)                       # 주석 제거, 리스팅 분리
tex = T.unnest_text_math(tex)                    # \text{$L$번} 의 겹친 $ 는 변환기와 같은 꼴로 풀어 놓고 센다
out = T.OUT_ROOT / conv.slug
md = '\n'.join(p.read_text(encoding='utf-8') for p in sorted(out.glob('*.md')))
meta = json.loads((out / 'meta.json').read_text(encoding='utf-8'))
fail = []

# TikZ 본문은 그림(SVG)이 되므로 낱말 대조에서 뺀다.
# 장 안에서만 쓰는 인자 없는 매크로(\providecommand{\X}{본문})는 본문으로 펼쳐서 센다
while True:
    m = re.search(r'\\(?:provide|new|renew)command\*?\{\\([A-Za-z]+)\}\s*(?=\{)', tex)
    if not m:
        break
    body, e = T.read_group(tex, m.end())
    tex = tex[:m.start()] + tex[e:]
    tex = re.sub(r'\\' + m.group(1) + r'(?![A-Za-z])', lambda _: '{' + body + '}', tex)
notikz = re.sub(r'\\begin\{tikzpicture\}.*?\\end\{tikzpicture\}', ' ', tex, flags=re.S)
notikz = re.sub(r'\\\\(?=\$)', r'\\\\ ', notikz)    # 줄바꿈 \\ 바로 뒤의 $ 를 이스케이프된 \$ 로 읽지 않게 (\shortstack[r]{Attempts\\$M$})
# \caption[짧은 제목]{…} 의 짧은 제목은 목차용 중복이다 (그 안의 수식도 세지 않는다)
notikz = re.sub(r'\\caption\[[^\]]*\]', r'\\caption', notikz)
notikz = re.sub(r'\\((?:sub)?section)\[[^\]]*\]', r'\\\1', notikz)
# 알고리즘 사용자 키워드 정의의 매크로 이름(\SetKwBlock{Tr}{학습}{})은 낱말이 아니다
notikz = re.sub(r'\\SetKw(?:Block|Prog|Function)\{[^}]*\}', r'\\SetKw', notikz)

# 2. 수식
def norm(m):
    return re.sub(r'\s+', ' ', conv.mathfix(m)).strip()
# $\refeq{…}$ 처럼 수식 모드에 싸인 참조는 웹에서 본문 참조가 되므로 수식으로 세지 않는다
inline = [norm(m) for m in re.findall(r'(?<!\\)\$((?:\\.|[^$\\])+)\$', notikz)
          if not re.fullmatch(r'\\(ref[a-z]*\*?|eqref)\{[^}]*\}', m.strip())]
md_inline = Counter(re.findall(r'(?<![$\\])\$((?:\\.|[^$\\\n])+)\$(?!\$)', md))
need = Counter(inline)
miss_math = {k: v - md_inline[k] for k, v in need.items() if md_inline[k] < v}
if miss_math:
    fail.append(f'인라인 수식 누락 {sum(miss_math.values())}건: {list(miss_math)[:5]}')
disp = re.findall(r'\\begin\{(equation\*?|align\*?|gather\*?)\}(.*?)\\end\{\1\}', notikz, re.S)
md_flat = re.sub(r'\s+', '', md).replace('\\tag*{$\\square$}', '')
miss_disp, numbered_rows = [], 0
for env, body in disp:
    body = re.sub(r'\\labeq\{[^}]*\}', '', body)
    qed_rows = body.count('\\qedhere')
    if env in ('align', 'gather'):               # 번호 있는 여러 줄 식: 줄마다 번호, 줄 단위로 대조
        rows = [r for r in T.split_rows(body) if r.strip()]
        numbered_rows += sum(1 for r in rows if not re.search(r'\\(nonumber|notag|qedhere)\b', r))
        parts = [r.replace('\\qedhere', '') for r in rows]
    else:
        numbered_rows += env == 'equation'
        parts = [body.replace('\\qedhere', '')]
    for part in parts:
        if re.sub(r'\s+', '', T.math_text_quotes(conv.mathfix(part))) not in md_flat:   # \text 속 ``…'' 는 웹판에서 “…”
            miss_disp.append(part.strip()[:60])
if miss_disp:
    fail.append(f'별행 수식 누락 {len(miss_disp)}건: {miss_disp[:3]}')

# 1. 낱말 (수식을 걷어 낸 본문)
def words(t):
    return Counter(re.findall(r'[가-힣]+|[A-Za-z]{2,}|\d+', t))
src_txt = re.sub(r'(?<!\\)\$(?:\\.|[^$\\])+\$', ' ', notikz)
src_txt = re.sub(r'\\S(?![a-zA-Z])', '§', src_txt)          # §번호는 웹판에서 링크가 된다 (§ 를 남겨 아래 split_ref 가 건드리지 않게)
src_txt = re.sub(r'\\index\{[^{}@|!]*@', r'\\index{', src_txt)  # \index{정렬키@표시}: 정렬키는 조판되지 않는다 (변환기도 표시 쪽만 쓴다)
src_txt = src_txt.replace('\\-', '')                          # 낱말 속 하이픈 자리(pseudo\-likelihood): 변환기도 지우고 한 낱말로 낸다
src_txt = re.sub(r'\\begin\{(equation\*?|align\*?|gather\*?)\}.*?\\end\{\1\}', ' ', src_txt, flags=re.S)
while True:
    m = re.search(r'\\begin\{(?:tabular|longtable)\}\s*\{', src_txt)
    if not m:
        break
    _, e = T.read_group(src_txt, m.end() - 1)
    src_txt = src_txt[:m.start()] + ' ' + src_txt[e:]
src_txt = re.sub(r'\\(begin|end)\{[^}]*\}(\[[^\]]*\])?', ' ', src_txt)
# 낱말이 아닌 인자: 라벨·참조·인용 키, 그림 파일명, 조판 인자
src_txt = re.sub(r'\\(lab[a-z]+|ref[a-z]*\*?|eqref|label|sidecite|cite|includegraphics|setchapterstyle|LSTBLOCK|VERB|color|textcolor)(\[[^\]]*\])*\{[^}]*\}', ' ', src_txt)
while True:                                       # 그림 안의 \def\이름{좌표…} 는 낱말이 아니다
    m = re.search(r'\\def\\[A-Za-z]+\s*(?=\{)', src_txt)
    if not m:
        break
    _, e = T.read_group(src_txt, m.end())
    src_txt = src_txt[:m.start()] + ' ' + src_txt[e:]
src_txt = re.sub(r'\\captionof\{table\}\[[^\]]*\]', r'\\caption', src_txt)   # 제자리 표의 짧은 캡션(목차용)
src_txt = re.sub(r'\\cmidrule\s*\([^)]*\)', ' ', src_txt)                             # \cmidrule(lr) 의 다듬기 지정
src_txt = re.sub(r'\\caption\[[^\]]*\]', r'\\caption', src_txt)
while True:                                       # \texorpdfstring{본문}{PDF 책갈피용}: 둘째 인자는 조판되지 않는다
    m = re.search(r'\\texorpdfstring\s*(?=\{)', src_txt)
    if not m:
        break
    g1, e1 = T.read_group(src_txt, m.end())
    _, e2 = T.read_group(src_txt, T.skip_ws(src_txt, e1))
    src_txt = src_txt[:m.start()] + g1 + src_txt[e2:]
src_txt = re.sub(r'\\hyperref\[[^\]]*\]', ' ', src_txt)
# 장 첫 글자 장식 \lettrine{학}{습}을 → 학습을 (웹에서도 한 낱말로 이어진다)
src_txt = re.sub(r'\\lettrine(?:\[[^\]]*\])?\{(?:\\color\{[^}]*\})?([^{}]*)\}\{([^{}]*)\}', r'\1\2', src_txt)
# 낱말이 아닌 것: 목차·쪽머리용 중복 제목, 자리 채움, 쪽 배치 인자
src_txt = re.sub(r'\\addcontentsline\{[^}]*\}\{[^}]*\}\{[^}]*\}|\\markboth\{[^}]*\}\{[^}]*\}|\\phantom\{[^}]*\}|\\pagelayout\{[^}]*\}|\\setlength\{[^}]*\}\{[^}]*\}', ' ', src_txt)
# 악센트 글자(Fr\'echet → Fréchet)는 변환기와 같은 꼴로 맞춘다
import unicodedata
src_txt = re.sub(r"\\(['`\"^~])\{?([A-Za-z])\}?", lambda m: unicodedata.normalize('NFC', m.group(2) + T.ACCENTS[m.group(1)]), src_txt)
src_txt = re.sub(r'\\setcounter\{[^}]*\}\{[^}]*\}|\\\\\[[^\]]*\]', ' ', src_txt)
src_txt = re.sub(r'\\setchapterpreamble\[[^\]]*\]\{[^}]*\}|\\lettrine\[[^\]]*\]|\[-?[\d.]+cm\]|\[[!htbp]+\]|\{l+\}', ' ', src_txt)
src_txt = re.sub(r'\\[a-zA-Z]+\*?', ' ', src_txt)
for opt, code in conv.listings:                  # 리스팅 캡션은 본문 낱말이다
    m = re.search(r'caption\s*=\s*\{', opt or '')
    if m:
        cap = T.read_group(opt, m.end() - 1)[0]
        cap = re.sub(r'(?<!\\)\$(?:\\.|[^$\\])+\$', ' ', cap)
        src_txt += ' ' + re.sub(r'\\ref\*?\{[^}]*\}|\\[a-zA-Z]+', ' ', cap)
md_txt = re.sub(r'(?ms)^\$\$\n.*?\n\$\$$', ' ', md)          # 별행 수식은 줄 머리의 $$ 로만 열린다
md_txt = re.sub(r'(?<![$\\])\$(?:\\.|[^$\\\n])+\$', ' ', md_txt)
md_txt = re.sub(r'&#(\d+);', lambda m: chr(int(m.group(1))), md_txt)
md_txt = re.sub(r'<span class="dl-lettrine">([^<]*)</span>', r'\1', md_txt)
# 손으로 적은 참조("10장에서")는 웹판에서 "[10장](…)에서" 로 링크가 되어 조사와 떨어진다.
# 양쪽 모두 참조 뒤를 띄워 같은 낱말로 센다.
split_ref = lambda t: T.Converter.AUTO_REF.sub(lambda m: m.group(0) + ' ', t)
src_txt, md_txt = split_ref(src_txt), split_ref(md_txt)
sw, mw = words(src_txt), words(md_txt)
miss_w = {k: v - mw[k] for k, v in sw.items() if mw[k] < v}
if miss_w:
    fail.append(f'낱말 누락 {sum(miss_w.values())}개: {dict(list(miss_w.items())[:15])}')

# 3. 코드
miss_code = [ln for _, code in conv.listings for ln in code.splitlines() if ln.strip() and ln.rstrip() not in md]
if miss_code:
    fail.append(f'코드 줄 누락 {len(miss_code)}: {miss_code[:3]}')

# 4. 개수
st = meta['stats']
def n(pat, text=tex):
    return len(re.findall(pat, text))
checks = [
    ('절(section)', n(r'\\section\s*(\[[^\]]*\])?\{'), st.get('section', 0)),
    ('항(subsection)', n(r'\\subsection\s*(\[[^\]]*\])?\{'), st.get('subsection', 0)),
    ('번호 있는 식 (줄 단위)', numbered_rows, st.get('display_math_numbered', 0)),
    ('번호 없는 별행 식', n(r'\\begin\{(equation\*|align\*|gather\*)\}'), st.get('display_math', 0)),
    ('인라인 수식 (TikZ 밖)', len(inline), sum(md_inline.values())),
    ('그림 환경', n(r'\\begin\{(figure\*?|marginfigure)\}'), st.get('figure', 0)),
    ('TikZ 그림', n(r'\\begin\{tikzpicture\}'), st.get('tikz', 0)),
    ('외부 그림 파일', n(r'\\includegraphics'), st.get('graphic', 0)),
    ('표', n(r'\\begin\{(table\*?|longtable)\}') + n(r'\\captionof\{table\}'), st.get('table', 0) + st.get('table_nocaption', 0)),
    ('코드 리스팅', len(conv.listings), st.get('listing', 0)),
    ('알고리즘', n(r'\\begin\{algorithm\}'), st.get('algorithm', 0)),
    ('알고리즘 주석(\\tcp)', n(r'\\tcp\b'), st.get('alg_comment', 0)),
    ('목록(enumerate/itemize)', n(r'\\begin\{(enumerate|itemize)\}'), st.get('env:enumerate', 0) + st.get('env:itemize', 0)),
    ('증명', n(r'\\begin\{proof\}'), st.get('env:proof', 0)),
    ('상자(kaobox 등)', n(r'\\begin\{(kaobox|dlcaution|dlconvention|dlnote)\}'), sum(st.get('env:' + e, 0) for e in ('kaobox', 'dlcaution', 'dlconvention', 'dlnote'))),
    ('각주', n(r'\\footnote\{'), st.get('footnote', 0)),
    ('여백 주석', n(r'\\marginnote'), st.get('marginnote', 0)),
    ('인용(키 단위)', sum(len(k.split(',')) for k in re.findall(r'\\(?:sidecite|cite|footcite|parencite|textcite)(?:\[[^\]]*\])*\{([^}]*)\}', tex)), st.get('cite', 0)),
    ('색인어', n(r'\\index\{'), st.get('index', 0)),
    ('영문 병기(\\mycmt)', n(r'\\mycmt\{', notikz), st.get('gloss', 0)),
    ('URL', n(r'\\url\{'), st.get('url', 0)),
]
for env, (name, _) in T.THM.items():
    c = n(r'\\begin\{%s\}' % env)
    if c or st.get('env:' + env):
        checks.append((name, c, st.get('env:' + env, 0)))
caps = ' '.join(opt or '' for opt, _ in conv.listings)
xr = n(r'\\([Rr]ef[a-z]+|ref\*?|eqref)\{', notikz) + n(r'\\hyperref\[', notikz) + n(r'\\([Rr]ef[a-z]+|ref\*?|eqref)\{', caps)   # \Refeq: 문장 첫머리 (영문판)
checks.append(('상호참조', xr, st.get('xref', 0)))
# 제목 속 수식은 장 목차에도 한 번 더 실리므로 웹 쪽이 더 많을 수 있다 (누락 여부는 위 2번이 본다).
AT_LEAST = {'인라인 수식 (TikZ 밖)'}

print(f'{"항목":<24}{"원고":>6}{"웹":>6}')
for name, s_, w_ in checks:
    ok = (w_ >= s_) if name in AT_LEAST else (s_ == w_)
    print(f'{name:<24}{s_:>6}{w_:>6}  {"" if ok else "✗"}')
    if not ok:
        fail.append(f'개수 불일치: {name} 원고 {s_} / 웹 {w_}')

# 5. 그림 파일
for src_ in re.findall(r'<img src="\./img/([^"]+)"', md):
    if not (out / 'img' / src_).exists():
        fail.append('그림 파일 없음: ' + src_)

# 6. 인용 번호
direct = T.source_cite_order(a.src)
bad = [k for k in set(direct) | set(conv.bibnum) if direct.get(k) != conv.bibnum.get(k)]
print(f'\n인용 번호: 원고 직접 계수 {len(direct)}건, main.bcf {len(conv.bibnum)}건, 불일치 {len(bad)}건')
if bad:
    fail.append(f'인용 번호 불일치 {len(bad)}건: {bad[:5]}')

print(f'\n낱말(종류/총수): 원고 {len(sw)}/{sum(sw.values())}, 웹 {len(mw)}/{sum(mw.values())}')
print('조판 전용이라 버린 명령:', meta['dropped_layout_commands'])
print('다른 장을 가리켜 아직 링크가 아닌 참조:', md.count('dl-xref-ext'))
if fail:
    print('\n실패:'); [print('  -', f) for f in fail]; sys.exit(1)
print('\n누락 없음')
