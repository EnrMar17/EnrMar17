"""Genera el banner y la tarjeta de fiestas en ingles (assets/) y espanol (assets/es/), tema claro y oscuro.

Uso: python scripts/gen_cards.py
"""
import html
import math
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = 'font-family="Segoe UI, system-ui, -apple-system, Helvetica, Arial, sans-serif"'
M = 'font-family="ui-monospace, Cascadia Code, Consolas, Menlo, monospace"'
e = html.escape

THEMES = {
    "dark": dict(
        bg1="#1d1530", bg2="#120d1c", line="#3a2e57", fg="#efe9fb", dim="#a498bf", acc="#a78bfa", acc2="#6d4fc4",
        glow1="#7c3aed", glow2="#db2777", win="#0f0b18", bar="#1c1530",
        kw="#f0abfc", prop="#c4b5fd", str="#86efac", punct="#a498bf",
        sky1="#1b1233", sky2="#0e0a18", snow="#ffffff", hill="#241a3b", hill2="#2d2248", tree="#3b2f5c", tree2="#4c3d75",
    ),
    "light": dict(
        bg1="#ffffff", bg2="#f3edff", line="#ddd1f5", fg="#241a3b", dim="#6b5f86", acc="#7c3aed", acc2="#c4b5fd",
        glow1="#c4b5fd", glow2="#fbcfe8", win="#1d1530", bar="#2a2140",
        kw="#f0abfc", prop="#c4b5fd", str="#86efac", punct="#a498bf",
        sky1="#f6f1ff", sky2="#e9defe", snow="#a78bfa", hill="#ffffff", hill2="#f1eafe", tree="#7c3aed", tree2="#9d6cf5",
    ),
}

TXT = {
    "en": dict(
        aria="Enrique Martínez, full stack developer. Computer Systems Engineering student, TecNM Morelia. "
             "Specialization in Software Development Technologies. Open to internship opportunities.",
        role="Full stack developer",
        school="Computer Systems Engineering student · TecNM Morelia",
        spec="Specialization in Software Development Technologies",
        status="Open to internship opportunities",
        code_role="full stack",
        code_status="open to internships",
        h_aria="Happy holidays and a great 2027! Thanks for stopping by.",
        h_eyebrow="SEASON'S GREETINGS · 2026",
        h_title="Happy holidays &amp; a great 2027",
        h_sub="Thanks for stopping by. See you next year with new projects.",
    ),
    "es": dict(
        aria="Enrique Martínez, desarrollador full stack. Estudiante de Ingeniería en Sistemas Computacionales, TecNM Morelia. "
             "Especialidad en Tecnologías de Desarrollo de Software. Buscando residencia profesional.",
        role="Desarrollador full stack",
        school="Estudiante de Ing. en Sistemas Computacionales · TecNM Morelia",
        spec="Especialidad en Tecnologías de Desarrollo de Software",
        status="Buscando residencia profesional",
        code_role="full stack",
        code_status="buscando residencia",
        h_aria="¡Felices fiestas y un gran 2027! Gracias por pasar por aquí.",
        h_eyebrow="FELICES FIESTAS · 2026",
        h_title="Felices fiestas y un gran 2027",
        h_sub="Gracias por pasar por aquí. Nos vemos el próximo año con nuevos proyectos.",
    ),
}

REDUCED = "@media (prefers-reduced-motion: reduce){*{animation:none!important}}"


def banner(c, t):
    W, H = 900, 260
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="{e(t["aria"])}">',
        f'<title>{e(t["aria"])}</title>',
        "<defs>",
        f'<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{c["bg1"]}"/><stop offset="1" stop-color="{c["bg2"]}"/></linearGradient>',
        f'<linearGradient id="name" x1="0" x2="1"><stop offset="0" stop-color="{c["fg"]}"/><stop offset="1" stop-color="{c["acc"]}"/></linearGradient>',
        '<filter id="blur" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="40"/></filter>',
        '<filter id="shadow" x="-20%" y="-20%" width="140%" height="150%"><feDropShadow dx="0" dy="10" stdDeviation="12" flood-color="#000" flood-opacity=".28"/></filter>',
        f'<clipPath id="clip"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18"/></clipPath>',
        "</defs>",
        "<style>"
        "@keyframes pulse{0%,100%{opacity:.55}50%{opacity:.9}}"
        "@keyframes ping{0%{r:5;opacity:.7}80%,100%{r:13;opacity:0}}"
        "@keyframes type{from{opacity:0;transform:translateX(-6px)}to{opacity:1;transform:none}}"
        "@keyframes blink{0%,49%{opacity:1}50%,100%{opacity:0}}"
        ".g1{animation:pulse 7s ease-in-out infinite}.g2{animation:pulse 9s ease-in-out infinite 2s}"
        ".ping{animation:ping 2.2s cubic-bezier(0,0,.2,1) infinite}"
        ".ln{opacity:0;animation:type .45s ease-out forwards}"
        ".cur{animation:blink 1.1s step-end infinite}"
        f"{REDUCED}.ln{{opacity:1}}"
        "</style>",
        f'<g clip-path="url(#clip)"><rect width="{W}" height="{H}" fill="url(#bg)"/>',
        f'<circle class="g1" cx="820" cy="30" r="120" fill="{c["glow1"]}" filter="url(#blur)" opacity=".55"/>',
        f'<circle class="g2" cx="560" cy="250" r="90" fill="{c["glow2"]}" filter="url(#blur)" opacity=".35"/>',
    ]
    # cuadricula de puntos sutil
    for gx in range(24, W, 28):
        for gy in range(22, H, 28):
            o.append(f'<circle cx="{gx}" cy="{gy}" r="1" fill="{c["line"]}" opacity=".55"/>')
    o.append("</g>")
    o.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="none" stroke="{c["line"]}" stroke-width="2"/>')

    # texto principal
    o += [
        f'<text x="48" y="84" {F} font-size="52" font-weight="800" fill="url(#name)">Enrique Martínez</text>',
        f'<rect x="50" y="100" width="64" height="6" rx="3" fill="{c["acc"]}"/>',
        f'<rect x="120" y="100" width="14" height="6" rx="3" fill="{c["acc"]}" opacity=".45"/>',
        f'<text x="48" y="140" {F} font-size="26" font-weight="700" fill="{c["acc"]}">{t["role"]}</text>',
        f'<text x="48" y="170" {F} font-size="17" fill="{c["fg"]}">{e(t["school"])}</text>',
        f'<text x="48" y="195" {F} font-size="15" fill="{c["dim"]}">{e(t["spec"])}</text>',
    ]
    pill_w = 40 + len(t["status"]) * 7.6
    o += [
        f'<rect x="48" y="210" width="{pill_w:.0f}" height="30" rx="15" fill="{c["bg1"]}" fill-opacity=".6" stroke="{c["line"]}" stroke-width="1.5"/>',
        '<circle class="ping" cx="66" cy="225" r="5" fill="#34d399"/>',
        '<circle cx="66" cy="225" r="5" fill="#34d399"/>',
        f'<text x="79" y="230" {F} font-size="14" font-weight="600" fill="{c["fg"]}">{e(t["status"])}</text>',
    ]

    # ventana de codigo
    x0, y0, w, h = 566, 38, 304, 184
    o += [
        f'<g filter="url(#shadow)"><rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="12" fill="{c["win"]}" stroke="{c["line"]}"/></g>',
        f'<path d="M{x0} {y0+12} a12 12 0 0 1 12 -12 h{w-24} a12 12 0 0 1 12 12 v16 h-{w} z" fill="{c["bar"]}"/>',
        f'<circle cx="{x0+18}" cy="{y0+14}" r="4.5" fill="#f87171"/>',
        f'<circle cx="{x0+34}" cy="{y0+14}" r="4.5" fill="#fbbf24"/>',
        f'<circle cx="{x0+50}" cy="{y0+14}" r="4.5" fill="#34d399"/>',
        f'<text x="{x0+w/2}" y="{y0+18}" text-anchor="middle" {M} font-size="11" fill="{c["punct"]}">enrique.ts</text>',
    ]
    K, P, S, D = c["kw"], c["prop"], c["str"], c["punct"]

    def tok(s, col):
        return f'<tspan fill="{col}">{e(s)}</tspan>'

    lines = [
        tok("const ", K) + tok("enrique", P) + tok(" = {", D),
        "  " + tok("role", P) + tok(": ", D) + tok(f'"{t["code_role"]}"', S) + tok(",", D),
        "  " + tok("stack", P) + tok(": [", D) + tok('"Next.js"', S) + tok(", ", D) + tok('"React"', S) + tok(", ", D) + tok('"TS"', S) + tok("],", D),
        "  " + tok("data", P) + tok(": [", D) + tok('"Supabase"', S) + tok(", ", D) + tok('"SQL"', S) + tok("],", D),
        "  " + tok("status", P) + tok(": ", D) + tok(f'"{t["code_status"]}"', S) + tok(",", D),
        tok("};", D),
    ]
    for i, ln in enumerate(lines):
        y = y0 + 54 + i * 22
        o.append(
            f'<text class="ln" style="animation-delay:{0.3 + i * 0.35:.2f}s" x="{x0+18}" y="{y}" {M} font-size="12.5" '
            f'xml:space="preserve" fill="{D}">{ln}</text>'
        )
    cy = y0 + 54 + (len(lines) - 1) * 22
    o.append(f'<rect class="cur" x="{x0+36}" y="{cy-11}" width="7" height="14" fill="{c["acc"]}"/>')
    o.append("</svg>")
    return "".join(o)


def holidays(c, t):
    W, H = 900, 250
    rnd = random.Random(2026)
    o = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="100%" role="img" aria-label="{e(t["h_aria"])}">',
        f'<title>{e(t["h_aria"])}</title>',
        "<defs>",
        f'<linearGradient id="sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c["sky1"]}"/><stop offset="1" stop-color="{c["sky2"]}"/></linearGradient>',
        f'<linearGradient id="title" x1="0" x2="1"><stop offset="0" stop-color="{c["acc"]}"/><stop offset=".5" stop-color="{c["fg"]}"/><stop offset="1" stop-color="{c["acc"]}"/></linearGradient>',
        '<filter id="glow" x="-100%" y="-100%" width="300%" height="300%"><feGaussianBlur stdDeviation="3.5"/></filter>',
        f'<clipPath id="clip"><rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18"/></clipPath>',
        "</defs>",
        "<style>"
        "@keyframes fall{from{transform:translate(0,-20px)}to{transform:translate(var(--dx),270px)}}"
        "@keyframes tw{0%,100%{opacity:1}50%{opacity:.25}}"
        "@keyframes star{0%,100%{transform:scale(1);opacity:1}50%{transform:scale(.8);opacity:.7}}"
        ".f{animation:fall linear infinite}"
        ".b{animation:tw 1.8s ease-in-out infinite}"
        ".st{transform-box:fill-box;transform-origin:center;animation:star 2.4s ease-in-out infinite}"
        f"{REDUCED}"
        "</style>",
        f'<g clip-path="url(#clip)"><rect width="{W}" height="{H}" fill="url(#sky)"/>',
    ]

    # estrellas de fondo
    for _ in range(26):
        x, y = rnd.uniform(20, W - 20), rnd.uniform(40, 140)
        o.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rnd.uniform(.6, 1.4):.1f}" fill="{c["snow"]}" opacity="{rnd.uniform(.25, .6):.2f}"/>')

    # colinas nevadas
    o.append(f'<path d="M0 205 C150 178 270 198 420 188 C580 176 720 200 900 182 V250 H0 Z" fill="{c["hill2"]}"/>')
    o.append(f'<path d="M0 222 C170 204 330 226 480 214 C640 202 760 222 900 208 V250 H0 Z" fill="{c["hill"]}"/>')

    # pinos
    def pine(x, base, s, star=False):
        g = []
        for k, (yy, ww) in enumerate([(0, 34), (-22, 27), (-42, 20)]):
            col = c["tree"] if k % 2 == 0 else c["tree2"]
            g.append(f'<path d="M{x - ww*s:.1f} {base + yy*s:.1f} L{x:.1f} {base + (yy - 34)*s:.1f} L{x + ww*s:.1f} {base + yy*s:.1f} Z" fill="{col}"/>')
        g.append(f'<rect x="{x - 4*s:.1f}" y="{base:.1f}" width="{8*s:.1f}" height="{10*s:.1f}" fill="{c["tree"]}"/>')
        if star:
            sy = base - 80 * s
            pts = " ".join(
                f"{x + (9 if i % 2 == 0 else 4) * s * math.sin(i * math.pi / 5):.1f},{sy - (9 if i % 2 == 0 else 4) * s * math.cos(i * math.pi / 5):.1f}"
                for i in range(10)
            )
            g.append(f'<polygon class="st" points="{pts}" fill="#fbbf24"/>')
            for i, (ox, oy) in enumerate([(-12, -14), (10, -30), (-6, -46), (14, -6)]):
                col = ["#f472b6", "#60a5fa", "#fbbf24", "#34d399"][i]
                g.append(f'<circle class="b" style="animation-delay:{i*0.45:.2f}s" cx="{x + ox*s:.1f}" cy="{base + oy*s:.1f}" r="{2.6*s:.1f}" fill="{col}"/>')
        return "".join(g)

    o.append(pine(80, 206, 1.25, star=True))
    o.append(pine(140, 214, 0.8))
    o.append(pine(820, 200, 1.25, star=True))
    o.append(pine(760, 212, 0.8))

    # guirnalda con focos
    p0, p1, p2 = (10, 10), (225, 72), (450, 18)
    p3, p4 = (675, 72), (890, 10)
    o.append(
        f'<path d="M{p0[0]} {p0[1]} Q{p1[0]} {p1[1]} {p2[0]} {p2[1]} Q{p3[0]} {p3[1]} {p4[0]} {p4[1]}" '
        f'fill="none" stroke="{c["dim"]}" stroke-width="1.5" opacity=".7"/>'
    )
    colors = ["#f472b6", "#a78bfa", "#fbbf24", "#34d399", "#60a5fa"]

    def q(a, b, cc, tt):
        return ((1 - tt) ** 2 * a[0] + 2 * (1 - tt) * tt * b[0] + tt ** 2 * cc[0],
                (1 - tt) ** 2 * a[1] + 2 * (1 - tt) * tt * b[1] + tt ** 2 * cc[1])

    n = 0
    for a, b, cc in [(p0, p1, p2), (p2, p3, p4)]:
        for i in range(1, 10):
            x, y = q(a, b, cc, i / 10)
            col = colors[n % len(colors)]
            d = (n * 0.37) % 1.8
            o.append(f'<rect x="{x-2.5:.1f}" y="{y-1:.1f}" width="5" height="4" rx="1" fill="{c["dim"]}"/>')
            o.append(f'<ellipse class="b" style="animation-delay:{d:.2f}s" cx="{x:.1f}" cy="{y+8:.1f}" rx="6" ry="8" fill="{col}" filter="url(#glow)" opacity=".8"/>')
            o.append(f'<ellipse class="b" style="animation-delay:{d:.2f}s" cx="{x:.1f}" cy="{y+8:.1f}" rx="4" ry="6" fill="{col}"/>')
            n += 1

    # texto
    o += [
        f'<text x="450" y="104" text-anchor="middle" {M} font-size="13" font-weight="700" letter-spacing="4" fill="{c["acc"]}">✦ {e(t["h_eyebrow"])} ✦</text>',
        f'<text x="450" y="148" text-anchor="middle" {F} font-size="38" font-weight="800" fill="url(#title)">{t["h_title"]}</text>',
        f'<text x="450" y="178" text-anchor="middle" {F} font-size="16" fill="{c["dim"]}">{e(t["h_sub"])}</text>',
    ]

    # nieve (encima de todo)
    for _ in range(55):
        x = rnd.uniform(0, W)
        r = rnd.uniform(1, 3)
        dur = rnd.uniform(7, 15)
        delay = -rnd.uniform(0, dur)
        dx = rnd.uniform(-30, 30)
        op = rnd.uniform(.45, .95)
        o.append(
            f'<circle class="f" style="--dx:{dx:.0f}px;animation-duration:{dur:.1f}s;animation-delay:{delay:.1f}s" '
            f'cx="{x:.0f}" cy="0" r="{r:.1f}" fill="{c["snow"]}" opacity="{op:.2f}"/>'
        )
    o.append("</g>")
    o.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="18" fill="none" stroke="{c["line"]}" stroke-width="2"/>')
    o.append("</svg>")
    return "".join(o)


for lang, folder in (("en", "assets"), ("es", os.path.join("assets", "es"))):
    os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
    for k, c in THEMES.items():
        for name, fn in (("banner", banner), ("holidays", holidays)):
            with open(os.path.join(ROOT, folder, f"{name}-{k}.svg"), "w", encoding="utf-8") as f:
                f.write(fn(c, TXT[lang]))
print("ok")
