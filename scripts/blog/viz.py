"""HTML/CSS diagram and chart components for the Suede blog. All reflow on phones; text stays in the DOM."""
import html as H

def e(s):
    return H.escape(s, quote=False)

def fig(kind, title, inner, caption, fid=None):
    idattr = f' id="{fid}"' if fid else ""
    return f'''
        <figure class="viz viz--{kind}"{idattr}>
          <p class="viz__title">{e(title)}</p>
          {inner}
          <figcaption>{caption}</figcaption>
        </figure>'''

def timeline(title, steps, caption, fail_label="Breaks when"):
    """steps: (name, text, fail or None)"""
    items = []
    for i, (name, text, fail) in enumerate(steps, 1):
        f = f'<span class="tl__fail"><b>{e(fail_label)}:</b> {e(fail)}</span>' if fail else ""
        items.append(f'<li><span class="tl__n" aria-hidden="true">{i}</span><div><strong>{e(name)}</strong><span>{e(text)}</span>{f}</div></li>')
    return fig("timeline", title, f'<ol class="tl">{"".join(items)}</ol>', caption)

def flow(title, steps, caption, loop=None):
    """Short horizontal flow (2-5 steps); stacks on phones."""
    items = "".join(f'<li><small>{e(k)}</small><strong>{e(n)}</strong><span>{e(t)}</span></li>' for k, n, t in steps)
    lp = f'<p class="flow__loop"><span aria-hidden="true">↻</span> {e(loop)}</p>' if loop else ""
    return fig("flow", title, f'<ol class="flow">{items}</ol>{lp}', caption)

def stack(title, groups, caption):
    """groups: (group_name, [(layer, deliverable)])"""
    rows = []
    for g, layers in groups:
        ls = "".join(f'<li><strong>{e(n)}</strong><span>{e(d)}</span></li>' for n, d in layers)
        rows.append(f'<div class="stack__row"><p class="stack__group">{e(g)}</p><ul>{ls}</ul></div>')
    return fig("stack", title, f'<div class="stack">{"".join(rows)}</div>', caption)

def pyramid(title, levels, caption):
    """levels: (name, text), widest first."""
    n = len(levels)
    items = "".join(
        f'<li style="--w:{100 - i * (45 / max(n - 1, 1)):.0f}%"><strong>{e(a)}</strong><span>{e(b)}</span></li>'
        for i, (a, b) in enumerate(levels))
    return fig("pyramid", title, f'<ol class="pyr">{items}</ol>', caption)

def foundation(title, levels, caption):
    """levels: (name, text) from top to bottom; bottom is the base."""
    items = "".join(f'<li><strong>{e(a)}</strong><span>{e(b)}</span></li>' for a, b in levels)
    return fig("foundation", title, f'<ol class="found">{items}</ol>', caption)

def hub(title, center, center_text, spokes, caption):
    """spokes: (name, text) up to 8."""
    sp = "".join(f'<li><strong>{e(a)}</strong><span>{e(b)}</span></li>' for a, b in spokes)
    inner = f'''<div class="hub"><div class="hub__center"><strong>{e(center)}</strong><span>{e(center_text)}</span></div><ul class="hub__spokes">{sp}</ul></div>'''
    return fig("hub", title, inner, caption)

def bars(title, rows, caption, unit="%", maxv=None, ref=None, note=None):
    """Single-series horizontal bars. rows: (label, value, display, tooltip). ref: (value, label)."""
    mx = maxv or max(v for _, v, _, _ in rows)
    lis = []
    for label, v, disp, tip in rows:
        w = 100 * v / mx
        lis.append(f'<li title="{H.escape(tip, quote=True)}"><span class="bars__label">{e(label)}</span><span class="bars__track"><span class="bars__bar" style="width:{w:.1f}%"></span><span class="bars__val">{e(disp)}</span></span></li>')
    refhtml = ""
    if ref:
        refhtml = f'<span class="bars__ref" style="--p:{ref[0] / mx:.4f}"><em>{e(ref[1])}</em></span>'
    nt = f'<p class="viz__note">{note}</p>' if note else ""
    return fig("bars", title, f'<div class="bars__wrap">{refhtml}<ul class="bars">{"".join(lis)}</ul></div>{nt}', caption)

def diverging(title, groups, caption, pos_label, neg_label):
    """groups: (group_name, [(label, value)]). Positive bars indigo right, negative orange left."""
    mx = max(abs(v) for _, rs in groups for _, v in rs) or 1
    out = []
    for g, rs in groups:
        out.append(f'<li class="div__group">{e(g)}</li>')
        for label, v in rs:
            w = 40 * abs(v) / mx
            sign = f"+{v}" if v > 0 else ("0" if v == 0 else f"−{abs(v)}")
            cls = "pos" if v > 0 else ("neg" if v < 0 else "zero")
            tip = f"{label}: {sign} domains blocking, September to December 2026"
            out.append(f'<li class="div__row div__row--{cls}" style="--w:{w:.1f}%" title="{H.escape(tip, quote=True)}"><span class="div__label">{e(label)}</span><span class="div__track"><span class="div__bar"></span><span class="div__val">{sign}</span></span></li>')
    legend = f'<p class="viz__legend"><span><i class="sw sw--pos"></i>{e(pos_label)}</span><span><i class="sw sw--neg"></i>{e(neg_label)}</span></p>'
    return fig("diverging", title, f'{legend}<ul class="div">{"".join(out)}</ul>', caption)

def tiles(title, items, caption):
    """items: (label, value, sub)"""
    t = "".join(f'<li><span class="tile__label">{e(a)}</span><strong class="tile__value">{e(b)}</strong><span class="tile__sub">{e(c)}</span></li>' for a, b, c in items)
    return fig("tiles", title, f'<ul class="tiles">{t}</ul>', caption)

def anatomy(title, code_lines, notes, caption):
    """code_lines: (n or None, text). notes: (n, name, text)."""
    cl = "\n".join((f'<span class="anat__mark">{n}</span>' if n else '<span class="anat__mark anat__mark--blank"> </span>') + e(t) for n, t in code_lines)
    ns = "".join(f'<li><span class="anat__mark">{n}</span><div><strong>{e(a)}</strong><span>{e(b)}</span></div></li>' for n, a, b in notes)
    inner = f'<div class="anat"><pre class="anat__code"><code>{cl}</code></pre><ol class="anat__notes">{ns}</ol></div>'
    return fig("anatomy", title, inner, caption)

def decision(title, cards, caption):
    """cards: (question, yes, no)"""
    c = "".join(f'<li><strong>{e(q)}</strong><p><b class="yes">Yes</b> {e(y)}</p><p><b class="no">No</b> {e(n)}</p></li>' for q, y, n in cards)
    return fig("decision", title, f'<ol class="decide">{c}</ol>', caption)

def runs(title, rows, caption):
    """rows: (engine, [bool,...]) mention dots."""
    out = []
    for eng, rr in rows:
        dots = "".join(f'<i class="dot{" dot--on" if r else ""}" aria-hidden="true"></i>' for r in rr)
        out.append(f'<li><span class="runs__eng">{e(eng)}</span><span class="runs__dots">{dots}</span><span class="runs__val">{sum(rr)} of {len(rr)} runs</span></li>')
    return fig("runs", title, f'<ul class="runs">{"".join(out)}</ul>', caption)

def callout(label, body):
    return f'''
        <aside class="callout"><p class="callout__label">{e(label)}</p><p>{body}</p></aside>'''

def checklist(items):
    return '<ul class="checklist">' + "".join(f"<li>{i}</li>" for i in items) + "</ul>"
