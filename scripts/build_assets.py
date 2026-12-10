"""Generate the animated SVGs used by the profile README.

Every graphic is written twice, assets/<name>-light.svg and assets/<name>-dark.svg,
so the README can pick one per GitHub theme with <picture>.

    python scripts/build_assets.py
    python scripts/build_assets.py --site <website>/img   # light illustrations for the website

SVGs shown through <img> cannot load web fonts or run scripts, so everything uses
system fonts and CSS / SMIL animation only.
"""
from pathlib import Path
from xml.sax.saxutils import escape

OUT = Path(__file__).resolve().parent.parent / "assets"

THEMES = {
    "light": dict(bg="#fbfaf7", card="#ffffff", ink="#1c1917", muted="#57534e", faint="#a8a29e",
                  line="#e7e5e4", road="#e7e5e4", blob=0.38, danger="#dc2626"),
    "dark": dict(bg="#0d1117", card="#161b22", ink="#e6edf3", muted="#9198a1", faint="#6e7681",
                 line="#30363d", road="#262c36", blob=0.30, danger="#f87171"),
}
# (light shade, dark shade)
ACCENTS = {
    "blue": ("#1d4ed8", "#60a5fa"),
    "violet": ("#6d28d9", "#a78bfa"),
    "teal": ("#0f766e", "#2dd4bf"),
    "orange": ("#c2410c", "#fb923c"),
    "green": ("#15803d", "#4ade80"),
    "amber": ("#b45309", "#fbbf24"),
}

SANS = "'Segoe UI', -apple-system, BlinkMacSystemFont, Helvetica, Arial, sans-serif"
SERIF = "Georgia, 'Times New Roman', serif"
MONO = "ui-monospace, 'Cascadia Code', SFMono-Regular, Consolas, Menlo, monospace"


def acc(name, theme):
    return ACCENTS[name][0 if theme == "light" else 1]


def e(text):
    return escape(text)


def svg(w, h, body, style=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'fill="none" role="img">\n<style>{style}\n'
            '@media (prefers-reduced-motion: reduce) { * { animation: none !important; } }</style>\n'
            f'{body}\n</svg>\n')


def pill(x, y, text, color, size=11, mono=True, tracking=1.2, pad=11, fill_opacity=0.12):
    per_char = size * 0.6 + tracking if mono else size * 0.56 + tracking
    w = len(text) * per_char + pad * 2
    h = size + 13
    fam = MONO if mono else SANS
    return (f'<rect x="{x}" y="{y}" width="{w:.0f}" height="{h}" rx="{h / 2}" fill="{color}" fill-opacity="{fill_opacity}"/>'
            f'<text x="{x + pad}" y="{y + h / 2 + size * 0.36:.1f}" font-family="{fam}" font-size="{size}" '
            f'letter-spacing="{tracking}" fill="{color}" font-weight="600">{e(text)}</text>'), w


# --------------------------------------------------------------------------- hero

GRAPH_STYLE = """
.flow { animation: flow 1.6s linear infinite; }
.f1 { animation-delay: .4s; } .f2 { animation-delay: .8s; } .f3 { animation-delay: 1.2s; }
@keyframes flow { to { stroke-dashoffset: -40; } }
"""


def evidence_graph(t, theme):
    """Claim node fed by four evidence nodes; used by the hero and the website."""
    blue, violet, teal = acc("blue", theme), acc("violet", theme), acc("teal", theme)
    cx, cy = 930, 190
    nodes = [("source", 790, 95), ("quote", 1075, 92), ("review", 1080, 290), ("audit log", 785, 292)]
    graph = []
    for i, (label, x, y) in enumerate(nodes):
        graph.append(f'<line x1="{x}" y1="{y}" x2="{cx}" y2="{cy}" stroke="{t["line"]}" stroke-width="2"/>')
        graph.append(f'<line class="flow f{i}" x1="{x}" y1="{y}" x2="{cx}" y2="{cy}" stroke="{blue}" stroke-width="2.5" '
                     f'stroke-linecap="round" stroke-dasharray="6 14"/>')
        graph.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{violet}"><animate attributeName="r" values="6;8;6" '
                     f'dur="3s" begin="{i * 0.7}s" repeatCount="indefinite"/></circle>')
        anchor = "end" if x < cx else "start"
        dx = -16 if x < cx else 16
        graph.append(f'<text x="{x + dx}" y="{y + 5}" text-anchor="{anchor}" font-family="{MONO}" font-size="13" '
                     f'fill="{t["muted"]}">{e(label)}</text>')
    graph.append(f'<circle cx="{cx}" cy="{cy}" r="46" fill="{blue}" fill-opacity="0.15">'
                 f'<animate attributeName="r" values="40;62;40" dur="3s" repeatCount="indefinite"/>'
                 f'<animate attributeName="fill-opacity" values="0.22;0;0.22" dur="3s" repeatCount="indefinite"/></circle>')
    graph.append(f'<circle cx="{cx}" cy="{cy}" r="38" fill="{t["card"]}" stroke="{blue}" stroke-width="2.5"/>')
    graph.append(f'<text x="{cx}" y="{cy - 2}" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{t["ink"]}">claim</text>')
    graph.append(f'<text x="{cx}" y="{cy + 16}" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{teal}">verified</text>')
    graph.append(f'<g transform="translate({cx + 30} {cy - 32})"><circle r="13" fill="{teal}"/>'
                 f'<path d="M-6 0 l4 4 l8 -9" stroke="{t["card"]}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')

    return "".join(graph)


def hero(theme):
    t = THEMES[theme]
    W, H = 1200, 380
    blue, violet, teal = acc("blue", theme), acc("violet", theme), acc("teal", theme)
    lines = [
        ("currently", "R&D intern @ SAS, until Jun 2027"),
        ("building", "AI that shows its receipts"),
        ("speaking", "Python · Java · TypeScript · Rust"),
        ("looking for", "full-time SWE / ML roles, mid-2027"),
    ]
    rot = []
    for i, (k, v) in enumerate(lines):
        rot.append(f'<text class="rot r{i}" x="64" y="286" font-family="{MONO}" font-size="17">'
                   f'<tspan fill="{blue}">$ {e(k)}</tspan><tspan fill="{t["muted"]}"> → </tspan>'
                   f'<tspan fill="{t["ink"]}">{e(v)}</tspan></text>')

    graph = [evidence_graph(t, theme)]

    status, _ = pill(64, 318, "OPEN TO FULL-TIME ROLES · MID-2027", teal, size=11)
    style = f"""
    .b1 {{ animation: drift1 18s ease-in-out infinite alternate; }}
    .b2 {{ animation: drift2 22s ease-in-out infinite alternate; }}
    .b3 {{ animation: drift3 26s ease-in-out infinite alternate; }}
    @keyframes drift1 {{ to {{ transform: translate(160px, 60px); }} }}
    @keyframes drift2 {{ to {{ transform: translate(-140px, 80px); }} }}
    @keyframes drift3 {{ to {{ transform: translate(120px, -70px); }} }}
    .rot {{ opacity: 0; animation: rot 16s infinite; }}
    .r1 {{ animation-delay: 4s; }} .r2 {{ animation-delay: 8s; }} .r3 {{ animation-delay: 12s; }}
    @keyframes rot {{ 0% {{ opacity: 0; }} 3%, 22% {{ opacity: 1; }} 25%, 100% {{ opacity: 0; }} }}
    {GRAPH_STYLE}
    .dot {{ animation: blink 2s ease-in-out infinite; }}
    @keyframes blink {{ 50% {{ opacity: .25; }} }}
    """
    body = f"""
<defs>
  <clipPath id="clip"><rect width="{W}" height="{H}" rx="24"/></clipPath>
  <filter id="blur" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="70"/></filter>
  <pattern id="dots" width="26" height="26" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.2" fill="{t['ink']}" fill-opacity="0.13"/></pattern>
  <radialGradient id="fade" cx="0.7" cy="0.5" r="0.7"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></radialGradient>
  <mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
</defs>
<g clip-path="url(#clip)">
  <rect width="{W}" height="{H}" fill="{t['bg']}"/>
  <g filter="url(#blur)" opacity="{t['blob']}">
    <circle class="b1" cx="760" cy="80" r="190" fill="{blue}"/>
    <circle class="b2" cx="1080" cy="300" r="170" fill="{violet}"/>
    <circle class="b3" cx="420" cy="360" r="160" fill="{teal}"/>
  </g>
  <rect width="{W}" height="{H}" fill="url(#dots)" mask="url(#m)"/>
  <rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="23.5" stroke="{t['line']}" stroke-width="1.5"/>
</g>
<text x="64" y="96" font-family="{MONO}" font-size="14" fill="{t['muted']}">hello, world 👋 · pune, india</text>
<text x="60" y="176" font-family="{SERIF}" font-size="74" fill="{t['ink']}" letter-spacing="-1.5">Viraj Jadhao</text>
<text x="64" y="228" font-family="{SANS}" font-size="23" fill="{t['ink']}">I build AI systems that <tspan fill="{blue}" font-weight="600">show their evidence</tspan>.</text>
{''.join(rot)}
{status}
{''.join(graph)}
"""
    return svg(W, H, body, style)


# --------------------------------------------------------------------------- now panel

def now(theme):
    t = THEMES[theme]
    W, H = 1200, 170
    tiles = [
        ("RIGHT NOW", "R&D intern at SAS", "Jul 2026 – Jun 2027 · research-oriented", "blue"),
        ("STUDYING", "B.E. Computer Engineering", "PES MCOE, Pune · CGPA 9.4 · May 2027", "violet"),
        ("NEXT", "Full-time SWE / ML roles", "Open from mid-2027 · say hi!", "teal"),
    ]
    parts = []
    tw = (W - 2 * 20) / 3
    for i, (lab, big, small, col) in enumerate(tiles):
        c = acc(col, theme)
        x = i * (tw + 20)
        parts.append(f'<rect x="{x + 1}" y="1" width="{tw - 2:.0f}" height="{H - 2}" rx="18" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>')
        parts.append(f'<rect x="{x + 1}" y="1" width="{tw - 2:.0f}" height="5" rx="2.5" fill="{c}" class="bar" style="animation-delay:{i * 0.9}s"/>')
        parts.append(f'<circle cx="{x + 36}" cy="52" r="6" fill="{c}"/>')
        parts.append(f'<circle cx="{x + 36}" cy="52" r="6" fill="none" stroke="{c}" stroke-width="2" class="ping" style="animation-delay:{i * 0.6}s"/>')
        parts.append(f'<text x="{x + 54}" y="57" font-family="{MONO}" font-size="12" letter-spacing="1.6" fill="{c}" font-weight="600">{e(lab)}</text>')
        parts.append(f'<text x="{x + 28}" y="100" font-family="{SANS}" font-size="22" font-weight="600" fill="{t["ink"]}">{e(big)}</text>')
        parts.append(f'<text x="{x + 28}" y="132" font-family="{SANS}" font-size="15" fill="{t["muted"]}">{e(small)}</text>')
    style = """
    .ping { transform-box: fill-box; transform-origin: center; animation: ping 2.4s ease-out infinite; }
    @keyframes ping { 0% { transform: scale(1); opacity: .9; } 100% { transform: scale(3.2); opacity: 0; } }
    .bar { animation: bar 2.7s ease-in-out infinite; }
    @keyframes bar { 50% { opacity: .35; } }
    """
    return svg(W, H, "".join(parts), style)


# --------------------------------------------------------------------------- project cards

def illo_arogya(t, a, theme):
    items = []
    for i in range(5):
        y = 62 + i * 28
        flagged = i in (1, 3)
        col = t["danger"] if flagged else a
        items.append(f'<rect x="36" y="{y}" width="{70 - (i % 2) * 18}" height="7" rx="3.5" fill="{t["muted"]}" fill-opacity=".35"/>')
        items.append(f'<rect x="118" y="{y}" width="26" height="7" rx="3.5" fill="{t["muted"]}" fill-opacity=".35"/>')
        mark = ('<text x="0" y="4.5" text-anchor="middle" font-family="' + SANS + '" font-size="13" font-weight="700" '
                f'fill="{t["card"]}">!</text>') if flagged else \
            f'<path d="M-4.5 0 l3 3 l6 -6.5" stroke="{t["card"]}" stroke-width="2.2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        items.append(f'<g class="mk" style="animation-delay:{0.5 + i * 0.55:.2f}s" transform="translate(176 {y + 3})">'
                     f'<circle r="10" fill="{col}"/>{mark}</g>')
    return f"""
<rect x="20" y="12" width="140" height="196" rx="10" fill="{t['card']}" stroke="{t['line']}" stroke-width="1.5"/>
<rect x="36" y="30" width="64" height="9" rx="4.5" fill="{t['ink']}" fill-opacity=".75"/>
<text x="150" y="38" text-anchor="end" font-family="{MONO}" font-size="9" fill="{t['faint']}">BILL</text>
{''.join(items)}
<rect x="22" y="20" width="136" height="16" fill="{a}" fill-opacity=".14"><animate attributeName="y" values="16;192;16" dur="5.5s" repeatCount="indefinite"/></rect>
<rect x="22" y="20" width="136" height="2.5" fill="{a}"><animate attributeName="y" values="24;200;24" dur="5.5s" repeatCount="indefinite"/></rect>
"""


def illo_sentinel(t, a, theme):
    rows = [("node_modules", "160;56;56;160", True), (".cargo/registry", "128;40;40;128", True),
            ("docker.vhdx", "140", False), ("pip cache", "100;24;24;100", True)]
    out = []
    for i, (label, widths, cleanable) in enumerate(rows):
        y = 22 + i * 44
        out.append(f'<text x="0" y="{y}" font-family="{MONO}" font-size="11" fill="{t["muted"]}">{e(label)}</text>')
        out.append(f'<rect x="0" y="{y + 7}" width="170" height="13" rx="6.5" fill="{t["line"]}"/>')
        if cleanable:
            out.append(f'<rect x="0" y="{y + 7}" width="160" height="13" rx="6.5" fill="{a}">'
                       f'<animate attributeName="width" values="{widths}" keyTimes="0;0.35;0.8;1" dur="7s" begin="{i * 0.3}s" repeatCount="indefinite"/></rect>')
        else:
            out.append(f'<rect x="0" y="{y + 7}" width="140" height="13" rx="6.5" fill="{t["faint"]}"/>')
            out.append(f'<g transform="translate(182 {y + 13})"><rect x="-5" y="-2" width="10" height="8" rx="1.5" fill="{t["muted"]}"/>'
                       f'<path d="M-3 -2 v-3 a3 3 0 0 1 6 0 v3" stroke="{t["muted"]}" stroke-width="1.6" fill="none"/></g>')
    out.append(f'<rect x="10" y="190" width="160" height="30" rx="9" fill="{a}" fill-opacity=".1" stroke="{a}" stroke-dasharray="4 4"/>')
    out.append(f'<text x="90" y="210" text-anchor="middle" font-family="{MONO}" font-size="11" fill="{a}">quarantine · 14 days ↺</text>')
    for i in range(3):
        out.append(f'<circle r="3.5" fill="{a}"><animateMotion dur="2.4s" begin="{i * 0.8}s" repeatCount="indefinite" '
                   f'path="M{150 - i * 40} {35 + i * 44} Q 175 150 {90 + (i - 1) * 25} 200"/>'
                   f'<animate attributeName="opacity" values="0;1;1;0" dur="2.4s" begin="{i * 0.8}s" repeatCount="indefinite"/></circle>')
    return "".join(out)


def illo_lexguard(t, a, theme):
    out = [f'<rect x="10" y="4" width="166" height="214" rx="9" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>',
           f'<text x="26" y="28" font-family="{SERIF}" font-size="12" fill="{t["ink"]}" font-weight="700">AGREEMENT</text>']
    widths = [132, 118, 136, 124, 130, 98, 128, 112]
    for i, w in enumerate(widths):
        y = 46 + i * 19
        out.append(f'<rect x="26" y="{y}" width="{w}" height="6" rx="3" fill="{t["muted"]}" fill-opacity=".3"/>')
    hy = 46 + 4 * 19
    out.append(f'<rect x="22" y="{hy - 6}" height="18" rx="4" fill="{a}" fill-opacity=".28" width="0">'
               f'<animate attributeName="width" values="0;138;138;0" keyTimes="0;0.25;0.85;1" dur="6s" repeatCount="indefinite"/></rect>')
    out.append(f'<g class="q"><text x="8" y="{hy + 14}" font-family="{SERIF}" font-size="30" fill="{a}">“</text>'
               f'<text x="160" y="{hy + 14}" font-family="{SERIF}" font-size="30" fill="{a}">”</text></g>')
    p1, w1 = pill(70, 186, "HIGH RISK", t["danger"], size=10, tracking=1)
    out.append(f'<g class="q2">{p1}</g>')
    out.append(f'<g class="q3"><circle cx="160" cy="16" r="11" fill="{a}"/><path d="M155 16 l3.5 3.5 l6.5 -7" stroke="{t["card"]}" stroke-width="2.3" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>')
    return "".join(out)


def illo_finguard(t, a, theme):
    out = [f'<text x="0" y="12" font-family="{MONO}" font-size="11" fill="{t["muted"]}">cash flow</text>']
    for i in range(4):
        y = 40 + i * 45
        out.append(f'<line x1="0" y1="{y}" x2="180" y2="{y}" stroke="{t["line"]}" stroke-dasharray="3 5"/>')
    for i, h in enumerate([34, 52, 28, 60, 44]):
        out.append(f'<rect x="{6 + i * 22}" y="{200 - h}" width="12" height="{h}" rx="3" fill="{t["muted"]}" fill-opacity=".18"/>')
    hist = "M0 150 L25 128 L50 140 L75 104 L100 116 L118 96"
    out.append(f'<path d="{hist}" stroke="{a}" stroke-width="3" fill="none" stroke-linecap="round" stroke-linejoin="round" '
               f'stroke-dasharray="200" stroke-dashoffset="200"><animate attributeName="stroke-dashoffset" values="200;0;0;200" '
               f'keyTimes="0;0.3;0.9;1" dur="7s" repeatCount="indefinite"/></path>')
    out.append(f'<path class="fc" d="M118 96 L180 42 L180 98 Z" fill="{a}" fill-opacity=".14"/>')
    out.append(f'<path class="fc" d="M118 96 L180 70" stroke="{a}" stroke-width="2.5" stroke-dasharray="5 5" stroke-linecap="round"/>')
    out.append(f'<text class="fc" x="180" y="122" text-anchor="end" font-family="{MONO}" font-size="10" fill="{a}">forecast →</text>')
    out.append(f'<circle r="5" fill="{a}" stroke="{t["card"]}" stroke-width="2"><animateMotion path="{hist}" dur="7s" '
               f'keyTimes="0;0.3;1" keyPoints="0;1;1" calcMode="linear" repeatCount="indefinite"/></circle>')
    p1, _ = pill(0, 206, "WHAT IF: CLOSE LOAN?", a, size=9.5, tracking=0.8, pad=8)
    out.append(f'<g class="fc">{p1}</g>')
    return "".join(out)


def illo_urbanflow(t, a, theme):
    W, H = 500, 250
    hx, vy = 250, 125  # centre of the junction
    blue, violet = acc("blue", theme), acc("violet", theme)
    out = [
        f'<rect x="0" y="{vy - 30}" width="{W}" height="60" fill="{t["road"]}"/>',
        f'<rect x="{hx - 30}" y="0" width="60" height="{H}" fill="{t["road"]}"/>',
        f'<line x1="0" y1="{vy}" x2="{W}" y2="{vy}" stroke="{t["faint"]}" stroke-dasharray="10 10" stroke-width="1.5"/>',
        f'<line x1="{hx}" y1="0" x2="{hx}" y2="{H}" stroke="{t["faint"]}" stroke-dasharray="10 10" stroke-width="1.5"/>',
        f'<rect x="{hx - 30}" y="{vy - 30}" width="60" height="60" fill="{t["road"]}"/>',
    ]
    # signals: horizontal green for the first half of the cycle, vertical for the second
    G, R = "#22c55e", "#ef4444"
    for (x, y, vals) in [(hx - 42, vy - 42, f"{G};{R}"), (hx + 42, vy + 42, f"{G};{R}"),
                         (hx + 42, vy - 42, f"{R};{G}"), (hx - 42, vy + 42, f"{R};{G}")]:
        out.append(f'<circle cx="{x}" cy="{y}" r="7" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
                   f'<circle cx="{x}" cy="{y}" r="4.5"><animate attributeName="fill" values="{vals}" keyTimes="0;0.5" '
                   f'calcMode="discrete" dur="8s" repeatCount="indefinite"/></circle>')
    # cars: wait at the stop line on red, clear the junction on green
    L = W + 40
    sh = (hx - 30 - 14 + 20) / L
    horiz = [(f"M-20 {vy + 14} H{W + 20}", a, 0), (f"M{W + 20} {vy - 14} H-20", blue, 0.25)]
    for path, col, off in horiz:
        out.append(f'<rect x="-12" y="-6" width="24" height="12" rx="3" fill="{col}"><animateMotion path="{path}" dur="8s" '
                   f'repeatCount="indefinite" calcMode="linear" keyTimes="0;0.31;0.31;0.62;1" '
                   f'keyPoints="{sh:.3f};1;0;{sh:.3f};{sh:.3f}" begin="{-off}s"/></rect>')
    Lv = H + 40
    sv = (vy - 30 - 14 + 20) / Lv
    vert = [(f"M{hx - 14} -20 V{H + 20}", violet), (f"M{hx + 14} {H + 20} V-20", t["muted"])]
    for path, col in vert:
        out.append(f'<rect x="-6" y="-12" width="12" height="24" rx="3" fill="{col}"><animateMotion path="{path}" dur="8s" '
                   f'repeatCount="indefinite" calcMode="linear" keyTimes="0;0.5;0.81;0.81;1" '
                   f'keyPoints="{sv:.3f};{sv:.3f};1;0;{sv:.3f}"/></rect>')
    p1, w1 = pill(W - 254, H - 32, "SAME RANDOM SEED FOR EVERY STRATEGY", t["ink"], size=9.5, tracking=0.8, pad=9, fill_opacity=0.08)
    out.append(p1)
    return f'<g clip-path="url(#ufclip)"><clipPath id="ufclip"><rect width="{W}" height="{H}" rx="14"/></clipPath>{"".join(out)}</g>'


CARD_STYLE = """
.mk { opacity: 0; animation: mk 5.5s ease-in-out infinite; }
@keyframes mk { 0% { opacity: 0; } 8%, 80% { opacity: 1; } 92%, 100% { opacity: 0; } }
.q { opacity: 0; animation: q 6s infinite; } .q2 { opacity: 0; animation: q 6s infinite .5s; } .q3 { opacity: 0; animation: q 6s infinite 1s; }
@keyframes q { 0%, 24% { opacity: 0; } 30%, 82% { opacity: 1; } 88%, 100% { opacity: 0; } }
.fc { opacity: 0; animation: fc 7s infinite; }
@keyframes fc { 0%, 28% { opacity: 0; } 36%, 88% { opacity: 1; } 95%, 100% { opacity: 0; } }
.glow { animation: glow 9s ease-in-out infinite alternate; }
@keyframes glow { to { transform: translate(-40px, 30px); } }
"""

PROJECTS = [
    dict(slug="arogyarakshak", accent="teal", tag="FINAL-YEAR PROJECT · TEAM LEAD", title="ArogyaRakshak",
         lines=["Helps Indian patients check hospital bills,", "insurance denials and medicine prices,",
                "and admits when it isn't sure."],
         chips=["1,000+ tests", "EN · HI · MR", "docs never stored"],
         stack="Python · FastAPI · PostgreSQL · Next.js · Expo", illo=illo_arogya),
    dict(slug="sentinel", accent="orange", tag="RUST · DESKTOP", title="Sentinel",
         lines=["Finds what's eating a developer's disk", "and gets the space back without ever",
                "deleting anything outright."],
         chips=["14-day undo", "no admin", "no network"],
         stack="Rust · Tauri · TypeScript · React · SQLite", illo=illo_sentinel),
    dict(slug="lexguard", accent="violet", tag="AI AGENT TOOL · MCP", title="LexGuard",
         lines=["Reads a contract from the signer's side", "and flags the clauses that bite, quoting",
                "every one word for word."],
         chips=["93.9% recall", "95.0% precision", "MCP server"],
         stack="Python · FastAPI · MCP · LLMs · React", illo=illo_lexguard),
    dict(slug="finguard", accent="green", tag="IN PROGRESS · FULL STACK", title="FinGuard AI",
         lines=["Import a bank statement, see where the", "money went, and test a decision",
                "before you make it."],
         chips=["665 tests", "5 Indian banks", "exact decimals"],
         stack="Java · Spring Boot · PostgreSQL · React · FastAPI", illo=illo_finguard),
]


def text_block(t, a, p, x0=30):
    out = []
    tag, _ = pill(x0, 30, p["tag"], a, size=11)
    out.append(tag)
    out.append(f'<text x="{x0}" y="104" font-family="{SANS}" font-size="32" font-weight="700" fill="{t["ink"]}" letter-spacing="-0.5">{e(p["title"])}</text>')
    for i, ln in enumerate(p["lines"]):
        out.append(f'<text x="{x0}" y="{140 + i * 23}" font-family="{SANS}" font-size="16" fill="{t["muted"]}">{e(ln)}</text>')
    cx = x0
    for c in p["chips"]:
        ch, w = pill(cx, 222, c, a, size=12, mono=False, tracking=0, pad=10)
        out.append(ch)
        cx += w + 8
    out.append(f'<text x="{x0}" y="{p.get("stack_y", 300)}" font-family="{MONO}" font-size="12.5" fill="{t["faint"]}">{e(p["stack"])}</text>')
    return "".join(out)


def card(theme, p):
    t = THEMES[theme]
    a = acc(p["accent"], theme)
    W, H = 600, 330
    body = f"""
<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath>
<filter id="bl" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="40"/></filter></defs>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="{t['card']}"/>
  <circle class="glow" cx="{W - 80}" cy="60" r="110" fill="{a}" opacity="{0.22 if theme == 'light' else 0.18}" filter="url(#bl)"/>
  <rect x="0" y="0" width="{W}" height="4" fill="{a}"/>
</g>
<rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="19.5" stroke="{t['line']}" stroke-width="1.5"/>
{text_block(t, a, p)}
<g transform="translate(390 56)">{p['illo'](t, a, theme)}</g>
"""
    return svg(W, H, body, CARD_STYLE)


def urbanflow(theme):
    t = THEMES[theme]
    a = acc("amber", theme)
    W, H = 1200, 310
    p = dict(tag="SAS R&D INTERNSHIP · EVALUATION PROJECT", title="UrbanFlow",
             lines=["A traffic lab that pits fixed-time signals, adaptive", "control, roundabouts and RL policies against each",
                    "other on identical random seeds: no lucky wins."],
             chips=["12-junction networks", "3,100+ tests", "bootstrap CIs"],
             stack="Python · FastAPI · Go · Kubernetes · Terraform · AWS", stack_y=284)
    body = f"""
<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="20"/></clipPath>
<filter id="bl" x="-80%" y="-80%" width="260%" height="260%"><feGaussianBlur stdDeviation="50"/></filter></defs>
<g clip-path="url(#c)">
  <rect width="{W}" height="{H}" fill="{t['card']}"/>
  <circle class="glow" cx="560" cy="40" r="140" fill="{a}" opacity="{0.2 if theme == 'light' else 0.16}" filter="url(#bl)"/>
  <rect x="0" y="0" width="{W}" height="4" fill="{a}"/>
</g>
<rect x="0.75" y="0.75" width="{W - 1.5}" height="{H - 1.5}" rx="19.5" stroke="{t['line']}" stroke-width="1.5"/>
{text_block(t, a, p)}
<g transform="translate(670 30)">{illo_urbanflow(t, a, theme)}</g>
"""
    return svg(W, H, body, CARD_STYLE)


# --------------------------------------------------------------------------- stack marquee

STACK = [
    [("Python", "blue"), ("Java", "orange"), ("TypeScript", "blue"), ("Rust", "orange"), ("SQL", "teal"),
     ("FastAPI", "teal"), ("Spring Boot", "green"), ("PostgreSQL", "blue"), ("Redis", "orange"), ("SQLite", "violet"),
     ("React", "blue"), ("Next.js", "violet"), ("Tauri", "amber")],
    [("PyTorch", "orange"), ("Hugging Face", "amber"), ("LangGraph", "teal"), ("RAG", "violet"), ("FAISS", "blue"),
     ("pgvector", "blue"), ("MCP", "violet"), ("DoWhy", "green"), ("Docker", "blue"), ("Kubernetes", "blue"),
     ("Terraform", "violet"), ("GitHub Actions", "teal"), ("AWS", "amber")],
]


def stack(theme):
    t = THEMES[theme]
    W, H = 1200, 132
    rows, widths = [], []
    for r, items in enumerate(STACK):
        x, pills = 0, []
        for name, col in items:
            w = len(name) * 8.1 + 44
            c = acc(col, theme)
            pills.append(f'<g transform="translate({x:.0f} 0)"><rect width="{w:.0f}" height="40" rx="20" fill="{t["card"]}" stroke="{t["line"]}" stroke-width="1.5"/>'
                         f'<circle cx="20" cy="20" r="5" fill="{c}"/>'
                         f'<text x="33" y="25.5" font-family="{SANS}" font-size="15" fill="{t["ink"]}">{e(name)}</text></g>')
            x += w + 12
        seq = "".join(pills)
        cls = "m0" if r == 0 else "m1"
        widths.append(x)
        rows.append(f'<g transform="translate(0 {14 + r * 58})"><g class="{cls}">'
                    f'{seq}<g transform="translate({x:.0f} 0)">{seq}</g></g></g>')
    style = f"""
    .m0 {{ animation: m0 38s linear infinite; }}
    .m1 {{ animation: m1 44s linear infinite; }}
    @keyframes m0 {{ from {{ transform: translateX(0); }} to {{ transform: translateX(-{widths[0]:.0f}px); }} }}
    @keyframes m1 {{ from {{ transform: translateX(-{widths[1]:.0f}px); }} to {{ transform: translateX(0); }} }}
    """
    body = f"""
<defs>
  <linearGradient id="g" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".08" stop-color="#fff"/>
  <stop offset=".92" stop-color="#fff"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
  <mask id="mk"><rect width="{W}" height="{H}" fill="url(#g)"/></mask>
</defs>
<g mask="url(#mk)">{''.join(rows)}</g>
"""
    return svg(W, H, body, style)


# --------------------------------------------------------------------------- footer

def footer(theme):
    t = THEMES[theme]
    W, H = 1200, 150
    blue, violet, teal = acc("blue", theme), acc("violet", theme), acc("teal", theme)

    def wave(amp, y, length=300):
        d = f"M0 {y}"
        for i in range(0, 2 * W + length, length):
            d += f" q {length / 4} {-amp} {length / 2} 0 t {length / 2} 0"
        return d + f" V{H} H0 Z"
    style = """
    .w1 { animation: w 14s linear infinite; } .w2 { animation: w 20s linear infinite reverse; } .w3 { animation: w 26s linear infinite; }
    @keyframes w { to { transform: translateX(-300px); } }
    """
    body = f"""
<defs><clipPath id="c"><rect width="{W}" height="{H}" rx="24"/></clipPath></defs>
<g clip-path="url(#c)">
  <path class="w1" d="{wave(18, 90)}" fill="{blue}" fill-opacity=".14"/>
  <path class="w2" d="{wave(14, 104)}" fill="{violet}" fill-opacity=".14"/>
  <path class="w3" d="{wave(10, 118)}" fill="{teal}" fill-opacity=".16"/>
</g>
<text x="{W / 2}" y="54" text-anchor="middle" font-family="{SERIF}" font-size="26" fill="{t['ink']}">If it can't show its evidence, it doesn't ship.</text>
<text x="{W / 2}" y="84" text-anchor="middle" font-family="{MONO}" font-size="13" fill="{t['muted']}">thanks for scrolling this far · viraj281105.github.io</text>
"""
    return svg(W, H, body, style)


def site_exports(outdir):
    """Light-theme illustrations without text blocks, for viraj281105.github.io."""
    outdir = Path(outdir)
    outdir.mkdir(parents=True, exist_ok=True)
    t = THEMES["light"]

    def view(x, y, w, h, body, style):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{x} {y} {w} {h}" fill="none" aria-hidden="true">'
                f'<style>{style}\n@media (prefers-reduced-motion: reduce) {{ * {{ animation: none !important; }} }}</style>'
                f'{body}</svg>\n')
    files = {
        "graph": view(690, 50, 470, 290, evidence_graph(t, "light"), GRAPH_STYLE),
        "urbanflow": view(0, 0, 500, 250, illo_urbanflow(t, acc("amber", "light"), "light"), CARD_STYLE),
    }
    for p in PROJECTS:
        files[p["slug"]] = view(-6, -6, 212, 240, p["illo"](t, acc(p["accent"], "light"), "light"), CARD_STYLE)
    for name, content in files.items():
        (outdir / f"{name}.svg").write_text(content, encoding="utf-8")
    print("wrote", len(files), "site illustrations to", outdir)


def main():
    import sys
    if len(sys.argv) > 2 and sys.argv[1] == "--site":
        site_exports(sys.argv[2])
        return
    OUT.mkdir(exist_ok=True)
    for theme in THEMES:
        files = {"hero": hero(theme), "now": now(theme), "stack": stack(theme), "footer": footer(theme),
                 "urbanflow": urbanflow(theme)}
        for p in PROJECTS:
            files[p["slug"]] = card(theme, p)
        for name, content in files.items():
            (OUT / f"{name}-{theme}.svg").write_text(content, encoding="utf-8")
    print("wrote", len(list(OUT.glob("*.svg"))), "files to", OUT)


if __name__ == "__main__":
    main()
