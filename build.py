import json
import os
import re
import sys
from pathlib import Path

import pymupdf as fitz
from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'src'

PARTS = json.loads((ROOT / 'toc.json').read_text(encoding='utf-8'))

FRAGMENTS = [
    'src/00_cover.html',
    'src/01_front.html',
    '{{TOC}}',
    'src/part1.html',
    'src/02_intro.html',
    'src/03_ch1.html',
    'src/04_ch2.html',
    'src/part2.html',
    'src/05_ch3.html',
    'src/06_ch4.html',
    'src/07_ch5.html',
    'src/part3.html',
    'src/08_ch6.html',
    'src/09_ch7.html',
    'src/10_epilogue.html',
    'src/11_appendix.html',
    'src/12_backcover.html',
]

CHAPTERS = []
for pi, part in enumerate(PARTS['parts']):
    for ch in part['chapters']:
        ch['part_index'] = pi
        ch['part_label'] = part['label']
        ch['part_title'] = part['title']
        CHAPTERS.append(ch)

ANCHORS = [ch['anchor'] for ch in CHAPTERS]
PART_ANCHORS = [f'part{i+1}' for i in range(len(PARTS['parts']))]


def render_toc(page_numbers=None):
    parts_html = []
    for part in PARTS['parts']:
        parts_html.append(f'<div class="toc-part">{part["label"]}　{part["title"]}</div>')
        for ch in part['chapters']:
            if page_numbers is None:
                p = '—'
            else:
                p = str(page_numbers.get(ch['anchor'], '—'))
            parts_html.append(
                '<div class="toc-row">'
                f'<span class="n">{ch["num"]}</span>'
                f'<span class="t">{ch["title"]}</span>'
                '<span class="dots"></span>'
                f'<span class="p">{p}</span>'
                '</div>'
            )
            secs = ch.get('sections', [])
            if secs:
                sec_text = '　·　'.join(secs)
                parts_html.append(f'<div class="toc-row l2"><span class="n"></span><span class="t">{sec_text}</span></div>')
    return (
        '<section class="toc">'
        '<div class="toc-head"><div class="kicker">CONTENTS · 目录</div><h2>本书地图</h2></div>'
        + ''.join(parts_html)
        + '<div class="toc-note">页码从序章开始计算。视频中约 90 分钟的讲述，在书里被拆成三条线：质数的规律、ζ 函数的复平面，以及 2026 年那场由 AI 参与的证明。</div>'
        + '<span class="pagemark">@@toc_end@@</span>'
        '</section>'
    )


def build_html(page_numbers=None, clean=False, filename='book.html'):
    body_parts = []
    for frag in FRAGMENTS:
        if frag == '{{TOC}}':
            body_parts.append(render_toc(page_numbers))
        else:
            p = ROOT / frag
            if not p.exists():
                raise FileNotFoundError(p)
            body_parts.append(p.read_text(encoding='utf-8'))
    body = '\n'.join(body_parts)
    if clean:
        body = re.sub(r'<span class="pagemark">@@[^<]*@@</span>\s*', '', body)
    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<title>黎曼猜想：一场关于质数、零点与无穷的漫游</title>
<link rel="stylesheet" href="node_modules/katex/dist/katex.min.css">
<link rel="stylesheet" href="src/style.css">
</head>
<body>
{body}
<script src="node_modules/katex/dist/katex.min.js"></script>
<script src="node_modules/katex/dist/contrib/auto-render.min.js"></script>
<script>
document.addEventListener("DOMContentLoaded", function () {{
  renderMathInElement(document.body, {{
    delimiters: [
      {{left: "$$", right: "$$", display: true}},
      {{left: "$", right: "$", display: false}}
    ],
    throwOnError: false,
    strict: false
  }});
}});
</script>
</body>
</html>'''
    (ROOT / filename).write_text(html, encoding='utf-8')
    return html


def render_pdf(out_path, filename='book.html'):
    with sync_playwright() as p:
        browser = p.chromium.launch(channel='msedge', headless=True)
        page = browser.new_page(viewport={'width': 1240, 'height': 1754})
        page.goto((ROOT / filename).as_uri(), wait_until='load')
        page.evaluate('''async () => {
            await document.fonts.ready;
            await Promise.all(Array.from(document.images).map(img => img.complete ? true : new Promise(r => { img.onload = r; img.onerror = r; })));
            return true;
        }''')
        page.wait_for_timeout(900)
        page.pdf(path=str(out_path), prefer_css_page_size=True, print_background=True)
        browser.close()


def find_markers(pdf_path):
    doc = fitz.open(pdf_path)
    found = {}
    texts = []
    for pno in range(len(doc)):
        t = doc[pno].get_text()
        texts.append(t)
    for anchor in ANCHORS + PART_ANCHORS + ['toc_end', 'backcover']:
        needle = f'@@{anchor}@@'
        for pno, t in enumerate(texts):
            if needle in t:
                found[anchor] = pno
                break
    doc.close()
    return found, texts


def page_display(pno, main_start):
    return pno - main_start + 1


def stamp_pdf(in_path, out_path, markers):
    doc = fitz.open(in_path)
    main_start = markers.get('intro')
    if main_start is None:
        raise RuntimeError('找不到序章起始页标记 @@intro@@')
    toc_end = markers.get('toc_end', 0)
    part_pages = set()
    for i in range(len(PARTS['parts'])):
        a = f'part{i+1}'
        if a in markers:
            part_pages.add(markers[a])
    if 'backcover' in markers:
        part_pages.add(markers['backcover'])

    ch_pages = []
    for ch in CHAPTERS:
        if ch['anchor'] in markers:
            ch_pages.append((markers[ch['anchor']], ch))
    ch_pages.sort()

    header_color = (0.54, 0.58, 0.63)
    rule_color = (0.88, 0.91, 0.94)
    en_labels = {
        'intro': 'PROLOGUE',
        'ch1': '01  PRIMES',
        'ch2': '02  THE ZETA FUNCTION',
        'ch3': '03  COMPLEX NUMBERS',
        'ch4': '04  THE CRITICAL LINE',
        'ch5': '05  THE EXPLICIT FORMULA',
        'ch6': '06  AFTER THE PROOF',
        'ch7': '07  THE AI EXCAVATOR',
        'epilogue': 'EPILOGUE',
        'appendix': 'APPENDIX',
    }

    for pno in range(len(doc)):
        if pno < main_start:
            continue
        page = doc[pno]
        width, height = page.rect.width, page.rect.height
        # running header
        if pno not in part_pages:
            current = None
            for cp, ch in ch_pages:
                if cp <= pno:
                    current = ch
                else:
                    break
            if current is not None:
                # chapter start pages get no header
                is_chapter_start = any(cp == pno for cp, _ in ch_pages)
                if not is_chapter_start:
                    page.insert_text((59.5, 40.5), 'THE RIEMANN HYPOTHESIS',
                                     fontname='helv', fontsize=6.4, color=header_color)
                    right_text = en_labels.get(current['anchor'], current['title'])
                    page.insert_textbox(fitz.Rect(250, 29, 535.5, 46), right_text,
                                        fontname='helv', fontsize=6.4, color=header_color,
                                        align=fitz.TEXT_ALIGN_RIGHT)
                    page.draw_line(fitz.Point(59.5, 50.5), fitz.Point(535.5, 50.5),
                                   color=rule_color, width=0.45)
        # footer page number (skip part dividers and the back cover)
        if pno not in part_pages:
            display = page_display(pno, main_start)
            page.insert_textbox(fitz.Rect(0, height - 38, width, height - 20), str(display),
                                fontname='helv', fontsize=7.6, color=header_color,
                                align=fitz.TEXT_ALIGN_CENTER)

    # outline
    toc = [[1, '封面', 1], [1, '写在前面', 2], [1, '目录', 3]]
    for pi, part in enumerate(PARTS['parts']):
        part_anchor = f'part{pi+1}'
        part_page = markers.get(part_anchor, markers['intro']) + 1
        toc.append([1, f'{part["label"]}　{part["title"]}', part_page])
        for ch in part['chapters']:
            if ch['anchor'] in markers:
                p = markers[ch['anchor']] + 1
                prefix = {'序': '序章', '尾': '尾声', '附': '附录'}.get(ch['num'], '')
                if ch['num'].isdigit():
                    label = f'第{int(ch["num"])}章　{ch["title"]}'
                elif prefix:
                    label = f'{prefix}　{ch["title"]}'
                else:
                    label = ch['title']
                toc.append([2, label, p])
    doc.set_toc(toc)

    doc.set_metadata({
        'title': '黎曼猜想：一场关于质数、零点与无穷的漫游',
        'author': '漫士沉思录（整理改写）',
        'subject': '黎曼猜想、质数分布、解析数论，以及 2026 年由 AI 参与的形式化证明',
        'keywords': '黎曼猜想, 质数, ζ函数, 解析数论, Lean, Claude, 黎曼, 数学科普',
        'creator': 'HTML + KaTeX + Chromium',
        'producer': 'PyMuPDF',
    })

    doc.save(out_path, garbage=4, deflate=True)
    doc.close()


def main():
    build_html(None, filename='book_draft.html')
    draft = ROOT / 'book_draft.pdf'
    render_pdf(draft, 'book_draft.html')
    markers, _ = find_markers(draft)
    print('markers:', markers)
    if 'intro' not in markers:
        raise RuntimeError('标记检测失败，无法确定页码')
    page_numbers = {a: page_display(markers[a], markers['intro']) for a in ANCHORS if a in markers}
    print('page numbers:', page_numbers)

    build_html(page_numbers, filename='book_rendered.html')
    rendered = ROOT / 'book_rendered.pdf'
    render_pdf(rendered, 'book_rendered.html')
    markers2, _ = find_markers(rendered)
    page_numbers2 = {a: page_display(markers2[a], markers2['intro']) for a in ANCHORS if a in markers2}
    if page_numbers2 != page_numbers:
        print('pagination shifted, re-rendering once...')
        page_numbers = page_numbers2
        build_html(page_numbers, filename='book_rendered.html')
        render_pdf(rendered, 'book_rendered.html')
        markers2, _ = find_markers(rendered)
        page_numbers2 = {a: page_display(markers2[a], markers2['intro']) for a in ANCHORS if a in markers2}
    print('final page numbers:', page_numbers2)

    # Clean render: remove the invisible pagination markers from the text layer.
    build_html(page_numbers2, clean=True, filename='book_clean.html')
    clean_pdf = ROOT / 'book_clean.pdf'
    render_pdf(clean_pdf, 'book_clean.html')
    n_rendered = len(fitz.open(rendered))
    n_clean = len(fitz.open(clean_pdf))
    print('page count rendered/clean:', n_rendered, n_clean)
    source_pdf = clean_pdf if n_clean == n_rendered else rendered
    out = ROOT / 'Riemann-Hypothesis.pdf'
    stamp_pdf(source_pdf, out, markers2)
    print('saved', out, out.stat().st_size)


if __name__ == '__main__':
    main()
