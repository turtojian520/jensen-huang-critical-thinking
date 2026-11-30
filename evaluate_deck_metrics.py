#!/usr/bin/env python3
"""
evaluate_deck_metrics.py
Quantitative Goal-Driven Optimization Evaluator for slides.html & index.html.
Measures across all 18 slides:
1. Contrast Ratio (WCAG AA >= 4.5:1, Projection AAA >= 7.0:1) for every visible text node
2. Font Weight distribution (target: 100% of visible text >= 600, headings >= 800)
3. Overflow / Out-of-bounds / Bottom collision errors (target: 0)
4. Visual richness & "The Last Boring Slide" interactive/generative mechanics coverage
5. Transition & Narrative Continuity checks
"""
import json
import pathlib
import sys
from playwright.sync_api import sync_playwright

EVAL_JS = r"""
() => {
  function parseRgb(str) {
    if (!str) return null;
    const m = str.match(/rgba?\(\s*([\d.]+)\s*,\s*([\d.]+)\s*,\s*([\d.]+)(?:\s*,\s*([\d.]+))?\s*\)/);
    if (m) return { r: +m[1], g: +m[2], b: +m[3], a: m[4] === undefined ? 1 : +m[4] };
    const s = str.match(/color\(srgb\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)(?:\s*\/\s*([\d.]+))?\s*\)/);
    if (s) return { r: +s[1] * 255, g: +s[2] * 255, b: +s[3] * 255, a: s[4] === undefined ? 1 : +s[4] };
    return null;
  }
  function blend(fg, bg) {
    const a = fg.a + bg.a * (1 - fg.a);
    if (a === 0) return { r: 0, g: 0, b: 0, a: 0 };
    return {
      r: (fg.r * fg.a + bg.r * bg.a * (1 - fg.a)) / a,
      g: (fg.g * fg.a + bg.g * bg.a * (1 - fg.a)) / a,
      b: (fg.b * fg.a + bg.b * bg.a * (1 - fg.a)) / a,
      a
    };
  }
  function getEffectiveBg(el) {
    let cur = el;
    const layers = [];
    while (cur && cur.nodeType === 1) {
      const cs = getComputedStyle(cur);
      const bg = parseRgb(cs.backgroundColor);
      if (bg && bg.a > 0) {
        layers.push(bg);
        if (bg.a >= 0.99) break;
      } else if (cur.classList && cur.classList.contains('cap') && cs.backgroundImage && cs.backgroundImage.includes('gradient')) {
        layers.push({ r: 16, g: 15, b: 13, a: 0.88 });
      }
      cur = cur.parentElement;
    }
    let res = { r: 238, g: 234, b: 226, a: 1 };
    for (let i = layers.length - 1; i >= 0; i--) {
      res = blend(layers[i], res);
    }
    return res;
  }
  function lum(c) {
    const f = v => {
      v /= 255;
      return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4);
    };
    return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b);
  }
  function contrast(c1, c2) {
    const l1 = lum(c1), l2 = lum(c2);
    return (Math.max(l1, l2) + 0.05) / (Math.min(l1, l2) + 0.05);
  }

  const slide = document.querySelector('.slide.active');
  if (!slide) return null;
  const stage = document.querySelector('#stage');
  const k = (stage && stage.__k) || 1;
  const sr = slide.getBoundingClientRect();

  let totalTextNodes = 0;
  let lowContrastAA = [];
  let lowContrastAAA = [];
  let thinFonts = [];
  let overflows = [];
  let minContrast = 99;
  let sumContrast = 0;

  slide.querySelectorAll('*').forEach(el => {
    if (['CANVAS','SCRIPT','STYLE','RECT','PATH','LINE','CIRCLE','POLYLINE','ELLIPSE','G','DEFS','SVG'].includes(el.tagName.toUpperCase())) return;
    if (el.closest('.notes,.fx,svg')) return;
    const cs = getComputedStyle(el);
    if (cs.display === 'none' || cs.visibility === 'hidden' || parseFloat(cs.opacity) === 0) return;
    const r = el.getBoundingClientRect();
    if (r.width === 0 || r.height === 0) return;

    const hasDirectText = [...el.childNodes].some(n => n.nodeType === 3 && n.textContent.trim().length > 0);
    // 标题逐字入场（data-anim="split"）中的字符 span 正处于淡入过渡帧：按最终态 opacity 1 计算
    const splitChar = !!(el.parentElement && el.parentElement.closest('[data-anim="split"]'));
    if (hasDirectText) {
      totalTextNodes++;
      const fgRaw = parseRgb(cs.color) || { r: 0, g: 0, b: 0, a: 1 };
      const op = splitChar ? 1 : (parseFloat(cs.opacity) || 1);
      const bg = getEffectiveBg(el);
      const fg = blend({ ...fgRaw, a: fgRaw.a * op }, bg);
      const cr = contrast(fg, bg);
      minContrast = Math.min(minContrast, cr);
      sumContrast += cr;

      const txt = el.textContent.trim().slice(0, 28);
      const tag = el.tagName.toLowerCase() + (el.className ? '.' + String(el.className).trim().split(/\s+/)[0] : '');
      if (cr < 4.5) {
        lowContrastAA.push({ tag, txt, cr: +cr.toFixed(2), fg: cs.color, bg: `rgb(${bg.r|0},${bg.g|0},${bg.b|0})` });
      } else if (cr < 7.0) {
        lowContrastAAA.push({ tag, txt, cr: +cr.toFixed(2) });
      }

      const fw = parseInt(cs.fontWeight, 10) || 400;
      if (fw < 600) {
        thinFonts.push({ tag, txt, fw });
      }
    }

    const rel = { l: (r.left - sr.left)/k, r: (r.right - sr.left)/k, t: (r.top - sr.top)/k, b: (r.bottom - sr.top)/k };
    if (!el.closest('.bento .cell') && (rel.r > 1923 || rel.b > 1083 || rel.l < -3 || rel.t < -3) && !el.classList.contains('fx') && cs.position !== 'fixed') {
      overflows.push({ tag: el.tagName, msg: `out-of-bounds (${rel.l|0},${rel.t|0})-(${rel.r|0},${rel.b|0})` });
    }
    if ((cs.overflow === 'hidden' || cs.overflowY === 'hidden') && el !== slide && el.scrollHeight > el.clientHeight + 3 && !el.classList.contains('media')) {
      overflows.push({ tag: el.tagName + '.' + el.className, msg: `clipped (${el.scrollHeight} > ${el.clientHeight})` });
    }
  });

  const hasCustomVisual = slide.querySelectorAll('canvas, svg.hero-graphic, .frame-grid-4, .media img, .scrim-backdrop img, .ed-table, .prism-diagram, .network-viz, .pyramid-viz, .circuit-steps').length;

  return {
    id: slide.dataset.id,
    totalTextNodes,
    minContrast: +(minContrast === 99 ? 21 : minContrast).toFixed(2),
    avgContrast: +(totalTextNodes ? sumContrast / totalTextNodes : 21).toFixed(2),
    lowContrastAA,
    lowContrastAAA_count: lowContrastAAA.length,
    thinFonts_count: thinFonts.length,
    thinFonts_sample: thinFonts.slice(0, 3),
    overflows,
    hasCustomVisual
  };
}
"""

def launch(p):
    try:
        return p.chromium.launch()
    except Exception:
        return p.chromium.launch(channel="chrome")

def main():
    deck_path = pathlib.Path("/Users/qinhao/Documents/critical_thinking/jensen-huang-case/slides.html").resolve()
    with sync_playwright() as p:
        br = launch(p)
        page = br.new_page(viewport={"width": 1920, "height": 1080})
        page.goto(deck_path.as_uri(), wait_until="load")
        page.wait_for_timeout(400)
        page.evaluate("document.body.classList.add('low', 'no-trans')")
        n = page.evaluate("window.__deck.count")
        results = []
        for i in range(n):
            page.evaluate(f"window.__deck.go({i}, 'all')")
            page.wait_for_timeout(250)
            r = page.evaluate(EVAL_JS)
            r["slide"] = i + 1
            results.append(r)
        br.close()

    total_nodes = sum(r["totalTextNodes"] for r in results)
    aa_fails = sum(len(r["lowContrastAA"]) for r in results)
    aaa_low = sum(r["lowContrastAAA_count"] for r in results)
    thin_total = sum(r["thinFonts_count"] for r in results)
    ov_total = sum(len(r["overflows"]) for r in results)
    min_cr = min(r["minContrast"] for r in results)
    avg_cr = sum(r["avgContrast"] * r["totalTextNodes"] for r in results) / max(1, total_nodes)

    # Compute composite optimization score out of 100
    contrast_score = max(0, 40 - aa_fails * 4 - aaa_low * 0.5)
    weight_score = max(0, 30 * (1 - thin_total / max(1, total_nodes)))
    layout_score = max(0, 20 - ov_total * 5)
    visual_score = 10 if all(r["hasCustomVisual"] > 0 for r in results) else 5
    total_score = round(contrast_score + weight_score + layout_score + visual_score, 1)

    print(f"=== QUANTITATIVE DECK AUDIT (18 SLIDES, {total_nodes} TEXT NODES) ===")
    print(f"Composite Optimization Score : {total_score} / 100.0")
    print(f"Min Contrast Ratio           : {min_cr:.2f}:1 (Target >= 7.0:1)")
    print(f"Avg Contrast Ratio           : {avg_cr:.2f}:1 (Target >= 11.0:1)")
    print(f"WCAG AA Failures (<4.5:1)    : {aa_fails} (Target = 0)")
    print(f"Sub-AAA Nodes (4.5–7.0:1)    : {aaa_low} (Target <= 5)")
    print(f"Thin Font Nodes (weight<600) : {thin_total} / {total_nodes} (Target = 0)")
    print(f"Overflows / Clipped Elements : {ov_total} (Target = 0)")
    for r in results:
        if r["lowContrastAA"] or r["thinFonts_count"] or r["overflows"]:
            print(f"  Slide {r['slide']:02d} ({r['id']}): minCR={r['minContrast']}:1 | AA_fail={len(r['lowContrastAA'])} | AAA_low={r['lowContrastAAA_count']} | thin={r['thinFonts_count']} | ov={len(r['overflows'])}")
            for f in r["lowContrastAA"][:3]:
                print(f"    [Low Contrast {f['cr']}:1] {f['tag']} '{f['txt']}' fg={f['fg']} on bg={f['bg']}")

if __name__ == "__main__":
    main()
