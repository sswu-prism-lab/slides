#!/usr/bin/env python3
"""
tex2vitepress.py — 『딥러닝의 이론적 배경』(kaobook 원고) 한 장을 VitePress 페이지로 변환한다.

    python3 scripts/dlbook/tex2vitepress.py --src /path/to/Neumann --chapter CH06 \
        

원칙
  * TeX 원고가 원본이다. 이 스크립트의 출력(notes/dlbook/chNN/*.md, img/)은 생성물이다.
  * 번호(절·항·식·그림·표·정리류·참고문헌)는 다시 세지 않고 통합본 빌드가 남긴
    chapters/*.aux, main.bbl 에서 읽는다. 그래서 PDF 와 번호가 같다.
  * 모르는 명령·환경을 만나면 조용히 버리지 않고 즉시 실패한다 (누락 방지).
  * 수식은 TeX 그대로 두고 (사용자 매크로만 전개) 사이트의 MathJax 가 조판한다.
  * 그림: 외부 PDF 는 pdftocairo 로 SVG, 본문 TikZ 는 LaTeX 로 따로 조판해 SVG.
"""
import argparse, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

REPO = Path(__file__).resolve().parents[2]
OUT_ROOT = REPO / 'notes' / 'dlbook'
BOOK_TITLE = '딥러닝의 이론적 배경'
# 책 전체 PDF 하나만 둔다 (장별 PDF 는 같은 글꼴을 파일마다 되풀이해 담아 66개에 529 MB 였다).
# 파일은 dlbook-book-pdf 브랜치에 있고, 배포 워크플로가 사이트의 이 경로에 싣는다.
BOOK_PDF = '/dlbook/pdf/DLBook.pdf'
# 책 첫 쪽의 PDF 링크 옆 괄호 끝에 붙는 안내 (예: ', 현재 PDF 버전 조정 중'). 없으면 ''.
BOOK_PDF_STATUS = ''
EN_BOOK_PDF = False      # 영문판(--lang en) 쪽에 영문 책 전체 PDF(DLBook-en.pdf) 내려받기 링크를 달지
BOOK_PDF_LINK = (f'<a :href="withBase(\'{BOOK_PDF}\')" target="_blank" download="DLBook.pdf">책 전체 PDF 내려받기</a>')

# ── 언어: 한국어판(기본) / 영문판(--lang en) ──
# 영문판은 원고의 en/chapters/*.tex 를 읽어 notes/en/dlbook/ 에 쓴다. 번호(aux·bcf)는 한국어 통합본 빌드의 것을
# 그대로 쓴다 (두 판의 라벨이 같다). 아직 번역되지 않은 장을 가리키는 참조는 한국어판 쪽으로 잇는다.
LANG = 'ko'
BASE = '/dlbook/'                      # 사이트 안 경로의 앞머리
KO_OUT = OUT_ROOT                      # 한국어판 출력 (영문판이 번역 안 된 장을 가리킬 때 쓴다)
CHAP_DIR = None                        # 장 원고 디렉터리: <src>/chapters 또는 <tr>/chapters
MAIN_TEX = None                        # 부 제목을 읽는 main.tex: <src>/main.tex 또는 <tr>/main.tex
TR_DIR = None                          # 영문판 원고 디렉터리 (<src>/en)
SIDEBAR_JSON = REPO / 'notes' / '.vitepress' / 'dlbook.sidebar.json'
ABOUT_MD = Path(__file__).with_name('about.md')
T = {
    'unit_ch': '{n}장', 'unit_apx': '부록 {n}', 'unit_closing': '{n}부 마무리',
    'proof': '증명', 'table': '표', 'figure': '그림', 'algorithm': '알고리즘', 'listing': '리스팅',
    'boxes': {'dlcaution': '주의', 'dlconvention': '집필 규약'},
    'xref_ext': '다른 장을 가리키는 참조입니다. 웹판에 그 장이 올라오면 연결됩니다.',
    'xref_ko': '',
    'footnotes': '각주', 'references': '참고문헌', 'index_terms': '이 장의 색인어', 'contents': '이 장의 구성',
    'sb_intro': '머리말', 'sb_about': '책 소개', 'sb_part': '{n}부 · {title}', 'appendices': '부록',
    'toc_part': '{n}부 · {title}', 'toc_vol': '{v}권', 'toc_ch': '{n}장 · {title}',
    'pdf_note': '({pages:,}쪽, 약 {mb} MB{status})',
}
T_EN = {
    'unit_ch': 'Chapter {n}', 'unit_apx': 'Appendix {n}', 'unit_closing': 'Part {n} Closing',
    'proof': 'Proof', 'table': 'Table', 'figure': 'Figure', 'algorithm': 'Algorithm', 'listing': 'Listing',
    'boxes': {'dlcaution': 'Caution', 'dlconvention': 'Convention'},
    'xref_ext': 'This refers to a chapter that is not on the web yet.',
    'xref_ko': 'Korean edition (not yet translated)',
    'footnotes': 'Notes', 'references': 'References', 'index_terms': 'Index terms in this chapter',
    'contents': 'Contents of this chapter',
    'sb_intro': 'Introduction', 'sb_about': 'About the book', 'sb_part': 'Part {n} · {title}', 'appendices': 'Appendices',
    'toc_part': 'Part {n} · {title}', 'toc_vol': 'Vol. {v}', 'toc_ch': 'Chapter {n} · {title}',
    'pdf_note': '({pages:,} pages, about {mb} MB{status})',
}

# ───────────────────────── 낮은 수준 읽기 도구 ─────────────────────────

def read_group(s, i):
    """s[i] == '{' 에서 시작해 짝이 맞는 '}' 까지. (내용, 다음 위치)"""
    assert s[i] == '{', f'{{ 기대: {s[i:i+40]!r}'
    depth, j = 0, i
    while j < len(s):
        c = s[j]
        if c == '\\':
            j += 2
            continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
            if depth == 0:
                return s[i + 1:j], j + 1
        j += 1
    raise ValueError(f'닫히지 않은 중괄호: {s[i:i+60]!r}')


def skip_ws(s, i, newlines=True):
    while i < len(s) and (s[i] in ' \t' or (newlines and s[i] == '\n')):
        i += 1
    return i


def read_arg(s, i):
    i = skip_ws(s, i)
    return read_group(s, i)


def read_opt(s, i):
    """선택 인자 [ ... ] (중괄호 안의 ] 는 무시). 없으면 (None, i)."""
    j = skip_ws(s, i, newlines=False)
    if j >= len(s) or s[j] != '[':
        return None, i
    depth, k = 0, j + 1
    while k < len(s):
        c = s[k]
        if c == '\\':
            k += 2
            continue
        if c == '{':
            depth += 1
        elif c == '}':
            depth -= 1
        elif c == ']' and depth == 0:
            return s[j + 1:k], k + 1
        k += 1
    raise ValueError('닫히지 않은 선택 인자')


def read_env_body(s, i, env):
    """\\begin{env} 직후 위치 i 에서 짝이 맞는 \\end{env} 까지."""
    b, e = '\\begin{' + env + '}', '\\end{' + env + '}'
    depth, j = 1, i
    while True:
        nb, ne = s.find(b, j), s.find(e, j)
        if ne < 0:
            raise ValueError(f'\\end{{{env}}} 없음')
        if 0 <= nb < ne:
            depth += 1
            j = nb + len(b)
        else:
            depth -= 1
            if depth == 0:
                return s[i:ne], ne + len(e)
            j = ne + len(e)


def split_rows(body):
    """여러 줄 수식을 최상위의 \\\\ 로만 나눈다 (aligned·pmatrix·cases 안의 줄바꿈은 건드리지 않는다)."""
    rows, depth, start, i = [], 0, 0, 0
    while i < len(body):
        if body.startswith('\\begin{', i):
            depth += 1
        elif body.startswith('\\end{', i):
            depth -= 1
        elif body.startswith('\\\\', i) and depth == 0:
            rows.append(body[start:i]); i += 2; start = i
            continue
        elif body[i] == '\\':
            i += 2
            continue
        i += 1
    rows.append(body[start:])
    return rows


def split_top(s, sep):
    """sep('\\\\' 또는 '&')으로 나누되, 중괄호·$...$·\\begin…\\end 안에서는 나누지 않는다."""
    parts, depth, brace, math, start, i = [], 0, 0, False, 0, 0
    while i < len(s):
        c = s[i]
        if s.startswith('\\begin{', i):
            depth += 1; i += 6; continue
        if s.startswith('\\end{', i):
            depth -= 1; i += 4; continue
        if depth == 0 and brace == 0 and not math and s.startswith(sep, i) and not (sep == '&' and i and s[i - 1] == '\\'):
            parts.append(s[start:i]); i += len(sep); start = i
            if sep == '\\\\':
                m = re.compile(r'\s*\[[^\]]*\]').match(s, i)      # \\[2pt]
                if m:
                    i = start = m.end()
            continue
        if c == '\\':
            i += 2; continue
        if c == '{':
            brace += 1
        elif c == '}':
            brace -= 1
        elif c == '$':
            math = not math
        i += 1
    parts.append(s[start:])
    return parts


def after_head(head, body):
    """정리류·증명의 머리말 뒤에 본문을 붙인다. 본문이 곧바로 별행 수식·목록 같은 블록으로 시작하면
    머리말과 같은 줄에 둘 수 없으므로 (문단 안에 블록이 들어가 HTML 이 깨진다) 문단을 나눈다."""
    body = body.strip()
    return head + ('\n\n' if re.match(r'<(div|ol|ul|figure|table|blockquote)\b', body) else ' ') + body


def tex_quotes(t):
    """TeX 식 따옴표 ``…'' 를 본문과 같은 “…” 로. (평문 제목, 서지 제목, 수식 안 \\text 에 쓴다.)"""
    return t.replace('``', '“').replace("''", '”')


def math_text_quotes(m):
    """수식 안 \\text{…} 속의 ``…'' 만 “…” 로 바꾼다. \\text 밖의 '' 는 미분 기호(f'')이므로 건드리지 않는다."""
    return re.sub(r'\\text\{((?:[^{}]|\{[^{}]*\})*)\}', lambda k: '\\text{' + tex_quotes(k.group(1)) + '}', m)


def unnest_text_math(m):
    """수식 안 \\text{…$x$…} 의 겹친 $ 를 푼다: \\text{$L$번} → {L\\text{번}}.
    (마크다운의 수식 규칙은 겹친 $ 를 모르고 첫 $ 에서 수식을 닫아 버린다.)"""
    def fix(mt):
        parts = re.split(r'\$([^$]*)\$', mt.group(1))
        return '{' + ''.join((f'\\text{{{p}}}' if p else '') if k % 2 == 0 else p for k, p in enumerate(parts)) + '}'
    return re.sub(r'\\text\{((?:[^{}$]|\$[^$]*\$)*\$[^$]*\$(?:[^{}$]|\$[^$]*\$)*)\}', fix, m)


def svgo(path):
    """SVG 를 svgo 로 줄인다 (scripts/dlbook/svgo.config.mjs). 실행 파일은 환경변수 DLBOOK_SVGO,
    저장소의 node_modules, 없으면 npx 로 svgo 4 를 받아 쓴다. 원본 대비 70% 안팎이 줄어든다."""
    cfg = str(Path(__file__).with_name('svgo.config.mjs'))
    local = REPO / 'node_modules' / '.bin' / 'svgo'
    cmd = ([os.environ['DLBOOK_SVGO']] if os.environ.get('DLBOOK_SVGO') else
           [str(local)] if local.exists() else ['npx', '--yes', 'svgo@4'])
    subprocess.run(cmd + ['-q', '--config', cfg, '-i', str(path), '-o', str(path)], check=True)


def unit_info(name):
    """원고 파일 이름 → 웹판 단위 정보. CH06 → 6장, APX_A → 부록 A, P1_closing → 1부 마무리."""
    if name.startswith('CH'):
        n = int(name[2:])
        return {'kind': 'ch', 'num': str(n), 'slug': f'ch{n:02d}', 'label': T['unit_ch'].format(n=n), 'order': n}
    if name.startswith('APX_'):
        L = name[4:]
        return {'kind': 'apx', 'num': L, 'slug': f'apx-{L.lower()}', 'label': T['unit_apx'].format(n=L), 'order': 100 + ord(L) - 64}
    m = re.fullmatch(r'P(\d)_closing', name)
    if m:
        n = int(m.group(1))
        return {'kind': 'closing', 'num': '', 'slug': f'part{n}-closing', 'label': T['unit_closing'].format(n=n), 'order': n, 'part': n}
    raise ValueError(f'모르는 원고 파일 이름: {name}')


def anchor(key):
    return re.sub(r'[^0-9A-Za-z가-힣]+', '-', key).strip('-')


# ───────────────────────── aux · bbl · bib ─────────────────────────

def load_labels(src):
    labels = {}
    for aux in sorted((src / 'chapters').glob('*.aux')) + [src / 'main.aux']:
        txt = aux.read_text(encoding='utf-8', errors='replace')
        for m in re.finditer(r'\\newlabel\{([^}]+)\}\{', txt):
            key = m.group(1)
            if key.endswith('@cref'):
                continue
            try:
                num, _ = read_group(txt, m.end())
            except Exception:
                continue
            labels[key] = num
    for ip in OUT_ROOT.glob('*/inferred.json'):          # 변환기가 직접 세어 채운 번호 (aux 에 기록이 빠진 정리류)
        for k, v in json.loads(ip.read_text(encoding='utf-8')).items():
            if '@' not in k:
                labels.setdefault(k, v)
    return labels


def load_lists(aux_path):
    """그 장의 .aux 에서 정리류·그림·표·리스팅의 '출현 순서대로의 번호'를 읽는다."""
    txt = aux_path.read_text(encoding='utf-8', errors='replace') if aux_path.exists() else ''
    thm = [(m.group(1), m.group(2)) for m in re.finditer(
        r'\\@writefile\{loe\}\{\\contentsline \{(\w+)\}\{\\ifthmt@listswap [^~]+~([0-9A-Z.]+)\\else', txt)]
    def nums(ext, kind):
        return [m.group(1) for m in re.finditer(
            r'\\@writefile\{%s\}\{\\contentsline \{%s\}\{\\numberline \{([^}]*)\}' % (ext, kind), txt)]
    secs = nums('toc', 'section'), nums('toc', 'subsection')
    def floats(ext, kind):
        # 번호는 원고 순서대로 붙지만 목록(.lof/.lot)에는 쪽에 놓인 순서로 적힌다 (49장: 표 49.11 이 49.10 보다 먼저).
        # 번호 순으로 다시 세워 원고 순서를 되찾는다.
        return sorted(nums(ext, kind), key=lambda x: [(0, int(p), '') if p.isdigit() else (1, 0, p) for p in x.split('.')])
    return thm, floats('lof', 'figure'), floats('lot', 'table'), floats('lol', 'lstlisting'), floats('loa', 'algocf'), secs


def load_bib_order(src):
    """참고문헌 번호. kaobiblio 는 sorting=none 이므로 번호는 '책 전체에서 처음 인용된 순서'다.
    그 순서는 main.bcf 의 citekey 목록에 그대로 적혀 있다 (biber 가 읽는 입력).
    main.bbl 은 biber 를 다시 돌리지 않으면 낡은 채로 남으므로 쓰지 않는다.
    audit.py 가 원고에서 직접 센 순서(source_cite_order)와 이 값이 같은지 대조한다."""
    txt = (src / 'main.bcf').read_text(encoding='utf-8', errors='replace')
    order = {}
    for k in re.findall(r'<bcf:citekey order="\d+"[^>]*>([^<]+)</bcf:citekey>', txt):
        if k not in order:
            order[k] = len(order) + 1
    return order


def source_cite_order(src):
    """main.tex 가 싣는 순서대로 원고를 읽어 인용 키의 첫 등장 순서를 직접 센다 (biber·bcf 없이)."""
    main = re.sub(r'(?<!\\)%.*', '', (src / 'main.tex').read_text(encoding='utf-8'))
    files = []
    for m in re.finditer(r'\\(dlch|dlplain|dlapx|include|input)\{([^}]*)\}(?:\{([^}]*)\})?', main):
        k, a, b = m.groups()
        f = {'dlch': f'chapters/CH{a}', 'dlplain': f'chapters/{a}', 'dlapx': f'chapters/{b}'}.get(k, a)
        p = src / (f if f.endswith('.tex') else f + '.tex')
        if p.exists() and 'bookconfig' not in f:
            files.append(p)
    pat = re.compile(r'\\(?:sidecite|cite|parencite|textcite|footcite|citeauthor\*?|nocite)(?:\[[^\]]*\])*\{([^}]*)\}')
    order = {}
    for p in files:
        t = re.sub(r'(?<!\\)%.*', '', p.read_text(encoding='utf-8'))
        for m in pat.finditer(t):
            for k in m.group(1).split(','):
                if k.strip() and k.strip() not in order:
                    order[k.strip()] = len(order) + 1
    return order


def parse_bib(src):
    txt = (src / 'main.bib').read_text(encoding='utf-8', errors='replace')
    entries = {}
    for m in re.finditer(r'@(\w+)\s*\{\s*([^,\s]+)\s*,', txt):
        typ, key = m.group(1).lower(), m.group(2)
        if typ in ('comment', 'string', 'preamble'):
            continue
        i, fields = m.end(), {}
        while True:
            fm = re.compile(r'\s*([A-Za-z]+)\s*=\s*').match(txt, i)
            if not fm:
                break
            i = fm.end()
            if txt[i] == '{':
                val, i = read_group(txt, i)
            elif txt[i] == '"':
                j = txt.index('"', i + 1)
                val, i = txt[i + 1:j], j + 1
            else:
                vm = re.compile(r'[^,}\s]+').match(txt, i)
                val, i = vm.group(0), vm.end()
            fields[fm.group(1).lower()] = val
            cm = re.compile(r'\s*,').match(txt, i)
            if cm:
                i = cm.end()
        fields['_type'] = typ
        entries[key] = fields
    return entries


ACCENTS = {"'": '\u0301', '`': '\u0300', '"': '\u0308', '^': '\u0302', '~': '\u0303', 'c': '\u0327', 'v': '\u030c', 'u': '\u0306', '=': '\u0304', '.': '\u0307', 'H': '\u030b', 'k': '\u0328'}
SPECIAL = {'ss': 'ß', 'o': 'ø', 'O': 'Ø', 'l': 'ł', 'L': 'Ł', 'ae': 'æ', 'AE': 'Æ', 'aa': 'å', 'AA': 'Å', 'i': 'ı', '&': '&', '_': '_', '%': '%', '$': '$', '#': '#'}


def detex_plain(t):
    """참고문헌 필드용: 악센트·중괄호를 걷어 평문으로."""
    import unicodedata
    def acc(m):
        return unicodedata.normalize('NFC', m.group(2) + ACCENTS[m.group(1)])
    t = re.sub(r"\\(['`\"^~=.]|[cvuHk](?![a-zA-Z]))\s*\{?\\?([a-zA-Zı])\}?", acc, t)
    t = re.sub(r'\\(ss|o|O|l|L|ae|AE|aa|AA|i|&|_|%|\$|#)(?![a-zA-Z])\s*', lambda m: SPECIAL[m.group(1)], t)
    t = re.sub(r'\\url\s*\{([^}]*)\}', r'\1', t)
    t = tex_quotes(t.replace('~', ' ').replace('--', '–'))
    t = re.sub(r'\\(emph|textit|textbf|textsc|mathrm|text)\s*', '', t)
    t = t.replace('{', '').replace('}', '')
    return re.sub(r'\s+', ' ', t).strip()


def bib_authors(f):
    raw = f.get('author') or f.get('editor') or ''
    people = []
    for a in re.split(r'\s+and\s+', raw.strip()):
        a = a.strip()
        if not a:
            continue
        if a == 'others':
            people.append(('et al.', ''))
            continue
        if a.startswith('{') and a.endswith('}'):
            people.append((detex_plain(a), ''))
        elif ',' in a:
            fam, giv = a.split(',', 1)
            people.append((detex_plain(fam), detex_plain(giv)))
        else:
            parts = detex_plain(a).split(' ')
            people.append((parts[-1], ' '.join(parts[:-1])))
    return people


# ───────────────────────── 변환기 ─────────────────────────

THM = {  # 환경 → (표시 이름, 라벨 접두어)
    'theorem': ('정리', 'thm'), 'proposition': ('명제', 'prop'), 'lemma': ('보조정리', 'lemma'),
    'corollary': ('따름정리', 'cor'), 'definition': ('정의', 'def'), 'assumption': ('가정', 'assum'),
    'remark': ('비고', 'remark'), 'example': ('예제', 'example'), 'exercise': ('연습', 'exercise'),
}
REFS = {  # \refX → (접두어, 서식)
    'refch': ('ch', '{n}장'), 'refapx': ('ch', '부록 {n}'), 'refsec': ('sec', '{n}절'), 'refsubsec': ('subsec', '{n}항'),
    'reffig': ('fig', '그림 {n}'), 'reftab': ('tab', '표 {n}'), 'refeq': ('eq', '식&nbsp;({n})'),
    'refdef': ('def', '정의&nbsp;{n}'), 'refthm': ('thm', '정리&nbsp;{n}'), 'refprop': ('prop', '명제&nbsp;{n}'),
    'reflemma': ('lemma', '보조정리&nbsp;{n}'), 'refremark': ('remark', '비고&nbsp;{n}'),
    'refexercise': ('exercise', '연습&nbsp;{n}'), 'refexample': ('example', '예제 {n}'),
    'refalg': ('alg', '알고리즘&nbsp;{n}'), 'refcor': ('cor', '따름정리&nbsp;{n}'), 'refassum': ('assum', '가정 {n}'),
    'Refeq': ('eq', '식&nbsp;({n})'),
}
THM_EN = {
    'theorem': ('Theorem', 'thm'), 'proposition': ('Proposition', 'prop'), 'lemma': ('Lemma', 'lemma'),
    'corollary': ('Corollary', 'cor'), 'definition': ('Definition', 'def'), 'assumption': ('Assumption', 'assum'),
    'remark': ('Remark', 'remark'), 'example': ('Example', 'example'), 'exercise': ('Exercise', 'exercise'),
}
REFS_EN = {
    'refch': ('ch', 'Chapter {n}'), 'refapx': ('ch', 'Appendix {n}'), 'refsec': ('sec', 'Section {n}'),
    'refsubsec': ('subsec', 'Section {n}'), 'reffig': ('fig', 'Figure {n}'), 'reftab': ('tab', 'Table {n}'),
    'refeq': ('eq', 'Eq.&nbsp;({n})'), 'Refeq': ('eq', 'Equation&nbsp;({n})'),
    'refdef': ('def', 'Definition&nbsp;{n}'), 'refthm': ('thm', 'Theorem&nbsp;{n}'), 'refprop': ('prop', 'Proposition&nbsp;{n}'),
    'reflemma': ('lemma', 'Lemma&nbsp;{n}'), 'refremark': ('remark', 'Remark&nbsp;{n}'),
    'refexercise': ('exercise', 'Exercise&nbsp;{n}'), 'refexample': ('example', 'Example {n}'),
    'refalg': ('alg', 'Algorithm&nbsp;{n}'), 'refcor': ('cor', 'Corollary&nbsp;{n}'), 'refassum': ('assum', 'Assumption {n}'),
}
LABS = {'labch': 'ch', 'labsec': 'sec', 'labsubsec': 'subsec', 'labfig': 'fig', 'labtab': 'tab', 'labeq': 'eq',
        'labdef': 'def', 'labthm': 'thm', 'labprop': 'prop', 'lablemma': 'lemma', 'labremark': 'remark',
        'labexample': 'example', 'labexercise': 'exercise', 'labalg': 'alg', 'labcor': 'cor', 'labassum': 'assum'}
# 조판 전용 명령: 웹에는 대응물이 없어 의도적으로 버린다 (감사 보고서에 개수를 적는다).
LAYOUT_NOARG = {'clearpage', 'newpage', 'vfill', 'hfill', 'centering', 'medskip', 'bigskip', 'smallskip',
                'noindent', 'allowbreak', 'margintoc', 'par', 'small', 'footnotesize', 'scriptsize', 'normalsize', 'large',
                'tiny', 'raggedright', 'normalfont', 'toprule', 'midrule', 'bottomrule', 'relax'}
LAYOUT_ARG = {'phantom': 1, 'marginpar': 1, 'setchapterstyle': 1, 'vspace': 1, 'hspace': 1, 'pagelayout': 1, 'setlength': 2}
COLORS = {'swviolet': '#582f82', 'okOrange': '#E69F00', 'okSky': '#56B4E9', 'okGreen': '#009E73',
          'okYellow': '#F0E442', 'okBlue': '#0072B2', 'okVerm': '#D55E00', 'okPurple': '#CC79A7',
          'black': 'inherit', 'red': '#c0392b', 'blue': '#0072B2', 'gray': '#777'}
# 본문 글자가 마크다운·Vue 문법으로 읽히지 않도록 HTML 개체로 바꾼다.
MD_ESC = {'*': '&#42;', '_': '&#95;', '[': '&#91;', ']': '&#93;', '<': '&lt;', '>': '&gt;', '|': '&#124;', '&': '&amp;',
          '\t': ' ', '#': '&#35;', '^': '&#94;', '{': '&#123;', '}': '&#125;', '`': '&#96;'}


# 원고(kaobook)의 각주 표지는 숫자가 아니라 기호다 (LaTeX \fnsymbol 순서, 장마다 새로 시작).
FNSYM = ['*', '†', '‡', '§', '¶', '‖', '**', '††', '‡‡']


def fnmark(k):
    return FNSYM[k - 1] if k <= len(FNSYM) else str(k)


def esc(t):
    return ''.join(MD_ESC.get(c, c) for c in t)


class Converter:
    def __init__(self, src, chap, pdf=None):
        self.src, self.chap = src, chap
        self.unit = unit_info(chap) if chap != 'CH00' else {'kind': 'ch', 'num': '0', 'slug': 'ch00', 'label': '', 'order': 0}
        self.chnum = self.unit['num']
        self.slug = self.unit['slug']
        self.out = OUT_ROOT / self.slug
        self.img = self.out / 'img'
        self.pdf = pdf
        self.labels = load_labels(src)
        self.thmq, self.figq, self.tabq, self.lstq, self.algq, (self.secq, self.subq) = load_lists(src / 'chapters' / f'{chap}.aux')
        self.bibnum, self.bib = load_bib_order(src), parse_bib(src)
        self.macros = self.load_macros()
        self.math, self.code = [], []
        self.labelpage = {}           # label key → (page, anchor id)
        self.unresolved_secmarks = []  # §번호 가운데 책에 그 장·절·항이 없는 것
        self.up = '../'               # 다른 단위로 가는 상대 경로의 앞머리 (들어가며·맺으며는 './')
        self.page = 'index'
        self.eqn = self.fn = self.idxn = 0
        self.page_fns, self.page_cites = [], []
        self.index_terms = []
        self.dropped, self.stats = {}, {}
        self.tikz_n = 0
        self.pending_margin = []
        self.extra_ids = []
        self.inferred = {}
        self.alg_blocks, self.alg_progs, self.alg_funcs = {}, {}, {}
        # 이미 변환된 다른 장의 라벨 위치 (장 사이 참조를 링크로 잇는 데 쓴다)
        self.other = {}
        for lp in OUT_ROOT.glob('*/labels.json'):
            if lp.parent.name != self.slug:
                for k, (pg, aid) in json.loads(lp.read_text(encoding='utf-8')).items():
                    self.other[k] = (lp.parent.name, pg, aid)
        self.other_ko = {}                 # 영문판: 한국어판에만 있는 장의 라벨 위치
        if LANG != 'ko':
            for lp in KO_OUT.glob('*/labels.json'):
                for k, (pg, aid) in json.loads(lp.read_text(encoding='utf-8')).items():
                    self.other_ko.setdefault(k, (lp.parent.name, pg, aid))

    # ── 사용자 수학 매크로 (main.tex 의 인자 없는 \newcommand / \providecommand) ──
    def load_macros(self):
        txt = (self.src / 'main.tex').read_text(encoding='utf-8')
        mac = {}
        for m in re.finditer(r'\\(?:newcommand|providecommand|renewcommand)\{\\([A-Za-z]+)\}\{', txt):
            line_start = txt.rfind('\n', 0, m.start()) + 1
            if txt[line_start:m.start()].strip().startswith('%'):
                continue
            body, _ = read_group(txt, m.end() - 1)
            if '#' not in body and m.group(1) not in LABS and not m.group(1).startswith('dl'):
                mac[m.group(1)] = body
        return mac

    def count(self, k):
        self.stats[k] = self.stats.get(k, 0) + 1

    # ── 수식 ──
    def mathfix(self, m):
        # 수식 안의 인용: 번호만 글자로 싣고 (말풍선은 달 수 없다) 쪽 끝 참고문헌에는 올린다.
        def mcite(keys, wrap):
            nums = []
            for k in [t.strip() for t in keys.split(',') if t.strip()]:
                if k not in self.bib or k not in self.bibnum:
                    raise KeyError(f'참고문헌 키 없음: {k}')
                if k not in self.page_cites:
                    self.page_cites.append(k)
                self.count('cite')
                nums.append(str(self.bibnum[k]))
            t = '[' + ', '.join(nums) + ']'
            return f'\\text{{{t}}}' if wrap else t
        def mref(x):
            name, key = x.group(1), x.group(2)
            if name in REFS:
                pre, fmt = REFS[name]
                self.count('xref'); self.count('xref_in_math')
                return '\\text{' + fmt.format(n=self.labels[f'{pre}:{key}']).replace('&nbsp;', ' ') + '}'
            return x.group(0)
        if '\\ref' in m:
            m = re.sub(r'\\(ref[a-z]+)\{([^}]*)\}', mref, m)
        if '\\mycmt' in m:                          # 수식 안의 영문 병기 → 위첨자 글자
            def gl(x):
                self.count('gloss')
                return x.group(1) + '}^{\\text{' + x.group(2) + '}}\\text{'
            m = re.sub(r'(\\text\{[^{}]*)\\mycmt\{([^}]*)\}', gl, m)
            m = m.replace('\\text{}', '')
            m = re.sub(r'\\mycmt\{([^}]*)\}', lambda x: (self.count('gloss'), '^{\\text{' + x.group(1) + '}}')[1], m)
        if 'cite{' in m:
            CITE = r'\\(?:sidecite|cite|footcite)\{([^}]*)\}'
            m = re.sub(r'(\\text\{[^{}]*)' + CITE, lambda x: x.group(1) + mcite(x.group(2), False), m)   # \text{…} 안
            m = re.sub(CITE, lambda x: mcite(x.group(1), True), m)                                        # 그 밖
        for _ in range(3):
            m = re.sub(r'\\([A-Za-z]+)(?![A-Za-z])',
                       lambda x: self.macros[x.group(1)] if x.group(1) in self.macros else x.group(0), m)
        m = re.sub(r'\\(nonumber|notag)\b', '', m)
        m = unnest_text_math(m)
        m = re.sub(r'\\text\{\s*\\bfseries\s*', r'\\textbf{', m)
        m = m.replace('\\bm{', '\\boldsymbol{')
        m = re.sub(r'\\textsc\s*\{', r'\\text{', m)      # MathJax 에는 \textsc 가 없다 (작은 대문자는 보통 글자로)
        def ref(x):
            return self.labels.get(x.group(1), '??')
        m = re.sub(r'\\ref\*?\{([^}]*)\}', ref, m)
        return m

    def inline_math(self, m):
        m = re.sub(r'\s+', ' ', self.mathfix(m)).strip()
        self.math.append(('i', math_text_quotes(m)))
        self.count('inline_math')
        return f'@@M{len(self.math)-1}@@'

    def display_math(self, body, env='equation*', numbered=False):
        key = None
        body_raw = body
        if numbered and env in ('align', 'gather', 'multline', 'alignat', 'flalign'):
            return self.multiline_numbered(env, body_raw)
        lm = re.search(r'\\labeq\{([^}]*)\}|\\label\{eq:([^}]*)\}', body)
        if lm:
            key = 'eq:' + (lm.group(1) or lm.group(2))
            body = body[:lm.start()] + body[lm.end():]
        if re.search(r'\\lab[a-z]+\{|\\label\{', body):
            raise ValueError('수식 안에 처리하지 못한 라벨: ' + body[:80])
        body = body.replace('\\qedhere', '\\tag*{$\\square$}')       # 증명 끝 표시가 식의 번호 자리에 온다
        body = self.mathfix(body)
        body = '\n'.join(l.strip() for l in body.strip().splitlines() if l.strip())
        base = env.rstrip('*')
        if base in ('align', 'gather', 'multline', 'alignat', 'flalign'):
            if numbered:
                return self.multiline_numbered(base, body_raw)
            inner = {'align': 'aligned', 'gather': 'gathered', 'multline': 'gathered'}[base]
            if '\\tag' in body:                       # aligned·gathered 안에는 \tag 를 둘 수 없다
                inner = {'align': 'align*', 'gather': 'gather*', 'multline': 'gather*'}[base]
            body = f'\\begin{{{inner}}}\n{body}\n\\end{{{inner}}}'
        aid = ''
        if numbered:
            self.eqn += 1
            num = f'{self.chnum}.{self.eqn}'
            if key:
                assert self.labels.get(key) == num, f'식 번호 불일치 {key}: aux={self.labels.get(key)} 계산={num}'
                self.labelpage[key] = (self.page, anchor(key))
                aid = f' id="{anchor(key)}"'
            body += f' \\tag{{{num}}}'
        self.math.append(('d', math_text_quotes(body)))
        self.count('display_math_numbered' if numbered else 'display_math')
        return f'\n\n<div class="dl-eq"{aid}>\n\n@@M{len(self.math)-1}@@\n\n</div>\n\n'

    def multiline_numbered(self, base, body):
        """번호 있는 align/gather: \\nonumber·\\notag 가 없는 줄마다 번호가 붙는다 (LaTeX 와 같은 규칙)."""
        if base not in ('align', 'gather'):
            raise NotImplementedError(f'번호 있는 {base} 는 아직 지원하지 않는다')
        rows = split_rows(body)
        out, first_id = [], ''
        for r in rows:
            if not r.strip():
                continue
            qed = '\\qedhere' in r                      # \qedhere 줄은 번호 대신 □ 를 단다 (LaTeX 도 번호를 주지 않는다)
            r = r.replace('\\qedhere', '')
            nonum = qed or bool(re.search(r'\\(nonumber|notag)\b', r))
            key = None
            lm = re.search(r'\\labeq\{([^}]*)\}|\\label\{eq:([^}]*)\}', r)
            if lm:
                key = 'eq:' + (lm.group(1) or lm.group(2))
                r = r[:lm.start()] + r[lm.end():]
            r = ' '.join(self.mathfix(r).split())
            if qed:
                r += ' \\tag*{$\\square$}'
            if nonum and key:                           # 번호 없는 줄에 붙은 라벨: 위치만 등록 (번호는 aux 값 그대로)
                self.labelpage[key] = (self.page, anchor(key))
                self.extra_ids.append(anchor(key))
            if not nonum:
                self.eqn += 1
                num = f'{self.chnum}.{self.eqn}'
                if key:
                    assert self.labels.get(key) == num, f'식 번호 불일치 {key}: aux={self.labels.get(key)} 계산={num}'
                    self.labelpage[key] = (self.page, anchor(key))
                    first_id = first_id or anchor(key)
                    self.extra_ids.append(anchor(key))
                r += f' \\tag{{{num}}}'
                self.count('display_math_numbered')
            out.append(r)
        ids = self.extra_ids; self.extra_ids = []
        spans = ''.join(f'<span id="{x}"></span>' for x in ids[1:])
        aid = f' id="{ids[0]}"' if ids else ''
        self.math.append(('d', math_text_quotes(f'\\begin{{{base}}}\n' + ' \\\\\n'.join(out) + f'\n\\end{{{base}}}')))
        self.count('env_numbered_multiline')
        return f'\n\n<div class="dl-eq"{aid}>{spans}\n\n@@M{len(self.math)-1}@@\n\n</div>\n\n'

    # ── 참조 ──
    def ref(self, key, text):
        return f'@@R{{{key}|{text}}}@@'

    def register(self, key, aid=None):
        self.labelpage[key] = (self.page, aid or anchor(key))
        return anchor(key)

    def bibtxt(self, t):
        """서지 필드를 본문에 싣는다. $…$ 는 수식으로 넘기고 나머지는 평문으로."""
        parts = re.split(r'\$([^$]*)\$', t)
        return ''.join(esc(detex_plain(p)) + (' ' if p.endswith(' ') else '') if k % 2 == 0 else self.inline_math(p) for k, p in enumerate(parts)).strip()

    # ── 인용 ──
    def cite(self, keys):
        parts = []
        for k in [x.strip() for x in keys.split(',') if x.strip()]:
            if k not in self.bib or k not in self.bibnum:
                raise KeyError(f'참고문헌 키 없음: {k}')
            f, n = self.bib[k], self.bibnum[k]
            people = bib_authors(f)
            who = people[0][0] + (' et al.' if len(people) > 1 else '') if people else ''
            year = detex_plain(f.get('year', '') or f.get('date', '')[:4]) or 'n.d.'
            title = self.bibtxt(f.get('title', ''))
            if k not in self.page_cites:
                self.page_cites.append(k)
            self.count('cite')
            parts.append(f'<span class="dl-cite" tabindex="0"><a href="#ref-{anchor(k)}">&#91;{n}&#93;</a>'
                         f'<span class="dl-cite-pop">&#91;{n}&#93; {esc(who)} ({year}), <em>{title}</em></span></span>')
        return ''.join(parts)

    def bib_entry_html(self, k):
        f, n = self.bib[k], self.bibnum[k]
        people = bib_authors(f)
        names = [(g + ' ' + fam).strip() for fam, g in people]
        who = ', '.join(names)
        bits = [esc(who) + '.' if who else '', f'<em>{self.bibtxt(f.get("title", ""))}</em>.']
        venue = f.get('journal') or f.get('booktitle') or f.get('publisher') or f.get('howpublished') or f.get('institution') or f.get('school') or ''
        if venue:
            v = esc(detex_plain(venue))
            for extra, fmt in (('volume', ' {}'), ('number', '({})'), ('pages', ', {}')):
                if f.get(extra) and (f.get('journal')):
                    v += fmt.format(esc(detex_plain(f[extra])))
            bits.append(v + ',')
        bits.append(esc(detex_plain(f.get('year', '') or f.get('date', '')[:4]) or 'n.d.') + '.')
        link = f.get('url') or (('https://doi.org/' + f['doi']) if f.get('doi') else '') or \
            (('https://arxiv.org/abs/' + f['eprint']) if f.get('eprint') else '')
        if link:
            link = detex_plain(link).replace(' ', '')
            bits.append(f'<a href="{link}" target="_blank" rel="noreferrer">{esc(link)}</a>')
        return f'<li id="ref-{anchor(k)}">\n\n<span class="dl-ref-num">&#91;{n}&#93;</span> ' + ' '.join(b for b in bits if b) + '\n\n</li>'

    # ── 본문 스캐너 ──
    def conv(self, s):
        out, i, n = [], 0, len(s)
        while i < n:
            c = s[i]
            if c == '\\':
                m = re.compile(r'\\([a-zA-Z]+\*?|.)', re.S).match(s, i)
                name, i = m.group(1), m.end()
                if name == 'begin':
                    env, i = read_group(s, i)
                    body, i = read_env_body(s, i, env)
                    html = self.env(env, body)
                    if env == 'marginfigure' and re.match(r'\s*\\subsection', s[i:]):
                        self.pending_margin.append(html)      # 제목 바로 앞의 여백 그림은 제목 뒤에 놓는다
                    else:
                        out.append(html)
                    continue
                if name in ('bfseries', 'itshape', 'color', 'boldmath'):   # 그룹 끝까지 유효한 선언
                    if name == 'color':
                        col, i = read_arg(s, i)
                        rest = self.conv(s[i:])
                        out.append(f'<span style="color:{self.color(col)}">{rest}</span>')
                    elif name == 'boldmath':
                        out.append(self.conv(s[i:]))
                    else:
                        tag = 'strong' if name == 'bfseries' else 'em'
                        out.append(f'<{tag}>{self.conv(s[i:]).strip()}</{tag}>')
                    break
                txt, i = self.cmd(name, s, i)
                out.append(txt)
            elif c == '$':
                if s.startswith('$$', i):
                    j = s.index('$$', i + 2)
                    out.append(self.display_math(s[i + 2:j]))
                    i = j + 2
                else:
                    j, depth = i + 1, 0
                    while s[j] != '$' or depth > 0:
                        if s[j] == '\\':
                            j += 2
                            continue
                        depth += (s[j] == '{') - (s[j] == '}')
                        j += 1
                    inner = s[i + 1:j].strip()
                    if re.fullmatch(r'\\(ref[a-z]*\*?|eqref)\{[^}]*\}', inner):   # $\refeq{…}$: 수식 모드에 싸인 참조
                        self.count('xref_in_math')
                        out.append(self.conv(inner))
                    else:
                        out.append(self.inline_math(inner))
                    i = j + 1
            elif c == '{':
                inner, i = read_group(s, i)
                out.append(self.conv(inner))
            elif c == '}':
                raise ValueError('짝 없는 }: ' + s[max(0, i - 40):i + 20])
            elif c == '~':
                out.append('&nbsp;'); i += 1
            elif c == '`':
                if s.startswith('``', i):
                    out.append('“'); i += 2
                else:
                    out.append('‘'); i += 1
            elif c == "'":
                if s.startswith("''", i):
                    out.append('”'); i += 2
                else:
                    out.append('’'); i += 1
            elif c == '-':
                if s.startswith('---', i):
                    out.append('—'); i += 3
                elif s.startswith('--', i):
                    out.append('–'); i += 2
                else:
                    out.append('-'); i += 1
            elif c == '\n':
                m = re.compile(r'\n[ \t]*(\n[ \t]*)+').match(s, i)
                if m:
                    out.append('\n\n'); i = m.end()
                else:
                    out.append(' '); i += 1
            elif c in '&#^_':
                raise ValueError(f'본문에 날것의 {c!r}: ' + s[max(0, i - 40):i + 20])
            else:
                out.append(MD_ESC.get(c, c)); i += 1
        return ''.join(out)

    def color(self, col):
        base = col.split('!')[0]
        if base not in COLORS:
            raise KeyError('모르는 색: ' + col)
        return COLORS[base]

    def cmd(self, name, s, i):
        # 악센트 (\'e, \"o, \^a …)와 특수 글자 (\L, \o, \ss …)
        if name in ACCENTS and (len(name) == 1 and not name.isalpha() or name in 'cvuHk') and name not in ('.',):
            import unicodedata
            j = skip_ws(s, i, newlines=False)
            if j < len(s) and s[j] == '{':
                a, j2 = read_group(s, j)
            elif j < len(s) and s[j].isalpha():
                a, j2 = s[j], j + 1
            else:
                a = None
            if a is not None and len(a) == 1 and a.isalpha():
                return unicodedata.normalize('NFC', a + ACCENTS[name]), j2
        if name in ('L', 'l', 'o', 'O', 'ss', 'ae', 'AE', 'aa', 'AA', 'i'):
            return SPECIAL[name], skip_ws(s, i, newlines=False) if s[i:i + 1] == ' ' else i
        # 기호 하나짜리
        if len(name) == 1 and not name.isalpha():
            if name == '\\':
                opt, i = read_opt(s, i)
                return '<br>', i
            return {',': '\u2009', ' ': ' ', '\n': ' ', '%': '%', '&': '&amp;', '#': '&#35;', '_': '&#95;', '$': '&#36;',
                    '{': '&#123;', '}': '&#125;', '-': '', '/': '', ';': ' ', '!': '', '@': ''}[name], i
        if name in LAYOUT_NOARG:
            self.dropped[name] = self.dropped.get(name, 0) + 1
            return '', i
        if name in LAYOUT_ARG:
            self.dropped[name] = self.dropped.get(name, 0) + 1
            for _ in range(LAYOUT_ARG[name]):
                _, i = read_arg(s, i)
            return '', i
        if name == 'emergencystretch':                 # 영문판 문단 하나의 조판 여유 {\emergencystretch=4em …\par}
            m = re.match(r'\s*=?\s*[\d.]+\s*(?:em|ex|pt|cm|mm|in)\s?', s[i:])
            if not m:
                raise KeyError(f'\\emergencystretch 뒤에 길이가 없다: …{s[i:i+30]!r}')
            self.dropped[name] = self.dropped.get(name, 0) + 1
            return '', i + m.end()
        if name == 'setcounter':
            a, i = read_arg(s, i); b, i = read_arg(s, i)
            if a not in ('margintocdepth', 'tocdepth', 'secnumdepth'):      # 번호를 바꾸는 \setcounter 는 조용히 넘기면 안 된다
                raise KeyError(f'\\setcounter{{{a}}} 는 처리하지 않는다')
            self.dropped[name] = self.dropped.get(name, 0) + 1
            return '', i
        if name == 'setchapterpreamble':
            _, i = read_opt(s, i); _, i = read_arg(s, i)
            self.dropped[name] = self.dropped.get(name, 0) + 1
            return '', i
        if name in ('emph', 'textit'):
            a, i = read_arg(s, i); return f'<em>{self.conv(a)}</em>', i
        if name == 'textbf':
            a, i = read_arg(s, i); return f'<strong>{self.conv(a)}</strong>', i
        if name == 'texttt':
            a, i = read_arg(s, i); return f'<code v-pre>{self.conv(a)}</code>', i
        if name in ('textrm', 'textnormal', 'textup', 'mbox'):
            a, i = read_arg(s, i); return self.conv(a), i
        if name == 'shortstack':                  # 영문판 표 머리의 두 줄 \shortstack[r]{A\\B}: 웹 표는 스스로 줄을 바꾸므로 한 줄로 잇는다
            _, i = read_opt(s, i); a, i = read_arg(s, i)
            return self.conv(re.sub(r'\\\\(?:\[[^\]]*\])?\s*', ' ', a)), i
        if name == 'textsc':
            a, i = read_arg(s, i); return f'<span class="dl-sc">{self.conv(a)}</span>', i
        if name == 'textsuperscript':
            a, i = read_arg(s, i); return f'<sup>{self.conv(a)}</sup>', i
        if name == 'underline':
            a, i = read_arg(s, i); return f'<u>{self.conv(a)}</u>', i
        if name == 'textcolor':
            c, i = read_arg(s, i); a, i = read_arg(s, i)
            return f'<span style="color:{self.color(c)}">{self.conv(a)}</span>', i
        if name == 'mycmt':                       # 본문 위첨자 영문 병기 → 기존 노트의 .gloss 관례
            a, i = read_arg(s, i); self.count('gloss')
            return f'<span class="gloss">{self.conv(a)}</span>', i
        if name == 'texorpdfstring':
            a, i = read_arg(s, i); _, i = read_arg(s, i); return self.conv(a), i
        if name == 'korean':                      # 영문판에서 일부러 남긴 한국어
            a, i = read_arg(s, i); self.count('korean_kept')
            return f'<span lang="ko">{self.conv(a)}</span>', i
        if name == 'lettrine':
            _, i = read_opt(s, i); a, i = read_arg(s, i); b, i = read_arg(s, i)
            a = re.sub(r'\\color\{[^}]*\}', '', a)
            return f'<span class="dl-lettrine">{self.conv(a)}</span>{self.conv(b)}', i
        if name == 'prism':
            cols = ['188,90,93', '242,221,134', '111,142,114', '75,85,210', '119,94,145']
            return ''.join(f'<span style="color:rgb({c})">{ch}</span>' for c, ch in zip(cols, 'PRISM')), i
        if name == 'qedhere':
            return '<span class="dl-qed">□</span>', i
        if name == 'decorule':
            return '\n\n<hr class="dl-decorule">\n\n', i
        if name in self.alg_funcs:                   # 알고리즘의 사용자 함수 \FDel{인자} → 삭제(인자)
            a, i = read_arg(s, i)
            return f'<code v-pre>{self.conv(self.alg_funcs[name])}</code>({self.conv(a)})', i
        if name in ('quad', 'qquad', 'enspace'):
            return '\u2003' if name != 'enspace' else '\u2002', i
        if name == 'KwTo':
            return '<span class="dl-alg-kw">to</span>', i
        if name in ('Return', 'KwRet'):
            return '<span class="dl-alg-kw">return</span> ', i
        if name in ('dots', 'ldots'):
            return '…', i
        if name == 'S':
            # §2.4.2, §3.2, §10장, §A.4 처럼 번호가 바로 붙으면 그 장·절·항으로 가는 링크로 만든다.
            m = re.compile(r'[\s~]*(\d+|[A-I](?=\.\d))((?:\.\d+){0,2})').match(s, i)
            if not m:
                return '§', i
            num = m.group(1) + m.group(2)
            kind = ('ch', 'sec', 'subsec')[num.count('.')]
            self.count('secmark')
            return self.ref(f'{kind}:#{num}', '§' + num), m.end()
        if name == 'LaTeX':
            return 'LaTeX', i
        if name == 'url':
            a, i = read_arg(s, i); self.count('url')
            return f'<a href="{a}" target="_blank" rel="noreferrer">{esc(a)}</a>', i
        if name == 'href':
            u, i = read_arg(s, i); a, i = read_arg(s, i)
            return f'<a href="{u}" target="_blank" rel="noreferrer">{self.conv(a)}</a>', i
        if name == 'index':
            a, i = read_arg(s, i)
            self.idxn += 1; self.count('index')
            aid = f'idx-{self.idxn}'
            self.index_terms.append((a, self.page, aid))
            return f'<span class="dl-idx" id="{aid}"></span>', i
        if name == 'footnote':
            a, i = read_arg(s, i)
            self.fn += 1; k = self.fn; self.count('footnote')
            self.page_fns.append((k, self.conv(a).strip()))
            return f'<sup class="dl-fnref"><a href="#fn-{k}" id="fnref-{k}">{esc(fnmark(k))}</a></sup>', i
        if name == 'marginnote':
            _, i = read_opt(s, i); a, i = read_arg(s, i); self.count('marginnote')
            return f'<span class="dl-marginnote">{self.conv(a).strip()}</span>', i
        if name == 'sidenote':
            _, i = read_opt(s, i); a, i = read_arg(s, i); self.count('sidenote')
            return f'<span class="dl-marginnote">{self.conv(a).strip()}</span>', i
        if name in ('sidecite', 'cite', 'parencite', 'textcite', 'footcite'):
            _, i = read_opt(s, i); _, i = read_opt(s, i); _, i = read_opt(s, i)
            a, i = read_arg(s, i)
            return self.cite(a), i
        if name in REFS:
            a, i = read_arg(s, i)
            pre, fmt = REFS[name]
            key = f'{pre}:{a}'
            if key not in self.labels:
                raise KeyError(f'aux 에 없는 라벨: {key}')
            self.count('xref')
            return self.ref(key, fmt.format(n=self.labels[key])), i
        if name == 'hyperref':                       # \hyperref[라벨]{글}: 라벨로 가는 링크
            key, i = read_opt(s, i); a, i = read_arg(s, i)
            text = self.conv(a)
            self.count('xref')
            if key is None or '}' in text or '|' in text:
                return text, i
            return self.ref(key, text), i
        if name in ('ref', 'ref*'):
            a, i = read_arg(s, i)
            if a not in self.labels:
                raise KeyError(f'aux 에 없는 라벨: {a}')
            self.count('xref')
            return self.ref(a, self.labels[a]), i
        if name == 'eqref':
            a, i = read_arg(s, i); self.count('xref')
            return self.ref(a, f'({self.labels[a]})'), i
        if name in LABS or name == 'label':
            a, i = read_arg(s, i)
            key = f'{LABS[name]}:{a}' if name in LABS else a
            aid = self.register(key)
            return f'<span id="{aid}"></span>', i
        if name == 'subsection':
            _, i = read_opt(s, i)                    # \subsection[짧은 제목]{제목}
            t, i = read_arg(s, i)
            num = self.subq.pop(0)                       # 번호는 .aux 목차의 출현 순서 (라벨이 없는 항도 있다)
            m = re.compile(r'\s*\\labsubsec\{([^}]*)\}').match(s, i)
            if m:
                i = m.end()
                key = 'subsec:' + m.group(1)
                assert self.labels[key] == num, f'항 번호 불일치 {key}: {self.labels[key]} vs {num}'
                aid = self.register(key)
            else:
                aid = 'subsec-' + anchor(num)
            self.labelpage['subsec:#' + num] = (self.page, aid)
            self.count('subsection')
            self.toc[-1][2].append((num, t, aid))
            head = f'\n\n## {num} {self.conv(t)} {{#{aid}}}\n\n'
            if self.pending_margin:               # 제목 앞에 놓였던 여백 그림은 제목 뒤로
                head += ''.join(self.pending_margin); self.pending_margin = []
            return head, i
        if name in ('section*', 'subsection*'):
            t, i = read_arg(s, i)
            self.starn = getattr(self, 'starn', 0) + 1
            self.count(name)
            lvl = '##' if name == 'section*' else '###'
            return f'\n\n{lvl} {self.conv(t)} {{#s-{self.starn}}}\n\n', i
        if name in ('addcontentsline', 'markboth'):
            for _ in range(3 if name == 'addcontentsline' else 2):
                _, i = read_arg(s, i)
            self.dropped[name] = self.dropped.get(name, 0) + 1
            return '', i
        if name == 'paragraph':
            t, i = read_arg(s, i)
            return f'\n\n<strong class="dl-para">{self.conv(t)}</strong> ', i
        if name == 'includegraphics':
            o, i = read_opt(s, i); a, i = read_arg(s, i)
            return self.graphic(a), i
        if name == 'LSTBLOCK':
            a, i = read_arg(s, i)
            return self.listing(int(a)), i
        if name == 'VERB':
            a, i = read_arg(s, i)
            return self.code_inline[int(a)], i
        raise KeyError(f'처리하지 않는 명령 \\{name}: …{s[max(0, i-60):i+40]!r}')

    # ── 환경 ──
    def env(self, env, body):
        self.count('env:' + env)
        if env in ('equation', 'equation*', 'align', 'align*', 'gather', 'gather*', 'multline', 'multline*'):
            return self.display_math(body, env, numbered=not env.endswith('*'))
        if env in ('enumerate', 'itemize'):
            _, j = read_opt(body, 0)
            body = body[j:]
            start = ''
            m = re.match(r'\s*\\setcounter\{enumi\}\{(\d+)\}', body)      # 앞 목록에 이어서 번호를 매긴다
            if m:
                start = f' start="{int(m.group(1)) + 1}"'
                body = body[m.end():]
            items = self.split_items(body)
            tag = 'ol' if env == 'enumerate' else 'ul'
            lis = ''.join(f'<li>\n\n{self.conv(it).strip()}\n\n</li>\n' for it in items)
            return f'\n\n<{tag} class="dl-list"{start}>\n{lis}</{tag}>\n\n'
        if env in THM:
            return self.theorem(env, body)
        if env == 'proof':
            opt, j = read_opt(body, 0)
            head = self.conv(opt) if opt else T['proof']
            qed = '' if '\\qedhere' in body else ' <span class="dl-qed">□</span>'
            inner = after_head(f'<span class="dl-proof-head">{head}</span>', self.conv(body[j:]))
            if qed and re.search(r'</(div|ol|ul|figure|table)>\s*$', inner):   # 증명이 블록으로 끝나면 □ 를 제 줄에 둔다
                qed = '\n\n<div class="dl-qed-row">□</div>'
            return f'\n\n<div class="dl-proof">\n\n{inner}{qed}\n\n</div>\n\n'
        if env in ('figure', 'figure*', 'marginfigure'):
            return self.figure(env, body)
        if env in ('table', 'table*'):
            return self.table(body)
        if env == 'tabular':
            return self.tabular(body)
        if env == 'longtable':                       # 여러 쪽에 걸치는 표: 웹에서는 보통 표와 같다 (캡션이 표 안에 있다)
            spec, j = read_arg(body, 0)
            rest = body[j:]
            if re.search(r'\\end(first)?head|\\end(last)?foot', rest):
                raise NotImplementedError('longtable 의 머리·꼬리 반복 줄은 아직 지원하지 않는다')
            cm = re.search(r'\\caption\s*(?=[\[{])', rest)
            _, k1 = read_opt(rest, cm.end())
            cap, k2 = read_arg(rest, k1)
            rest = rest[:cm.start()] + re.sub(r'^\s*\\\\', '', rest[k2:])
            num = self.tabq.pop(0)
            aid = f'tab-{anchor(num)}'
            m = re.search(r'\\labtab\{([^}]*)\}', rest)
            if m:
                key = 'tab:' + m.group(1)
                assert self.labels.get(key) == num
                aid = self.register(key)
                rest = rest[:m.start()] + rest[m.end():]
            self.count('table')
            return (f'\n\n<div class="dl-table" id="{aid}">\n<div class="dl-table-cap">\n\n<span class="dl-cap-label">{T["table"]} {num}</span> '
                    f'{self.conv(cap).strip()}\n\n</div>\n{self.tabular("{" + spec + "}" + rest).strip()}\n</div>\n\n')
        if env == 'tikzpicture':
            return f'\n\n<div class="dl-fig">{self.tikz(body)}</div>\n\n'
        if env == 'algorithm':
            return self.algorithm(body)
        if env == 'marginlisting':                   # 여백 리스팅: 캡션이 환경 쪽에 있다. 코드는 좁은 여백보다 본문 폭이 읽기 좋다.
            _, j = read_opt(body, 0)
            body = body[j:]
            cm = re.search(r'\\caption\s*(?=[\[{])', body)
            _, k1 = read_opt(body, cm.end())
            cap, k2 = read_arg(body, k1)
            body = body[:cm.start()] + body[k2:]
            lm = re.fullmatch(r'\s*\\LSTBLOCK\{(\d+)\}\s*', body)
            if not lm:
                raise ValueError('marginlisting 안에 리스팅 하나 말고 다른 내용이 있다: ' + body[:80])
            return self.listing(int(lm.group(1)), cap)
        if env == 'center':
            if '\\captionof{table}' in body:           # 띄우지 않고 제자리에 놓은 표 (49장): 번호·캡션은 table 과 같다
                return self.table(body.replace('\\captionof{table}', '\\caption', 1))
            return f'\n\n<div class="dl-center">\n\n{self.conv(body).strip()}\n\n</div>\n\n'
        if env == 'quote':
            return f'\n\n<blockquote class="dl-quote">\n\n{self.conv(body).strip()}\n\n</blockquote>\n\n'
        if env in ('kaobox', 'dlcaution', 'dlconvention', 'dlnote'):
            opt, j = read_opt(body, 0)
            title = T['boxes'].get(env, '')
            if opt:
                m = re.search(r'title\s*=\s*', opt)
                if m:
                    k, depth = m.end(), 0                  # 값은 중괄호 밖의 쉼표까지
                    while k < len(opt) and not (opt[k] == ',' and depth == 0):
                        depth += {'{': 1, '}': -1}.get(opt[k], 0)
                        k += 2 if opt[k] == '\\' else 1
                    t = opt[m.end():k].strip()
                    if t.startswith('{') and read_group(t, 0)[1] == len(t):
                        t = t[1:-1]                        # 값 전체를 감싼 중괄호만 벗긴다
                    title = self.conv(t)
            if '@@M' in title or '@@R' in title:     # 수식이나 참조가 든 제목은 마크다운 문단으로 넣어야 수식이 풀린다
                title = f'\n\n{title}\n\n'
            th = f'<div class="dl-box-title">{title}</div>\n\n' if title else ''
            return f'\n\n<div class="dl-box dl-{env}">\n{th}\n{self.conv(body[j:]).strip()}\n\n</div>\n\n'
        raise KeyError(f'처리하지 않는 환경 {env}')

    def split_items(self, body):
        """중첩을 존중하며 \\item 으로 나눈다."""
        items, depth, i, start = [], 0, 0, None
        for m in re.finditer(r'\\begin\{[^}]*\}|\\end\{[^}]*\}|\\item\b', body):
            t = m.group(0)
            if t.startswith('\\begin'):
                depth += 1
            elif t.startswith('\\end'):
                depth -= 1
            elif depth == 0:
                if start is None and body[:m.start()].strip():
                    raise ValueError('첫 \\item 앞에 내용이 있다')
                if start is not None:
                    items.append(body[start:m.start()])
                start = m.end()
        items.append(body[start:])
        return items

    def theorem(self, env, body):
        name, pre = THM[env]
        opt, j = read_opt(body, 0)
        body = body[j:]
        typ, num = self.thmq.pop(0)
        assert typ == env, f'정리류 순서 불일치: aux={typ} 원고={env}'
        key, aid = None, f'{pre}-{anchor(num)}-{self.page}'
        m = re.compile(r'\s*\\lab' + ('thm' if pre == 'thm' else pre) + r'\{([^}]*)\}').match(body)
        if m:
            key = f'{pre}:{m.group(1)}'
            assert self.labels.get(key) == num, f'번호 불일치 {key}: {self.labels.get(key)} vs {num}'
            aid = self.register(key)
            body = body[m.end():]
        title = f' <span class="dl-thm-title">({self.conv(opt)})</span>' if opt else ''
        inner = after_head(f'<span class="dl-thm-head">{name} {num}</span>{title}', self.conv(body))
        return f'\n\n<div class="dl-thm dl-{env}" id="{aid}">\n\n{inner}\n\n</div>\n\n'

    # ── 알고리즘 (algorithm2e → HTML: 검색·복사가 되도록 그림이 아니라 글자로 옮긴다) ──
    ALG_IO = {'KwIn': '입력', 'KwOut': '출력', 'KwData': '입력', 'KwResult': '출력', 'KwHyper': '하이퍼파라미터'}
    # 블록 명령: 이름 → (머리 서식, 인자 수, 한 줄형 여부). 원고는 vlined 라 end 를 찍지 않는다.
    ALG_BLOCK = {
        'If': ('if {c} then', 2), 'uIf': ('if {c} then', 2), 'ElseIf': ('else if {c} then', 2), 'uElseIf': ('else if {c} then', 2),
        'Else': ('else', 1), 'uElse': ('else', 1), 'For': ('for {c} do', 2), 'ForEach': ('foreach {c} do', 2),
        'ForAll': ('forall {c} do', 2), 'While': ('while {c} do', 2),
        'Switch': ('switch {c} do', 2), 'Case': ('case {c} do', 2), 'uCase': ('case {c} do', 2), 'Other': ('otherwise do', 1),
    }
    ALG_LINE = {'lIf': 'if {c} then', 'lElseIf': 'else if {c} then', 'lElse': 'else', 'lFor': 'for {c} do',
                'lForEach': 'foreach {c} do', 'lWhile': 'while {c} do', 'lCase': 'case {c} do', 'lOther': 'otherwise do'}

    def alg_kw(self, fmt, cond=None):
        out = []
        for part in re.split(r'(\{c\})', fmt):
            if part == '{c}':
                out.append(self.conv(cond).strip())
            elif part.strip():
                out.append(f'<span class="dl-alg-kw">{part.strip()}</span>')
        return ' '.join(out)

    def alg_line(self, html, cmt=''):
        self.count('alg_line')
        c = f' <span class="dl-alg-cmt">// {cmt}</span>' if cmt else ''
        return f'<div class="dl-alg-line">\n\n{html}{c}\n\n</div>\n'

    def alg_body(self, s):
        out, i, n, cur = [], 0, len(s), ''
        def flush(cmt=''):
            nonlocal cur
            if cur.strip() or cmt:
                out.append(self.alg_line(self.conv(cur).strip(), cmt))
            cur = ''
        while i < n:
            m = re.compile(r'\\([A-Za-z]+)(\*?)').match(s, i)
            name = m.group(1) if m else None
            if name == 'SetKwBlock':                 # \SetKwBlock{Tr}{학습}{}: \Tr{…} 를 '학습' 머리의 블록으로
                i = m.end()
                a, i = read_arg(s, i); b, i = read_arg(s, i); _, i = read_arg(s, i)
                self.alg_blocks[a] = b
            elif name == 'SetKwProg':                # \SetKwProg{Fn}{Procedure}{:}{}: \Fn{제목}{…}
                i = m.end()
                a, i = read_arg(s, i); b, i = read_arg(s, i); c2, i = read_arg(s, i); _, i = read_arg(s, i)
                self.alg_progs[a] = (b, c2)
            elif name == 'SetKwFunction':            # \SetKwFunction{FDel}{삭제}: \FDel{인자} → 삭제(인자)
                i = m.end()
                a, i = read_arg(s, i); b, i = read_arg(s, i)
                self.alg_funcs[a] = b
            elif name in self.alg_blocks:
                flush()
                i = m.end()
                body, i = read_arg(s, i)
                out.append(self.alg_line(f'<span class="dl-alg-kw">{self.conv(self.alg_blocks[name]).strip()}</span>'))
                out.append(f'<div class="dl-alg-block">\n{self.alg_body(body)}</div>\n')
            elif name in self.alg_progs:
                flush()
                i = m.end()
                title, i = read_arg(s, i); body, i = read_arg(s, i)
                kw, tail = self.alg_progs[name]
                out.append(self.alg_line(f'<span class="dl-alg-kw">{self.conv(kw).strip()}</span> {self.conv(title).strip()}{self.conv(tail).strip()}'))
                out.append(f'<div class="dl-alg-block">\n{self.alg_body(body)}</div>\n')
            elif name in self.alg_funcs:
                i = m.end()
                args, i = read_arg(s, i)
                cur += '\\texttt{' + self.alg_funcs[name] + '}(' + args + ')'
            elif name in self.ALG_BLOCK:
                flush()
                fmt, nargs = self.ALG_BLOCK[name]
                i = m.end()
                cond = None
                if nargs == 2:
                    cond, i = read_arg(s, i)
                body, i = read_arg(s, i)
                out.append(self.alg_line(self.alg_kw(fmt, cond)))
                out.append(f'<div class="dl-alg-block">\n{self.alg_body(body)}</div>\n')
            elif name in self.ALG_LINE:
                flush()
                i = m.end()
                cond = None
                if '{c}' in self.ALG_LINE[name]:
                    cond, i = read_arg(s, i)
                body, i = read_arg(s, i)
                cmt = ''
                tm = re.search(r'\\tcp\*?\s*(?:\[[^\]]*\])?\s*(?=\{)', body)    # 한 줄 블록 안의 주석
                if tm:
                    c, te = read_group(body, tm.end())
                    cmt = self.conv(c).strip()
                    body = body[:tm.start()] + body[te:]
                    self.count('alg_comment')
                out.append(self.alg_line(self.alg_kw(self.ALG_LINE[name], cond) + ' ' + self.conv(body).strip(), cmt))
            elif name == 'Repeat':                   # \Repeat{끝 조건}{본문}: repeat … until 조건
                flush()
                i = m.end()
                cond, i = read_arg(s, i); body, i = read_arg(s, i)
                out.append(self.alg_line(self.alg_kw('repeat')))
                out.append(f'<div class="dl-alg-block">\n{self.alg_body(body)}</div>\n')
                out.append(self.alg_line(self.alg_kw('until {c}', cond)))
            elif name == 'eIf':
                flush()
                i = m.end()
                cond, i = read_arg(s, i); a, i = read_arg(s, i); b, i = read_arg(s, i)
                out.append(self.alg_line(self.alg_kw('if {c} then', cond)))
                out.append(f'<div class="dl-alg-block">\n{self.alg_body(a)}</div>\n')
                out.append(self.alg_line(self.alg_kw('else')))
                out.append(f'<div class="dl-alg-block">\n{self.alg_body(b)}</div>\n')
            elif name == 'tcp':
                i = m.end()
                _, i = read_opt(s, i)
                c, i = read_arg(s, i)
                self.count('alg_comment')
                flush(self.conv(c).strip())
            elif name in self.ALG_IO:
                flush()
                i = m.end()
                a, i = read_arg(s, i)
                out.append(f'<div class="dl-alg-io">\n\n<span class="dl-alg-kw">{self.ALG_IO[name]}:</span> {self.conv(a).strip()}\n\n</div>\n')
            elif s.startswith('\\;', i):
                i += 2; flush()
            elif s.startswith('\\\n', i):              # 줄 끝의 \<줄바꿈> = 제어 공백
                cur += ' '; i += 2; flush()
            elif s[i] == '\\' and not m:                # \  \, \% 같은 기호 명령은 통째로
                cur += s[i:i + 2]; i += 2
            elif s[i] == '\n':
                i += 1; flush()
            elif s[i] == '$':                     # 수식은 통째로 (안의 \; 나 줄바꿈에 걸리지 않게)
                j = i + 1
                while s[j] != '$':
                    j += 2 if s[j] == '\\' else 1
                cur += s[i:j + 1]; i = j + 1
            elif s[i] == '{':
                g, j = read_group(s, i)
                cur += s[i:j]; i = j
            elif m:
                cur += m.group(0); i = m.end()
            else:
                cur += s[i]; i += 1
        flush()
        return ''.join(out)

    def algorithm(self, body):
        _, j = read_opt(body, 0)
        body = body[j:]
        num = self.algq.pop(0)
        cm = re.search(r'\\caption\s*(?=\{)', body)
        cap, k2 = read_arg(body, cm.end())
        body = body[:cm.start()] + body[k2:]
        aid = f'alg-{anchor(num)}'
        m = re.search(r'\\labalg\{([^}]*)\}', body)
        if m:
            key = 'alg:' + m.group(1)
            assert self.labels.get(key) == num, f'알고리즘 번호 불일치 {key}: {self.labels.get(key)} vs {num}'
            aid = self.register(key)
            body = body[:m.start()] + body[m.end():]
        self.count('algorithm')
        self.alg_blocks, self.alg_progs, self.alg_funcs = {}, {}, {}      # 사용자 정의 키워드는 알고리즘마다 새로
        return (f'\n\n<div class="dl-alg" id="{aid}">\n<div class="dl-alg-cap">\n\n<span class="dl-cap-label">{T["algorithm"]} {num}</span> '
                f'{self.conv(cap).strip()}\n\n</div>\n<div class="dl-alg-body">\n{self.alg_body(body)}</div>\n</div>\n\n')

    # ── 그림 ──
    def graphic(self, name):
        self.img.mkdir(parents=True, exist_ok=True)
        stem = Path(name).stem if Path(name).suffix else name
        # 영문판은 영문 그림(<tr>/images)을 먼저 찾고, 없으면 한국어 그림을 쓴다 (영문 PDF 조판과 같은 규칙)
        dirs = ([TR_DIR / 'images'] if LANG != 'ko' and TR_DIR else []) + [self.src / 'images']
        exts = [Path(name).suffix] if Path(name).suffix else ['.pdf', '.png', '.jpg', '.jpeg']
        p = next((d / (stem + e) for d in dirs for e in exts if (d / (stem + e)).exists()), None)
        if p is None:
            raise FileNotFoundError(f'그림 없음: {name}')
        if p.suffix == '.pdf':
            dst = self.img / (stem + '.svg')
            subprocess.run(['pdftocairo', '-svg', str(p), str(dst)], check=True)
            svgo(dst)
            if dst.stat().st_size > 900_000:       # 점이 아주 많은 그림은 SVG 가 너무 무겁다 → 고해상도 PNG
                dst.unlink()
                dst = self.img / (stem + '.png')
                subprocess.run(['pdftocairo', '-png', '-r', '200', '-singlefile', str(p), str(dst.with_suffix(''))], check=True)
        else:
            dst = self.img / p.name
            shutil.copy(p, dst)
        self.count('graphic')
        return f'<img src="./img/{dst.name}" alt="" loading="lazy">'

    def tikz(self, body, defs=''):
        """본문 TikZ 를 독립 문서로 조판해 SVG 로 만든다."""
        self.img.mkdir(parents=True, exist_ok=True)
        self.tikz_n += 1
        # 그림 안의 상호참조(\refsec{…} 등)는 독립 조판에서 풀 수 없으므로 번호 문구로 미리 바꾼다.
        lookups = {}                                 # \foreach 변수로 만든 참조(\refsubsec{\r})용 조회표
        def tikz_ref(m):
            name, key = m.group(1), m.group(2)
            if '\\' in key:                          # 키가 반복 변수다: 명령은 그대로 두고, 서문에 조회 매크로를 정의한다
                if name not in REFS:
                    raise KeyError(f'TikZ 안의 \\{name}{{{key}}} 는 처리하지 않는다')
                pre, fmt = REFS[name]
                table = {k[len(pre) + 1:]: fmt.format(n=v).replace('&nbsp;', '~')
                         for k, v in self.labels.items() if k.startswith(pre + ':') and k[len(pre) + 1:] in body}
                lookups[name] = table
                return m.group(0)
            if name in REFS:
                pre, fmt = REFS[name]
                return fmt.format(n=self.labels[f'{pre}:{key}']).replace('&nbsp;', '~')
            return self.labels[key] if name.startswith('ref') else f'({self.labels[key]})'
        body = re.sub(r'\\(ref[a-z]*\*?|eqref)\{([^}]*)\}', tikz_ref, body)
        body = re.sub(r'\\mycmt\{([^}]*)\}', r'\\textsuperscript{\1}', body)
        for name, table in lookups.items():
            defs += ''.join(f'\\expandafter\\def\\csname dlref@{name}@{k}\\endcsname{{{v}}}\n' for k, v in table.items())
            defs += f'\\newcommand{{\\{name}}}[1]{{\\csname dlref@{name}@#1\\endcsname}}\n'
        name = f'tikz_{self.slug}_{self.tikz_n:02d}'
        kao = (self.src / 'kao.sty').read_text(encoding='utf-8')
        colors = '\n'.join(re.findall(r'^\\definecolor\{(?:ok\w+|swviolet)\}.*$', kao, re.M))
        ts = kao[kao.index('\\tikzset{', kao.index('okPurple')):]
        tikzset, _ = read_group(ts, len('\\tikzset'))
        libs = ','.join(sorted(set(x.strip() for l in re.findall(r'\\usetikzlibrary\{([^}]*)\}', kao) for x in l.split(',') if x.strip())))
        macros = '\n'.join(f'\\providecommand{{\\{k}}}{{{v}}}' for k, v in self.macros.items())
        # 한글은 본문 PDF 와 같은 계열의 명조체로 조판한다. kotex 없이도 돌도록 XeTeX 의
        # interchar 장치로 한글 음절에만 한글 글꼴을 건다 (라틴·수식은 Pagella 계열 그대로).
        tex = (r'''\documentclass[11pt,border=2pt]{standalone}
\usepackage{amsmath,amssymb,fontspec,xcolor,tikz}
\usetikzlibrary{%s}
\setmainfont{TeX Gyre Pagella}
\newfontfamily\krfont{Noto Serif CJK KR}
\XeTeXinterchartokenstate=1
\newXeTeXintercharclass\krclass
\count255="AC00 \loop \XeTeXcharclass\count255=\krclass \ifnum\count255<"D7A3 \advance\count255 by 1 \repeat
\XeTeXinterchartoks 0 \krclass={\begingroup\krfont}
\XeTeXinterchartoks 4095 \krclass={\begingroup\krfont}
\XeTeXinterchartoks \krclass 0={\endgroup}
\XeTeXinterchartoks \krclass 4095={\endgroup}
\providecommand{\korean}[1]{#1}
%s
\tikzset{%s}
%s
\begin{document}
%s\begin{tikzpicture}%s\end{tikzpicture}
\end{document}
''') % (libs or 'arrows.meta', colors, tikzset, macros, defs, body)
        # 같은 그림을 다시 조판하지 않도록 조판 결과를 내용 해시로 캐시한다.
        import hashlib
        cdir = Path(tempfile.gettempdir()) / 'dlbook-tikz-cache'
        cdir.mkdir(parents=True, exist_ok=True)
        sha = hashlib.sha1(tex.encode()).hexdigest()
        hit = next((c for c in (cdir / (sha + '.svg'), cdir / (sha + '.png')) if c.exists()), None)
        if hit is None:
            with tempfile.TemporaryDirectory() as td:
                (Path(td) / 'f.tex').write_text(tex, encoding='utf-8')
                r = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error', 'f.tex'], cwd=td,
                                   capture_output=True, text=True)
                if r.returncode != 0:
                    sys.stderr.write(r.stdout[-3000:])
                    raise RuntimeError(f'TikZ 조판 실패: {name}')
                hit = cdir / (sha + '.svg')
                subprocess.run(['pdftocairo', '-svg', str(Path(td) / 'f.pdf'), str(hit)], check=True)
                svgo(hit)
                if hit.stat().st_size > 900_000:      # 음영·점이 아주 많은 그림은 SVG 가 수십 MB 가 된다 → 고해상도 PNG
                    hit.unlink()
                    hit = cdir / (sha + '.png')
                    subprocess.run(['pdftocairo', '-png', '-r', '220', '-singlefile', str(Path(td) / 'f.pdf'), str(hit.with_suffix(''))], check=True)
        shutil.copy(hit, self.img / (name + hit.suffix))
        self.count('tikz')
        return f'<img src="./img/{name}{hit.suffix}" alt="" loading="lazy">'

    def figure(self, env, body):
        _, j = read_opt(body, 0)
        body = body[j:]
        num = self.figq.pop(0)
        key = None
        m = re.search(r'\\labfig\{([^}]*)\}', body)
        if m:
            key = 'fig:' + m.group(1)
            assert self.labels.get(key) == num, f'그림 번호 불일치 {key}: {self.labels.get(key)} vs {num}'
            body = body[:m.start()] + body[m.end():]
        aid = self.register(key) if key else f'fig-{anchor(num)}'
        cm = re.search(r'\\caption\s*(?=[\[{])', body)
        cap = ''
        if cm:
            k = cm.end()
            _, k = read_opt(body, k)
            cap, k2 = read_arg(body, k)
            body = body[:cm.start()] + body[k2:]
        defs = ''                                    # 그림 안에서 정의한 매크로(\def\CurveA{…})는 TikZ 조판에 함께 넘긴다
        while True:
            dm = re.search(r'\\def\\[A-Za-z]+\s*(?=\{)', body)
            tm0 = re.search(r'\\begin\{tikzpicture\}', body)
            if not dm or (tm0 and dm.start() > tm0.start()):
                break
            _, de = read_group(body, dm.end())
            defs += body[dm.start():de] + '\n'
            body = body[:dm.start()] + body[de:]
        pics = []
        while True:
            tm = re.search(r'\\begin\{tikzpicture\}', body)
            gm = re.search(r'\\includegraphics', body)
            if tm and (not gm or tm.start() < gm.start()):
                tb, e = read_env_body(body, tm.end(), 'tikzpicture')
                pics.append(self.tikz(tb, defs)); body = body[:tm.start()] + body[e:]
            elif gm:
                k = gm.end(); _, k = read_opt(body, k); a, k = read_arg(body, k)
                pics.append(self.graphic(a)); body = body[:gm.start()] + body[k:]
            else:
                break
        rest = re.sub(r'\\centering|\\vspace\*?\{[^}]*\}', '', body).strip()
        if rest:
            raise ValueError(f'그림 환경에 처리하지 못한 내용: {rest[:120]!r}')
        cls = {'figure*': 'dl-fig dl-fig-wide', 'figure': 'dl-fig', 'marginfigure': 'dl-fig dl-fig-margin'}[env]
        html = (f'\n\n<figure class="{cls}" id="{aid}">\n' + '\n'.join(pics) +
                f'\n<figcaption>\n\n<span class="dl-cap-label">{T["figure"]} {num}</span> {self.conv(cap).strip()}\n\n</figcaption>\n</figure>\n\n')
        self.count('figure')
        return html

    # ── 표 ──
    def table(self, body):
        _, j = read_opt(body, 0)
        body = body[j:]
        if not re.search(r'\\caption\s*[\[{]', body):           # 캡션 없는 table: 번호가 붙지 않는다 (8·9부 마무리)
            if '\\labtab' in body:
                raise ValueError('캡션 없는 표에 라벨이 있다')
            self.count('table_nocaption')
            return f'\n\n<div class="dl-table">\n{self.conv(body).strip()}\n</div>\n\n'
        num = self.tabq.pop(0)
        m = re.search(r'\\labtab\{([^}]*)\}', body)
        aid = f'tab-{anchor(num)}'
        if m:
            key = 'tab:' + m.group(1)
            assert self.labels.get(key) == num
            aid = self.register(key)
            body = body[:m.start()] + body[m.end():]
        cm = re.search(r'\\caption\s*(?=[\[{])', body)
        _, k1 = read_opt(body, cm.end())
        cap, k2 = read_arg(body, k1)
        body = body[:cm.start()] + body[k2:]
        self.count('table')
        return (f'\n\n<div class="dl-table" id="{aid}">\n<div class="dl-table-cap">\n\n<span class="dl-cap-label">{T["table"]} {num}</span> '
                f'{self.conv(cap).strip()}\n\n</div>\n{self.conv(body).strip()}\n</div>\n\n')

    def tabular(self, body):
        spec, j = read_arg(body, 0)
        flat = re.sub(r'\{[^}]*\}', '', spec)
        cols = re.findall(r'[lcrpXLC]', flat)            # L{폭}·C{폭}: 영문판 원고의 줄바꿈 열 (en/main.tex)
        vbar = {len(re.findall(r'[lcrpXLC]', flat[:m.start()])) - 1 for m in re.finditer(r'\|', flat)}   # 세로줄이 뒤따르는 열
        align = {'l': 'left', 'c': 'center', 'r': 'right', 'L': 'left', 'C': 'center'}
        rows, in_head = [], '\\midrule' in body      # rows: (머리줄 여부, [칸…]); 칸 = dict(col, span, align, html, cls)
        body = body[j:]
        for raw in split_top(body, '\\\\'):
            if '\\midrule' in raw:
                in_head = False
            # \cmidrule(lr){a-b}: 바로 윗줄의 a–b 열 아래에 가는 줄
            for m in re.finditer(r'\\cmidrule\s*(?:\([^)]*\))?\s*\{(\d+)-(\d+)\}', raw):
                lo, hi = int(m.group(1)) - 1, int(m.group(2)) - 1
                if rows:
                    for cell in rows[-1][1]:
                        if cell['col'] >= lo and cell['col'] + cell['span'] - 1 <= hi:
                            cell['cls'].add('dl-cmid')
            row = re.sub(r'\\cmidrule\s*(?:\([^)]*\))?\s*\{[^}]*\}|\\(toprule|midrule|bottomrule|hline)\b', '', raw).strip()
            if not row:
                continue
            cells, col = [], 0
            for c in split_top(row, '&'):
                c = c.strip()
                span, al = 1, align.get(cols[col] if col < len(cols) else 'l', 'left')
                m = re.match(r'\\multicolumn\s*\{(\d+)\}\s*(?=\{)', c)
                if m:
                    span = int(m.group(1))
                    mspec, k = read_group(c, m.end())             # 열 지정에 @{} 같은 중괄호가 들어갈 수 있다
                    al = align.get((re.findall(r'[lcr]', re.sub(r'\{[^}]*\}', '', mspec)) or ['l'])[0], 'left')
                    c, k = read_group(c, skip_ws(c, k))
                    self.count('multicolumn')
                cls = {'dl-vbar'} if (col + span - 1) in vbar else set()
                cells.append({'col': col, 'span': span, 'align': al, 'html': self.conv(c).strip(), 'cls': cls})
                col += span
            rows.append((in_head, cells))
        def tr(head, cells):
            tag = 'th' if head else 'td'
            out = ''
            for c in cells:
                cls = f' class="{" ".join(sorted(c["cls"]))}"' if c['cls'] else ''
                sp = f' colspan="{c["span"]}"' if c['span'] > 1 else ''
                out += f'<{tag}{cls}{sp} style="text-align:{c["align"]}">\n\n{c["html"]}\n\n</{tag}>'
            return '<tr>' + out + '</tr>'
        head = [tr(True, c) for h, c in rows if h]
        rest = [tr(False, c) for h, c in rows if not h]
        thead = '<thead>\n' + '\n'.join(head) + '\n</thead>\n' if head else ''
        return f'\n\n<table class="dl-tabular">\n{thead}<tbody>\n' + '\n'.join(rest) + '\n</tbody>\n</table>\n\n'

    # ── 코드 리스팅 ──
    def listing(self, k, cap=''):
        opt, code = self.listings[k]
        m = re.search(r'caption\s*=\s*\{', opt or '')
        if m:
            cap, _ = read_group(opt, m.end() - 1)
        num = self.lstq.pop(0) if cap else ''       # 캡션이 있는 리스팅만 번호를 받는다
        lang = (re.search(r'language\s*=\s*(\w+)', opt or '') or [None, 'python'])[1].lower()
        self.code.append(f'```{lang}\n{code.rstrip()}\n```')
        self.count('listing')
        caph = (f'<div class="dl-lst-cap">\n\n<span class="dl-cap-label">{T["listing"]} {num}</span> {self.conv(cap).strip()}\n\n</div>\n'
                if cap else '')
        aid = f' id="lst-{anchor(num)}"' if num else ''
        lm = re.search(r'label\s*=\s*\{?\s*(lst:[^,}\s]+)', opt or '')
        if lm and num:                               # label={lst:…} 로 붙인 라벨도 참조 대상으로 올린다
            assert self.labels.get(lm.group(1), num) == num, f'리스팅 번호 불일치 {lm.group(1)}'
            self.labelpage[lm.group(1)] = (self.page, f'lst-{anchor(num)}')
        return f'\n\n<div class="dl-lst"{aid}>\n{caph}\n@@C{len(self.code)-1}@@\n\n</div>\n\n'

    # ── 전처리 ──
    def preprocess(self, tex):
        self.listings, self.code_inline = [], []
        out, i = [], 0
        while True:
            j = tex.find('\\begin{lstlisting}', i)
            if j < 0:
                out.append(tex[i:]); break
            out.append(tex[i:j])
            k = j + len('\\begin{lstlisting}')
            opt, k = read_opt(tex, k)
            e = tex.index('\\end{lstlisting}', k)
            self.listings.append((opt, tex[k:e].strip('\n')))
            out.append(f'\\LSTBLOCK{{{len(self.listings)-1}}}')
            i = e + len('\\end{lstlisting}')
        tex = ''.join(out)
        def verb(m):
            self.code_inline.append(f'<code v-pre>{esc(m.group(2))}</code>')
            return f'\\VERB{{{len(self.code_inline)-1}}}'
        tex = re.sub(r'\\verb(.)(.*?)\1', verb, tex)
        tex = re.sub(r'(?<!\\)%.*\n[ \t]*', '', tex)        # 주석
        # 장 머리에서 정의한 인자 없는 매크로(\providecommand{\gsame}{…})는 정의를 걷어 내고 쓰인 곳에 펼친다.
        local = {}
        while True:
            m = re.search(r'\\(?:providecommand|newcommand|renewcommand)\s*\{\\([A-Za-z]+)\}\s*(?=\{)', tex)
            if not m:
                break
            body, e = read_group(tex, m.end())
            if '#' in body:
                raise NotImplementedError(f'인자가 있는 장 내부 매크로 \\{m.group(1)} 는 지원하지 않는다')
            local[m.group(1)] = body
            tex = tex[:m.start()] + tex[e:]
        for name, body in local.items():
            tex = re.sub(r'\\' + name + r'(?![A-Za-z])', lambda _m: '{' + body + '}', tex)
        # \[ … \] 는 번호 없는 별행 수식 (줄바꿈 간격 \\[2pt] 와 구별: 앞이 역슬래시가 아닐 때만)
        tex = re.sub(r'(?<!\\)\\\[(.*?)(?<!\\)\\\]', lambda m: '\\begin{equation*}' + m.group(1) + '\\end{equation*}', tex, flags=re.S)
        return tex

    # ── 페이지 마무리 ──
    def finish(self, body):
        def ref(m):
            key, text = m.group(1), m.group(2)
            if key in self.labelpage:
                page, aid = self.labelpage[key]
                target = f'#{aid}' if page == self.page else f'./{page}.md#{aid}'
                if key.startswith('sec:') and page != self.page:
                    target = f'./{page}.md'
                return f'[{text}]({target})'
            if ':#' in key and key not in self.other and key not in self.other_ko:   # § 번호가 가리키는 장·절·항이 책에 없다: 글자 그대로 둔다
                self.count('secmark_unresolved')
                self.unresolved_secmarks.append(text)
                return text
            if key in self.other:
                slug, page, aid = self.other[key]
                frag = '' if key.startswith(('sec:', 'ch:')) else f'#{aid}'
                self.count('xref_other_chapter')
                return f'[{text}]({self.up}{slug}/{page}.md{frag})'
            if key in self.other_ko:                     # 영문판: 아직 번역되지 않은 장 → 한국어판 쪽으로
                slug, page, aid = self.other_ko[key]
                frag = '' if key.startswith(('sec:', 'ch:')) else f'#{aid}'
                self.count('xref_korean_edition')
                return f'[{text}]({self.up}../../dlbook/{slug}/{page}.md{frag} "{T["xref_ko"]}")'
            self.count('xref_external')
            return f'<span class="dl-xref-ext" title="{T["xref_ext"]}">{text}</span>'
        body = re.sub(r'@@R\{([^|}]*)\|([^}]*)\}@@', ref, body)
        body = self.autolink(body, ref)
        lines, blank = [], True
        for ln in body.split('\n'):
            ln = ln.strip()
            if not ln:
                if not blank:
                    lines.append('')
                blank = True
                continue
            if blank:                                    # 문단 첫머리가 마크다운 문법으로 읽히지 않게
                ln = re.sub(r'^(\d+)([.)])(\s)', r'\1\\\2\3', ln)
                ln = re.sub(r'^([-+=])(\s|$)', r'\\\1\2', ln)
            lines.append(ln); blank = False
        body = '\n'.join(lines)
        def math(m):
            kind, tex = self.math[int(m.group(1))]
            if kind == 'd':
                return '$$\n' + tex + '\n$$'
            nxt = body[m.end():m.end() + 1]
            # 닫는 $ 바로 뒤에 숫자나 또 다른 수식($)이 오면 마크다운이 수식 경계를 잘못 읽는다 → 폭 없는 공백을 끼운다
            return '$' + tex + '$' + ('&#8203;' if nxt.isdigit() or nxt == '@' else '')
        body = re.sub(r'@@M(\d+)@@', math, body)
        body = re.sub(r'@@C(\d+)@@', lambda m: self.code[int(m.group(1))], body)
        return body.strip() + '\n'

    # 손으로 적은 참조("10장", "3.2절", "5.5.7항", "부록 B.4", "3부", "3부 마무리")를 링크로 잇는다.
    # 링크·태그·수식·코드·제목·참고문헌 안은 건드리지 않고, 책에 없는 번호는 글자 그대로 둔다.
    AUTO_SKIP = re.compile(
        r'```.*?```|@@[A-Z]\d+@@|`[^`\n]*`|!?\[[^\]\n]*\]\([^)\n]*\)'
        r'|<span class="dl-cite".*?</span>\s*</span>|<span class="dl-thm-head">.*?</span>'
        r'|<div class="dl-box-title">.*?</div>'      # 상자 제목은 한 줄 HTML 이라 마크다운 링크가 풀리지 않는다
        r'|^[^\n]*dl-ref-num[^\n]*$|^#{1,6} [^\n]*$|<[^>\n]+>', re.S | re.M)
    AUTO_REF = re.compile(
        r'(?P<apx>부록 ?(?P<al>[A-I])(?P<as>(?:\.\d+){0,2})(?![A-Za-z\d]))'
        r'|(?P<closing>(?<![\d.])(?P<cn>[1-9])부 마무리)'
        r'|(?P<sub>(?<![\d.§A-Za-z])(?P<sn>(?:\d{1,2}|[A-I])\.\d{1,2}\.\d{1,2})항)'
        r'|(?P<sec>(?<![\d.§A-Za-z])(?P<en>(?:\d{1,2}|[A-I])\.\d{1,2})절)'
        r'|(?P<ch>(?<![\d.§])(?P<hn>\d{1,2})장(?![치씩]))'
        r'|(?P<part>(?<![\d.])(?P<pn>[1-9])부(?![터분]))')

    def autolink(self, body, resolve):
        class Hit:                                   # finish() 의 ref() 가 받는 모양(m.group(1), m.group(2))
            def __init__(self, key, text): self.g = (None, key, text)
            def group(self, k): return self.g[k]
        def link(m):
            text = m.group(0)
            if m.group('apx'):
                num = m.group('al') + m.group('as')
                key = ('ch', 'sec', 'subsec')[num.count('.')] + ':#' + num
            elif m.group('closing'):
                slug = f'part{m.group("cn")}-closing'
                if not (OUT_ROOT / slug).is_dir():
                    return text
                self.count('autolink')
                return f'[{text}]({self.up}{slug}/index.md)' if self.unit.get('slug') != slug or self.up == './' else text
            elif m.group('sub'):
                key = 'subsec:#' + m.group('sn')
            elif m.group('sec'):
                key = 'sec:#' + m.group('en')
            elif m.group('ch'):
                key = 'ch:#' + m.group('hn')
            else:
                self.count('autolink')
                return f'[{text}]({self.up}index.md#part{m.group("pn")})'
            if key not in self.labelpage and key not in self.other and key not in self.other_ko:
                self.count('autolink_unresolved')
                return text
            self.count('autolink')
            return resolve(Hit(key, text))
        out, pos = [], 0
        for sk in self.AUTO_SKIP.finditer(body):
            out.append(self.AUTO_REF.sub(link, body[pos:sk.start()])); out.append(sk.group(0)); pos = sk.end()
        out.append(self.AUTO_REF.sub(link, body[pos:]))
        return ''.join(out)

    def page_tail(self):
        t = ''
        if self.page_fns:
            t += f'\n\n<div class="dl-footnotes">\n<div class="dl-tail-title">{T["footnotes"]}</div>\n'
            for k, txt in self.page_fns:
                t += f'<div class="dl-fn" id="fn-{k}">\n\n<a class="dl-fn-num" href="#fnref-{k}">{esc(fnmark(k))}</a> {txt}\n\n</div>\n'
            t += '</div>\n'
        if self.page_cites:
            t += f'\n\n<div class="dl-refs">\n<div class="dl-tail-title">{T["references"]}</div>\n<ul>\n'
            for k in sorted(self.page_cites, key=lambda x: self.bibnum[x]):
                t += self.bib_entry_html(k) + '\n'
            t += '</ul>\n</div>\n'
        return t

    SIBLING = {'proposition': 'theorem', 'lemma': 'theorem', 'corollary': 'theorem'}   # kaotheorems: sibling=theorem

    def reconcile_theorems(self, rest, secs):
        """정리류 번호를 원고에서 직접 세어 (절마다 새로, 명제·보조정리·따름정리는 정리와 번호를 나눠 쓴다)
        .aux 의 목록과 하나씩 맞춘다. 통합본 조판에서 목록·라벨 기록이 빠진 환경이 드물게 있는데
        (PDF 에서는 그 참조가 ?? 로 찍힌다), 그런 것은 센 번호를 쓰고 self.inferred 에 적어 둔다."""
        events = [(m.start(), 'sec', None, None) for m in secs]
        for m in re.finditer(r'\\begin\{(' + '|'.join(THM) + r')\}', rest):
            events.append((m.start(), 'thm', m.group(1), m.end()))
        events.sort()
        secnums, si = list(self.secq), 0
        cur, cnt, full, aux = f'{self.chnum}.0', {}, [], list(self.thmq)
        for pos, kind, env, end in events:
            if kind == 'sec':
                cur, si, cnt = secnums[si], si + 1, {}
                continue
            g = self.SIBLING.get(env, env)
            cnt[g] = cnt.get(g, 0) + 1
            num = f'{cur}.{cnt[g]}'
            if aux and aux[0] == (env, num):
                aux.pop(0)
            else:
                _, j = read_opt(rest, end)
                lm = re.compile(r'\s*\\lab[a-z]+\{([^}]*)\}').match(rest, j)
                key = f'{THM[env][1]}:{lm.group(1)}' if lm else None
                if key:
                    self.labels[key] = num
                self.inferred[key or f'{env}@{num}'] = num
            full.append((env, num))
        assert not aux, f'aux 의 정리류 목록과 원고가 맞지 않는다. 남은 항목: {aux[:4]}'
        self.thmq = full

    # ── 장 전체 ──
    def run(self):
        tex = self.preprocess((CHAP_DIR / f'{self.chap}.tex').read_text(encoding='utf-8'))
        cm = re.search(r'\\chapter\*?\{', tex)
        ctitle, k = read_group(tex, cm.end() - 1)
        rest = tex[k:]
        rest = re.sub(r'^\s*\\addcontentsline\{[^}]*\}\{[^}]*\}\{[^}]*\}', '', rest)
        lm = re.compile(r'\s*\\labch\{([^}]*)\}').match(rest)
        chkey = None
        if lm:
            chkey = 'ch:' + lm.group(1)
            rest = rest[lm.end():]
        pre = tex[:cm.start()]
        secs = list(re.finditer(r'\\section\s*(?:\[[^\]]*\])?\s*\{', rest))
        intro = rest[:secs[0].start()] if secs else rest
        self.reconcile_theorems(rest, secs)
        self.toc = []
        pages = []
        self.page = 'index'
        if chkey:
            self.labelpage[chkey] = ('index', 'top')
        # 번호로 찾는 자리표 (본문의 §2.4.2 같은 표기를 링크로 잇는 데 쓴다): 장·절·항
        if self.unit['kind'] in ('ch', 'apx'):
            self.labelpage['ch:#' + self.chnum] = ('index', 'top')
        intro_md = self.conv(pre) + self.conv(intro)
        intro_tail = self.page_tail()
        for n, sm in enumerate(secs):
            title, k = read_group(rest, sm.end() - 1)
            num = self.secq.pop(0)
            lm = re.compile(r'\s*\\labsec\{([^}]*)\}').match(rest, k)
            self.page = num.replace('.', '-').lower()
            self.page_fns, self.page_cites = [], []
            self.labelpage['sec:#' + num] = (self.page, 'top')
            if lm:
                key = 'sec:' + lm.group(1)
                assert self.labels[key] == num, f'절 번호 불일치 {key}: {self.labels[key]} vs {num}'
                self.labelpage[key] = (self.page, 'top')
                k = lm.end()
            self.toc.append((num, title, []))
            end = secs[n + 1].start() if n + 1 < len(secs) else len(rest)
            self.count('section')
            body = self.conv(rest[k:end])
            if self.pending_margin:
                body += ''.join(self.pending_margin); self.pending_margin = []
            pages.append((self.page, num, title, body + self.page_tail()))
        assert not self.subq and not self.secq, f'aux 목차가 남았다: {self.secq} {self.subq}'
        assert not self.thmq and not self.figq and not self.tabq and not self.lstq and not self.algq, \
            f'aux 목록이 남았다: {self.thmq} {self.figq} {self.tabq} {self.lstq} {self.algq}'

        self.out.mkdir(parents=True, exist_ok=True)
        ctitle_plain = plain(ctitle)
        closing = self.unit['kind'] == 'closing'
        full_title = esc(ctitle_plain) if closing else f'{self.unit["label"]} {esc(ctitle_plain)}'
        pdfbar = ''
        script = ''
        if self.pdf:
            script = "<script setup>\nimport { withBase } from 'vitepress'\n</script>\n\n"
            pdfbar = ' · ' + BOOK_PDF_LINK
        for n, (page, num, title, body) in enumerate(pages):
            self.page = page
            fm = f'---\ntitle: "{num} {plain(title)}"\npdf: false\n---\n\n'
            bar = (f'<div class="dl-pagebar">\n\n[{BOOK_TITLE}](../index.md) › [{full_title}](./index.md){pdfbar}\n\n</div>\n\n')
            head = f'# {num} {self.conv(title)} {{#top}}\n\n'
            (self.out / f'{page}.md').write_text(fm + script + '<div class="dlbook">\n\n' + self.finish(bar + head + body) + '\n</div>\n', encoding='utf-8')
        # 장 첫 쪽
        self.page = 'index'
        def toc_title(t):                            # 제목 속 참조는 목차에서 글자만 (링크 안의 링크가 되지 않게, 개수도 두 번 세지 않게)
            keep = {k: self.stats.get(k, 0) for k in ('xref', 'xref_in_math')}
            r = re.sub(r'\[([^\]]*)\]\([^)]*\)', r'\1', self.conv(t))
            r = re.sub(r'@@R\{[^|}]*\|([^}]*)\}@@', r'\1', r)      # 아직 풀리지 않은 참조 자리표도 글자만
            self.stats.update(keep)
            return r
        toc_md = '\n'.join(
            f'<li>\n\n[{num} {toc_title(t)}](./{num.replace(".", "-").lower()}.md)\n\n<ul>\n' +
            ''.join(f'<li>\n\n[{sn} {toc_title(st)}](./{num.replace(".", "-").lower()}.md#{aid})\n\n</li>\n' for sn, st, aid in subs) +
            '</ul>\n</li>' for num, t, subs in self.toc)
        idx_md = ''
        if self.index_terms:
            def shown(t):                            # \index{정렬키@표시} 는 표시 쪽만
                return '!'.join(x.split('@', 1)[-1] for x in t.split('!'))
            def sortkey(t):
                return '!'.join(x.split('@', 1)[0] for x in t.split('!')).lower()
            items = ''.join(f'<li>\n\n[{self.conv(shown(t).replace("!", " › "))}](./{p}.md#{aid})\n\n</li>\n'
                            for t, p, aid in sorted(self.index_terms, key=lambda x: sortkey(x[0])))
            idx_md = f'\n\n## {T["index_terms"]} {{#index-terms}}\n\n<ul class="dl-index-list">\n{items}</ul>\n'
        fm = '---\ntitle: "' + (ctitle_plain if closing else f'{self.unit["label"]} {ctitle_plain}') + '"\npdf: false\n---\n\n'
        bar = f'<div class="dl-pagebar">\n\n[{BOOK_TITLE}](../index.md){pdfbar}\n\n</div>\n\n'
        head = (f'# {self.conv(ctitle)} {{#top}}\n\n' if closing else
                f'# <span class="dl-chnum">{self.unit["label"]}</span> {self.conv(ctitle)} {{#top}}\n\n')
        toc_block = f'\n\n## {T["contents"]} {{#contents}}\n\n<ul class="dl-chtoc">\n{toc_md}\n</ul>\n' if self.toc else ''
        if self.pending_margin:
            intro_md += ''.join(self.pending_margin); self.pending_margin = []
        body = intro_md + intro_tail + toc_block + idx_md
        (self.out / 'index.md').write_text(fm + script + '<div class="dlbook">\n\n' + self.finish(bar + head + body) + '\n</div>\n', encoding='utf-8')
        meta = {'chapter': self.unit['order'], 'kind': self.unit['kind'], 'label': self.unit['label'], 'part': self.unit.get('part'),
                'slug': self.slug, 'title': ctitle_plain,
                'sections': [{'num': num, 'title': plain(t), 'link': f'{BASE}{self.slug}/{num.replace(".", "-").lower()}'} for num, t, _ in self.toc],
                'stats': dict(sorted(self.stats.items())), 'dropped_layout_commands': dict(sorted(self.dropped.items()))}
        if self.unresolved_secmarks:
            print(f'  [§ 미해결] {self.unit["label"]}: {sorted(set(self.unresolved_secmarks))}', file=sys.stderr)
        (self.out / 'inferred.json').write_text(json.dumps(self.inferred, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')
        meta['inferred_numbers'] = self.inferred
        (self.out / 'labels.json').write_text(json.dumps(self.labelpage, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')
        (self.out / 'meta.json').write_text(json.dumps(meta, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
        return meta


def plain(t):
    """제목을 사이드바·<title> 용 평문으로."""
    while True:                                  # \texorpdfstring{조판용}{PDF 책갈피용}: 조판용 쪽을 평문으로 바꾼다
        m = re.search(r'\\texorpdfstring\s*(?=\{)', t)
        if not m:
            break
        g1, e1 = read_group(t, m.end())
        _, e2 = read_group(t, skip_ws(t, e1))
        t = t[:m.start()] + g1 + t[e2:]
    t = tex_quotes(t.replace('$\\cdot$', '·').replace('---', '—').replace('--', '–').replace('~', ' '))
    t = re.sub(r'\\(boldmath|unboldmath)\s*', '', t)
    sym = {'times': '×', 'cdot': '·', 'to': '→', 'infty': '∞', 'ell': 'ℓ', 'leq': '≤', 'geq': '≥', 'neq': '≠', 'pm': '±'}
    def m2t(m):
        x = re.sub(r'\\([a-zA-Z]+)\s*', lambda k: sym.get(k.group(1), ''), m.group(1))
        return re.sub(r'[{}]', '', x)
    t = re.sub(r'\$([^$]*)\$', m2t, t)
    t = re.sub(r'\\(emph|textbf|texttt|mathrm)\{([^}]*)\}', r'\2', t)
    if '\\' in t:
        raise ValueError('제목에 평문으로 바꾸지 못한 명령: ' + t)
    return t.strip()


def book_parts(src):
    """main.tex 에서 부(部)와 그에 속한 장 번호를 읽는다: [(부 번호, 제목, [장 번호…])]."""
    main = (MAIN_TEX or src / 'main.tex').read_text(encoding='utf-8')
    parts = []
    for m in re.finditer(r'^\s*\\(dlpart|dlch)\{([^}]*)\}(?:\{([^}]*)\})?', main, re.M):
        kind, a, b = m.groups()
        if kind == 'dlpart':
            parts.append((int(a), b, []))
        elif parts:
            parts[-1][2].append(int(a))
    return parts


def build_plain(src, stem, page):
    """번호 없는 한 쪽짜리 글: 머리말 CH00.tex(들어가며) → preface.md, 맺음말 CH99.tex(맺으며) → afterword.md"""
    p = CHAP_DIR / f'{stem}.tex'
    if not p.exists():
        return None
    c = Converter(src, 'CH00', False)
    tex = c.preprocess(p.read_text(encoding='utf-8'))
    m = re.search(r'\\chapter\*?\{', tex)
    title, k = read_group(tex, m.end() - 1)
    body = re.sub(r'\\addcontentsline\{[^}]*\}\{[^}]*\}\{[^}]*\}', '', tex[k:])
    c.page, c.toc = page, []
    c.up = './'
    html = c.conv(body) + c.page_tail()
    fm = f'---\ntitle: "{plain(title)}"\npdf: false\n---\n\n'
    bar = f'<div class="dl-pagebar">\n\n[{BOOK_TITLE}](./index.md)\n\n</div>\n\n'
    (OUT_ROOT / f'{page}.md').write_text(
        fm + '<div class="dlbook">\n\n' + c.finish(bar + f'# {c.conv(title)} {{#top}}\n\n' + html) + '\n</div>\n', encoding='utf-8')
    return plain(title)


def build_sidebar(src, preface=None, afterword=None):
    """notes/dlbook/ch*/meta.json 을 모아 사이드바 JSON 을 만든다 (config.mts 가 import).
    부 → 장 → 절의 3단. 장 묶음은 접어 두고, 지금 읽는 장만 VitePress 가 펼친다."""
    metas = [json.loads(mp.read_text(encoding='utf-8')) for mp in sorted(OUT_ROOT.glob('*/meta.json'))]
    done = {m['chapter']: m for m in metas if m.get('kind', 'ch') == 'ch'}
    closing = {m['part']: m for m in metas if m.get('kind') == 'closing'}
    apx = sorted((m for m in metas if m.get('kind') == 'apx'), key=lambda m: m['chapter'])
    def unit(m):
        return {'text': f"{m['label']} · {m['title']}", 'collapsed': True,
                'items': [{'text': T['sb_intro'], 'link': f"{BASE}{m['slug']}/"}] +
                         [{'text': f"{s['num']} {s['title']}", 'link': s['link']} for s in m['sections']]}
    items = [{'text': T['sb_about'], 'link': BASE}]
    if preface:
        items.append({'text': preface, 'link': f'{BASE}preface'})
    for n, title, chapters in book_parts(src):
        group = [unit(done[ch]) for ch in chapters if ch in done]
        if n in closing:
            group.append({'text': closing[n]['title'], 'link': f"{BASE}{closing[n]['slug']}/"})
        if group:
            items.append({'text': T['sb_part'].format(n=n, title=title), 'collapsed': False, 'items': group})
    if apx:
        items.append({'text': T['appendices'], 'collapsed': False, 'items': [unit(m) for m in apx]})
    if afterword:
        items.append({'text': afterword, 'link': f'{BASE}afterword'})
    SIDEBAR_JSON.write_text(json.dumps(items, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')


def build_landing(src, preface=None, afterword=None):
    """책 첫 쪽(notes/dlbook/index.md): 전체 목차를 main.tex 에서 읽어 싣고, 올라온 장만 링크한다."""
    main = (MAIN_TEX or src / 'main.tex').read_text(encoding='utf-8')
    metas = [json.loads(p.read_text(encoding='utf-8')) for p in OUT_ROOT.glob('*/meta.json')]
    done = {m['chapter']: m for m in metas if m.get('kind', 'ch') == 'ch'}
    extra = {m['slug']: m for m in metas if m.get('kind') in ('apx', 'closing')}
    titles_tsv = {}
    if LANG != 'ko' and TR_DIR and (TR_DIR / 'chapter_titles.tsv').exists():     # 아직 번역되지 않은 장의 영문 제목
        for ln in (TR_DIR / 'chapter_titles.tsv').read_text(encoding='utf-8').splitlines()[1:]:
            if '\t' in ln:
                k, v = ln.split('\t', 1)
                titles_tsv[k] = v
    def ch_title(fname):
        p = CHAP_DIR / f'{fname}.tex'
        if not p.exists():
            return titles_tsv.get(fname) or fname
        t = p.read_text(encoding='utf-8')
        m = re.search(r'\\chapter\*?\{', t)
        title, _ = read_group(t, m.end() - 1)
        return plain(title)
    rows, vol = [], {1: 1, 2: 1, 3: 2, 4: 3, 5: 3, 6: 4, 7: 4, 8: 5, 9: 5}
    seen_apx = False
    for m in re.finditer(r'^\s*\\(dlpart|dlch|dlapx|dlplain)\{([^}]*)\}(?:\{([^}]*)\})?', main, re.M):
        kind, a, b = m.groups()
        if kind == 'dlplain':
            if re.fullmatch(r'P\d_closing', a):
                u = unit_info(a)
                if u['slug'] in extra:
                    rows.append(f'- **[{u["label"]}](./{u["slug"]}/index.md)**')
                else:
                    rows.append(f'- <span class="dl-todo">{u["label"]}</span>')
            continue
        if kind == 'dlpart':
            n = int(a)
            head = T['toc_part'].format(n=n, title=b) if n <= 9 else b
            sub = f' <span class="dl-vol">{T["toc_vol"].format(v=vol[n])}</span>' if n in vol else ''
            rows.append(f'\n### {head}{sub} {{#part{n}}}\n' if n <= 9 else f'\n### {head}{sub}\n')   # #partN: 본문의 "N부" 가 가리키는 곳
        elif kind == 'dlch':
            n = int(a); title = esc(ch_title(f'CH{a}'))
            if n in done:
                rows.append(f'- **[{T["toc_ch"].format(n=n, title=title)}](./{done[n]["slug"]}/index.md)**')
            else:
                rows.append(f'- <span class="dl-todo">{T["toc_ch"].format(n=n, title=title)}</span>')
        else:
            if not seen_apx and not any(r.strip().startswith('### ' + T['appendices']) for r in rows):   # main.tex 에 부록 표지(\dlpart)가 없을 때만 제목을 넣는다
                rows.append(f'\n### {T["appendices"]}\n')
            seen_apx = True
            u = unit_info(b)
            if u['slug'] in extra:
                rows.append(f'- **[{u["label"]} · {esc(ch_title(b))}](./{u["slug"]}/index.md)**')
            else:
                rows.append(f'- <span class="dl-todo">{u["label"]} · {esc(ch_title(b))}</span>')
    n_done = len(done)
    about = ABOUT_MD.read_text(encoding='utf-8').strip()   # 일러두기·저작권·제작 방식·버전 (손으로 고치는 글)
    n_extra = len(extra)
    pdf_note = ''                                # 통합본이 원고 폴더에 있으면 쪽수와 크기를 적는다
    if LANG == 'ko' and (src / 'main.pdf').exists():
        info = subprocess.run(['pdfinfo', str(src / 'main.pdf')], capture_output=True, text=True).stdout
        pm = re.search(r'Pages:\s+(\d+)', info)
        mb = round((src / 'main.pdf').stat().st_size / 1e6)
        pdf_note = f' <span class="dl-bookpdf-note">{T["pdf_note"].format(pages=int(pm.group(1)), mb=mb, status=BOOK_PDF_STATUS)}</span>' if pm else ''
    if LANG != 'ko':
        (OUT_ROOT / 'index.md').write_text(landing_en(rows, preface, afterword, about, pdf_note), encoding='utf-8')
        return
    md = f"""---
title: "{BOOK_TITLE}"
pdf: false
---

<script setup>
import {{ withBase }} from 'vitepress'
</script>

<div class="dlbook">

# {BOOK_TITLE}

<p class="dl-subtitle">어떻게 만드는가 · 왜 작동하는가 · 믿을 수 있는가</p>

> 제작: 성신여자대학교 AI융합학과 고원준 (<a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>)

<p class="dl-bookpdf">{BOOK_PDF_LINK}{pdf_note}</p>

## 목차
{('- **[' + preface + '](./preface.md)**' + chr(10)) if preface else ''}{chr(10).join(rows)}
{(chr(10) + '<!-- 앞 목록과 떼어 놓는다: 빈 줄만 두면 한 목록으로 이어져 부록 항목의 줄 간격이 넓어진다 -->' + chr(10) + chr(10) + '- **[' + afterword + '](./afterword.md)**' + chr(10)) if afterword else ''}
## 실습 노트북

각 장의 실험 코드는 [sswu-prism-lab/TB-of-DL](https://github.com/sswu-prism-lab/TB-of-DL) 저장소에 공개되어 있습니다.

{about}

</div>
"""
    (OUT_ROOT / 'index.md').write_text(md, encoding='utf-8')


def landing_en(rows, preface, afterword, about, pdf_note):
    """영문판 첫 쪽 (notes/en/dlbook/index.md)."""
    pdf = f'<p class="dl-bookpdf">{BOOK_PDF_LINK}{pdf_note}</p>\n\n' if BOOK_PDF_LINK else ''
    pre = ('- **[' + preface + '](./preface.md)**' + chr(10)) if preface else ''
    aft = (chr(10) + '<!-- keep apart from the list above -->' + chr(10) + chr(10) + '- **[' + afterword + '](./afterword.md)**' + chr(10)) if afterword else ''
    return f"""---
title: "{BOOK_TITLE}"
pdf: false
---

<script setup>
import {{ withBase }} from 'vitepress'
</script>

<div class="dlbook">

# {BOOK_TITLE}

<p class="dl-subtitle">How It Is Built · Why It Works · Whether It Can Be Trusted</p>

> By Wonjun Ko, Department of AI Convergence, Sungshin Women's University (<a href="mailto:wjko@sungshin.ac.kr" class="rainbow-link">wjko@sungshin.ac.kr</a>)

{pdf}This English edition is being translated chapter by chapter from the [Korean edition](../../dlbook/index.md).
Chapters that are not translated yet are listed without links; references to them lead to the Korean pages.
Chapter, section, equation, figure, and theorem numbers are the same in both editions.

## Contents
{pre}{chr(10).join(rows)}
{aft}
## Lab notebooks

The code for the experiments in each chapter is available in the [sswu-prism-lab/TB-of-DL](https://github.com/sswu-prism-lab/TB-of-DL) repository.

{about}

</div>
"""


def write_page_manifest():
    """영문판에 있는 쪽 목록 (테마의 언어 전환 링크가 읽는다): ["ch06/6-1", "ch06/index", "index", ...]"""
    pages = sorted(str(p.relative_to(OUT_ROOT).with_suffix('')) for p in OUT_ROOT.rglob('*.md'))
    (REPO / 'notes' / '.vitepress' / 'dlbook-en.pages.json').write_text(json.dumps(pages, indent=0) + '\n', encoding='utf-8')


def set_lang(lang, src, tr):
    """--lang 에 따라 출력 위치·문구·원고 위치를 정한다."""
    global LANG, OUT_ROOT, BASE, CHAP_DIR, MAIN_TEX, TR_DIR, SIDEBAR_JSON, ABOUT_MD, BOOK_TITLE, BOOK_PDF, BOOK_PDF_LINK
    LANG = lang
    if lang == 'ko':
        CHAP_DIR, MAIN_TEX = src / 'chapters', src / 'main.tex'
        return
    TR_DIR = tr or src / 'en'
    CHAP_DIR, MAIN_TEX = TR_DIR / 'chapters', TR_DIR / 'main.tex'
    OUT_ROOT = REPO / 'notes' / 'en' / 'dlbook'
    BASE = '/en/dlbook/'
    SIDEBAR_JSON = REPO / 'notes' / '.vitepress' / 'dlbook-en.sidebar.json'
    ABOUT_MD = Path(__file__).with_name('about-en.md')
    BOOK_TITLE = 'Theoretical Foundations of Deep Learning'
    # 영문 책 전체 PDF 는 배포 워크플로가 아직 싣지 않는다. 실게 되면 EN_BOOK_PDF 를 True 로 바꾼다.
    BOOK_PDF = '/en/dlbook/pdf/DLBook-en.pdf'
    BOOK_PDF_LINK = (f'<a :href="withBase(\'{BOOK_PDF}\')" target="_blank" download="DLBook-en.pdf">Download the whole book (PDF)</a>')
    T.clear(); T.update(T_EN)
    THM.clear(); THM.update(THM_EN)
    REFS.clear(); REFS.update(REFS_EN)
    Converter.ALG_IO = {'KwIn': 'Input', 'KwOut': 'Output', 'KwData': 'Input', 'KwResult': 'Output', 'KwHyper': 'Hyperparameters'}
    Converter.AUTO_REF = re.compile(
        r'(?P<apx>Appendix (?P<al>[A-I])(?P<as>(?:\.\d+){0,2})(?![A-Za-z\d]))'
        r'|(?P<closing>(?<![\d.])Part (?P<cn>[1-9]) Closing)'
        r'|(?P<sub>(?:Section |§)(?P<sn>(?:\d{1,2}|[A-I])\.\d{1,2}\.\d{1,2})(?![\d]))'
        r'|(?P<sec>(?:Section |§)(?P<en>(?:\d{1,2}|[A-I])\.\d{1,2})(?![\d.]))'
        r'|(?P<ch>Chapter (?P<hn>\d{1,2})(?![\d.]))'
        r'|(?P<part>Part (?P<pn>[1-9])(?![\d]))')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--src', required=True, type=Path, help='원고 디렉터리 (main.tex 가 있는 곳)')
    ap.add_argument('--chapter', required=True, nargs='+', help='예: CH05 CH06 CH07')
    ap.add_argument('--no-pdf', action='store_true', help='책 전체 PDF 내려받기 링크를 달지 않는다')
    ap.add_argument('--lang', choices=['ko', 'en'], default='ko', help='en: 영문판 (원고의 en/chapters → notes/en/dlbook)')
    ap.add_argument('--tr', type=Path, help='영문판 원고 디렉터리 (기본: <src>/en)')
    a = ap.parse_args()
    set_lang(a.lang, a.src, a.tr)
    with_pdf = not a.no_pdf and (a.lang == 'ko' or EN_BOOK_PDF)   # 영문 PDF 가 없는 동안에는 --no-pdf 와 같다
    if not with_pdf and a.lang != 'ko':
        BOOK_PDF_LINK = ''
    # 두 번 돈다: 첫 번째에서 각 장의 라벨 위치(labels.json)를 만들고, 두 번째에서 장 사이 참조를 링크로 잇는다.
    for rnd in (1, 2):
        for ch in a.chapter:
            slug = unit_info(ch)['slug']
            pdf = with_pdf
            if (OUT_ROOT / slug / 'img').exists():
                shutil.rmtree(OUT_ROOT / slug / 'img')
            for old in (OUT_ROOT / slug).glob('*.md'):
                old.unlink()
            meta = Converter(a.src, ch, pdf).run()
            if rnd == 2:
                print(ch, json.dumps(meta['stats'], ensure_ascii=False))
    preface = build_plain(a.src, 'CH00', 'preface')
    afterword = build_plain(a.src, 'CH99', 'afterword')
    build_sidebar(a.src, preface, afterword)
    build_landing(a.src, preface, afterword)
    if a.lang != 'ko':
        write_page_manifest()
