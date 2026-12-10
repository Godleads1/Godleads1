"""Generate the hand-made profile SVGs (pipeline + escrow flow). Usage: python scripts/render_static_art.py assets"""
import sys
from pathlib import Path

OUT = Path(sys.argv[1])

BASE_STYLE = """
  text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace}
  .reveal{opacity:0;animation:reveal .5s ease-out forwards}
  @keyframes reveal{from{opacity:0;transform:translateY(6px)}to{opacity:1;transform:translateY(0)}}
  @keyframes flow{to{stroke-dashoffset:-40}}
  @keyframes pulse{0%,100%{opacity:.8}50%{opacity:1}}
"""
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.reveal,.grow{opacity:1}}"


def chrome(w, h, title_bar):
    return (f'<rect width="{w}" height="{h}" rx="18" fill="#050b12"/>'
            f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="17" fill="none" stroke="#1d4059"/>'
            '<circle cx="30" cy="26" r="5" fill="#fb7185"/><circle cx="48" cy="26" r="5" fill="#fbbf24"/>'
            '<circle cx="66" cy="26" r="5" fill="#34d399"/>'
            f'<text x="88" y="31" fill="#7896aa" font-size="13">{title_bar}</text>')


# ---------------------------------------------------------------- pipeline
STAGES = ["PLAN", "BUILD", "TEST", "PILOT", "LIVE"]
STAGE_COLOR = ["#a78bfa", "#fbbf24", "#38bdf8", "#2dd4bf", "#34d399"]
PROJECTS = [  # name, short note, stage index
    ("banda", "business support platform", 3),
    ("Haus of Zyzy", "fashion e-commerce", 4),
    ("Shepherd Connect", "church check-in", 4),
    ("Xspeeria", "cross-border FX infra", 1),
    ("VSURED", "visitor management", 1),
    ("Dataplegma", "enterprise data + AI", 1),
    ("KingdomCare", "multi-church platform", 1),
    ("Launch-Ready", "builder's kit", 0),
]


def pipeline():
    w, top, row_h = 860, 96, 34
    h = top + row_h * len(PROJECTS) + 52
    x0, x1 = 300, 820
    col = [x0 + i * (x1 - x0) / (len(STAGES) - 1) for i in range(len(STAGES))]
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
         'role="img" aria-labelledby="t d">',
         '<title id="t">Venture pipeline</title>',
         '<desc id="d">Stage of each initiative: ' +
         "; ".join(f"{n} — {STAGES[s].lower()}" for n, _, s in PROJECTS) + '.</desc>',
         f'<style>{BASE_STYLE}.grow{{opacity:0;animation:reveal .4s ease-out forwards}}'
         '.ping{transform-box:fill-box;transform-origin:center;animation:ping 2.4s ease-out infinite}'
         '@keyframes ping{0%{opacity:.7;transform:scale(1)}100%{opacity:0;transform:scale(2.6)}}'
         f'{REDUCED}</style>',
         chrome(w, h, "pipeline --watch --all-ventures")]
    # stage headers + guide lines
    for i, (sx, name) in enumerate(zip(col, STAGES)):
        p.append(f'<text x="{sx:.0f}" y="{top-30}" fill="{STAGE_COLOR[i]}" font-size="11" '
                 f'text-anchor="middle" letter-spacing="2">{name}</text>')
        p.append(f'<line x1="{sx:.0f}" y1="{top-18}" x2="{sx:.0f}" y2="{top + row_h*len(PROJECTS) - 14}" '
                 'stroke="#17324a" stroke-dasharray="2 5"/>')
    for r, (name, note, stage) in enumerate(PROJECTS):
        y = top + r * row_h
        d = 0.25 + r * 0.16
        end = col[stage]
        colr = STAGE_COLOR[stage]
        travel = 0.5 + stage * 0.28
        p.append(f'<g class="grow" style="animation-delay:{d:.2f}s">')
        p.append(f'<text x="34" y="{y+4}" fill="#e6f1f7" font-size="14" font-weight="700">{name}</text>')
        p.append(f'<text x="34" y="{y+19}" fill="#6f8ca0" font-size="11">{note}</text>')
        p.append(f'<line x1="{x0}" y1="{y}" x2="{x1}" y2="{y}" stroke="#13212d" stroke-width="4" stroke-linecap="round"/>')
        # filled track grows from PLAN to current stage
        p.append(f'<line x1="{x0}" y1="{y}" x2="{x0}" y2="{y}" stroke="{colr}" stroke-width="4" '
                 f'stroke-linecap="round" opacity=".55"><animate attributeName="x2" from="{x0}" to="{end:.0f}" '
                 f'begin="{d+.2:.2f}s" dur="{travel:.2f}s" fill="freeze" calcMode="spline" '
                 'keySplines=".2 .8 .2 1" keyTimes="0;1"/></line>')
        # passed stages get small ticks
        for i in range(stage):
            p.append(f'<circle cx="{col[i]:.0f}" cy="{y}" r="3" fill="#050b12" stroke="{STAGE_COLOR[i]}"/>')
        # current position marker
        p.append(f'<g transform="translate({x0} {y})"><animateTransform attributeName="transform" type="translate" '
                 f'from="{x0} {y}" to="{end:.0f} {y}" begin="{d+.2:.2f}s" dur="{travel:.2f}s" fill="freeze" '
                 'calcMode="spline" keySplines=".2 .8 .2 1" keyTimes="0;1"/>'
                 f'<circle class="ping" r="7" fill="{colr}" style="animation-delay:{d+travel:.2f}s"/>'
                 f'<circle r="7" fill="{colr}"/><circle r="3" fill="#050b12"/></g>')
        p.append('</g>')
    p.append(f'<text class="reveal" style="animation-delay:2.2s" x="34" y="{h-22}" fill="#5eead4" font-size="12">'
             '# honest status: shipped means shipped; everything else says where it really is</text>')
    p.append('</svg>')
    return "\n".join(p)


# ---------------------------------------------------------------- escrow flow
def escrow():
    w, h, cyc = 860, 360, 9
    p = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
         'role="img" aria-labelledby="t d">',
         '<title id="t">How an Xspeeria trade settles</title>',
         '<desc id="d">Two users match at an agreed rate, both deposit into a licensed partner bank\'s escrow, '
         'add their own payout accounts, and the bank pays each side out. Xspeeria never holds the money.</desc>',
         f'<style>{BASE_STYLE}'
         '.wire{fill:none;stroke:#1d4059;stroke-width:2}'
         '.live{fill:none;stroke-width:2;stroke-dasharray:6 10;animation:flow 1.6s linear infinite}'
         f'.step{{opacity:.28;animation:step {cyc}s linear infinite}}'
         '@keyframes step{0%,22%{opacity:1}26%,100%{opacity:.28}}'
         '.vault{animation:pulse 3s ease-in-out infinite}'
         '@media (prefers-reduced-motion:reduce){*{animation:none!important}.step{opacity:1}}</style>',
         chrome(w, h, "xspeeria settle --trade NGN-USD --custody=none")]

    def node(x, y, w_, title, sub, colr):
        return (f'<rect x="{x}" y="{y}" width="{w_}" height="54" rx="10" fill="#07111b" stroke="{colr}"/>'
                f'<text x="{x+w_/2}" y="{y+23}" fill="#e6f1f7" font-size="14" font-weight="700" text-anchor="middle">{title}</text>'
                f'<text x="{x+w_/2}" y="{y+41}" fill="#8aa5b7" font-size="11" text-anchor="middle">{sub}</text>')

    # nodes
    p.append(node(40, 70, 170, "USER A · LAGOS", "has NGN · needs USD", "#2dd4bf"))
    p.append(node(650, 70, 170, "USER B · NEW YORK", "has USD · needs NGN", "#38bdf8"))
    p.append('<g class="vault">' + node(320, 150, 220, "PARTNER BANK ESCROW", "licensed · holds both legs", "#fbbf24") + '</g>')
    p.append(node(40, 240, 170, "A's USD ACCOUNT", "A's own · last 4 shown", "#34d399"))
    p.append(node(650, 240, 170, "B's NGN ACCOUNT", "B's own · last 4 shown", "#34d399"))

    paths = {
        "match": "M210 90 C 360 40, 500 40, 650 90",
        "depA": "M125 124 C 125 170, 220 177, 320 177",
        "depB": "M735 124 C 735 170, 640 177, 540 177",
        "payA": "M360 204 C 320 250, 260 267, 210 267",
        "payB": "M500 204 C 540 250, 600 267, 650 267",
    }
    colors = {"match": "#a78bfa", "depA": "#2dd4bf", "depB": "#38bdf8", "payA": "#34d399", "payB": "#34d399"}
    for k, d in paths.items():
        p.append(f'<path id="{k}" class="wire" d="{d}"/>')
        p.append(f'<path class="live" d="{d}" stroke="{colors[k]}" opacity=".55"/>')

    # packets: timed inside a repeating cycle (start,end as fraction of cycle)
    timing = {"match": (0.02, 0.2), "depA": (0.27, 0.45), "depB": (0.27, 0.45),
              "payA": (0.77, 0.95), "payB": (0.77, 0.95)}
    labels = {"match": "rate", "depA": "₦", "depB": "$", "payA": "$", "payB": "₦"}
    for k, (s, e) in timing.items():
        kt = f"0;{s};{e};1"
        p.append(f'<g opacity="0"><animate attributeName="opacity" values="0;1;1;0" keyTimes="0;{s};{e};{min(e+0.02,1)}" '
                 f'dur="{cyc}s" repeatCount="indefinite" calcMode="discrete"/>'
                 f'<circle r="11" fill="{colors[k]}"/><text y="4" fill="#050b12" font-size="11" font-weight="700" '
                 f'text-anchor="middle">{labels[k]}</text>'
                 f'<animateMotion dur="{cyc}s" repeatCount="indefinite" keyPoints="0;0;1;1" keyTimes="{kt}" '
                 f'calcMode="linear"><mpath href="#{k}"/></animateMotion></g>')

    # step legend (highlights in sequence)
    steps = [("01", "match at agreed rate"), ("02", "both sides fund escrow"),
             ("03", "add own payout accounts"), ("04", "bank pays both sides")]
    for i, (n, t) in enumerate(steps):
        x = 40 + i * 200
        p.append(f'<g class="step" style="animation-delay:{i*cyc/4:.2f}s">'
                 f'<rect x="{x-8}" y="306" width="190" height="30" rx="8" fill="#07111b" stroke="#1d4059"/>'
                 f'<text x="{x}" y="326" fill="#5eead4" font-size="12" font-weight="700">{n}</text>'
                 f'<text x="{x+24}" y="326" fill="#c7d6e0" font-size="11">{t}</text></g>')
    # step 03: payout accounts glow
    for x in (40, 650):
        p.append(f'<rect x="{x}" y="240" width="170" height="54" rx="10" fill="none" stroke="#34d399" stroke-width="3" opacity="0">'
                 f'<animate attributeName="opacity" values="0;0;1;0;0" keyTimes="0;.5;.6;.72;1" dur="{cyc}s" repeatCount="indefinite"/></rect>')
    p.append('<text x="430" y="98" fill="#a78bfa" font-size="11" text-anchor="middle">matched on Xspeeria</text>')
    p.append('<text x="430" y="234" fill="#fbbf24" font-size="12" text-anchor="middle" font-weight="700">'
             'Xspeeria holds: ₦0 · $0</text>')
    p.append('</svg>')
    return "\n".join(p)


OUT.mkdir(parents=True, exist_ok=True)
(OUT / "pipeline.svg").write_text(pipeline(), encoding="utf-8")
(OUT / "escrow-flow.svg").write_text(escrow(), encoding="utf-8")
print("ok")
