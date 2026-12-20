"""Genera assets/activity-{light,dark}.svg (ingles) y assets/es/activity-{light,dark}.svg (espanol) con datos publicos de GitHub (sin token)."""
import json, re, html, os, math, urllib.request
from datetime import date

USER = "EnrMar17"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
H = {"User-Agent": "profile-activity", "Accept": "application/vnd.github+json"}
TOKEN = os.environ.get("GITHUB_TOKEN")


def get(url, extra=None):
    h = dict(H)
    h.update(extra or {})
    if TOKEN and url.startswith("https://api.github.com"):
        h["Authorization"] = f"Bearer {TOKEN}"
    return urllib.request.urlopen(urllib.request.Request(url, headers=h)).read().decode()


def api(path, extra=None):
    return json.loads(get("https://api.github.com" + path, extra))


# --- calendario publico ---
page = get(f"https://github.com/users/{USER}/contributions")
cells = re.findall(r'data-date="([\d-]+)" id="(contribution-day-component-\d+-\d+)" data-level="(\d)"', page)
counts = {}
for tid, txt in re.findall(r'for="(contribution-day-component-\d+-\d+)"[^>]*>([^<]*)</tool-tip>', page):
    m = re.match(r"(\d+) contribution", txt)
    counts[tid] = int(m.group(1)) if m else 0
days = sorted((date.fromisoformat(d), counts.get(i, 0), int(l)) for d, i, l in cells)
total = sum(c for _, c, _ in days)
active = sum(1 for _, c, _ in days if c)
today = date.today()
past = [x for x in days if x[0] <= today]
longest = run = 0
for d, c, _ in past:
    run = run + 1 if c else 0
    longest = max(longest, run)
cur = 0
for d, c, _ in reversed(past):
    if c:
        cur += 1
    elif d == today:
        continue
    else:
        break

# --- estadisticas ---
commits = api(f"/search/commits?q=author:{USER}&per_page=1", {"Accept": "application/vnd.github.cloak-preview"})["total_count"]
prs = api(f"/search/issues?q=author:{USER}+type:pr&per_page=1")["total_count"]
issues = api(f"/search/issues?q=author:{USER}+type:issue&per_page=1")["total_count"]
repos = api(f"/users/{USER}")["public_repos"]

# --- meses (ultimos 12) ---
MONTHS = {
    "en": ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"],
    "es": ["Ene", "Feb", "Mar", "Abr", "May", "Jun", "Jul", "Ago", "Sep", "Oct", "Nov", "Dic"],
}
months = []
y, m = today.year, today.month
for _ in range(12):
    months.append((y, m))
    m -= 1
    if m == 0:
        y, m = y - 1, 12
months.reverse()
mt = {k: 0 for k in months}
for d, c, _ in days:
    if (d.year, d.month) in mt:
        mt[(d.year, d.month)] += c

# --- lenguajes (repos propios + proyectos de equipo) ---
# Los notebooks pesan mucho en bytes (salidas e imágenes embebidas) y distorsionan el reparto.
EXCLUDED_LANGS = {"Jupyter Notebook"}
tot = {}
for r in ["TonyMed12/Adopciones-CAAM", "TonyMed12/ProjeXus", "TonyMed12/gestor-cfdi", f"{USER}/Kuni",
          f"{USER}/Hackapony", f"{USER}/Portfolio", f"{USER}/IA", f"{USER}/Formulario", f"{USER}/compiladoru2",
          f"{USER}/TopicosWeb_movil"]:
    try:
        for k, v in api(f"/repos/{r}/languages").items():
            if k in EXCLUDED_LANGS:
                continue
            tot[k] = tot.get(k, 0) + v
    except Exception:
        pass
top = sorted(tot.items(), key=lambda x: -x[1])
S = sum(tot.values())
langs = [(k, 100 * v / S) for k, v in top[:5]]
langs.append((None, 100 - sum(p for _, p in langs)))  # None = "Other" / "Otros"

T = {
    "light": dict(bg="#f8f5ff", panel="#ffffff", fg="#241a3b", dim="#6b5f86", acc="#7c3aed", line="#ddd1f5",
                  heat=["#ebe4fb", "#d6bcfa", "#b794f4", "#8b5cf6", "#6d28d9"],
                  lc=["#6d28d9", "#8b5cf6", "#b794f4", "#d6bcfa", "#e9d8fd", "#cfc5ea"]),
    "dark": dict(bg="#171221", panel="#1f1830", fg="#efe9fb", dim="#a498bf", acc="#a78bfa", line="#3a2e57",
                 heat=["#2a2140", "#4c3a86", "#6d4fc4", "#8b6fe8", "#c4b5fd"],
                 lc=["#a78bfa", "#8b6fe8", "#6d4fc4", "#c4b5fd", "#4c3a86", "#3a2e57"]),
}
F = 'font-family="Segoe UI, system-ui, -apple-system, Helvetica, Arial, sans-serif"'
M = 'font-family="ui-monospace, Cascadia Code, Consolas, Menlo, monospace"'
e = html.escape

# Textos de la grafica: assets/activity-*.svg (ingles) y assets/es/activity-*.svg (espanol)
TXT = {
    "en": dict(title="GitHub activity", aria="GitHub activity: {n} contributions in the last year",
               last12="LAST 12 MONTHS", contribs="{n} contributions",
               sub="{a} active days · longest streak {l} days · current streak {c}",
               repos="REPOSITORIES", monthly="MONTHLY ACTIVITY", langs="LANGUAGES", langs_lc="languages",
               other="Other", calendar="CONTRIBUTION CALENDAR"),
    "es": dict(title="Actividad en GitHub", aria="Actividad en GitHub: {n} contribuciones en el último año",
               last12="ÚLTIMOS 12 MESES", contribs="{n} contribuciones",
               sub="{a} días activos · racha más larga {l} días · racha actual {c}",
               repos="REPOSITORIOS", monthly="ACTIVIDAD MENSUAL", langs="LENGUAJES", langs_lc="lenguajes",
               other="Otros", calendar="CALENDARIO DE CONTRIBUCIONES"),
}


def render(c, lang):
    t = TXT[lang]
    MES = MONTHS[lang]
    W, Hh = 1100, 660
    o = [f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {Hh}" width="100%" role="img" '
         f'aria-label="{t["aria"].format(n=total)}"><title>{t["title"]}</title>',
         f'<rect x="1" y="1" width="{W-2}" height="{Hh-2}" rx="20" fill="{c["bg"]}" stroke="{c["line"]}" stroke-width="2"/>']

    def panel(x, y, w, h, label):
        o.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{c["panel"]}" stroke="{c["line"]}"/>')
        o.append(f'<text x="{x+22}" y="{y+30}" {M} font-size="12" font-weight="700" letter-spacing="1.6" fill="{c["acc"]}">{label}</text>')

    o.append(f'<text x="40" y="48" {M} font-size="12" font-weight="700" letter-spacing="1.6" fill="{c["acc"]}">{t["last12"]}</text>')
    o.append(f'<text x="40" y="100" {F} font-size="48" font-weight="800" fill="{c["fg"]}">{t["contribs"].format(n=total)}</text>')
    o.append(f'<text x="40" y="128" {F} font-size="16" fill="{c["dim"]}">{t["sub"].format(a=active, l=longest, c=cur)}</text>')
    tiles = [(str(commits), "COMMITS"), (str(prs), "PULL REQUESTS"), (str(issues), "ISSUES"), (str(repos), t["repos"])]
    tw = (W - 56 - 48) / 4
    for i, (v, l) in enumerate(tiles):
        x = 28 + i * (tw + 16)
        o.append(f'<rect x="{x}" y="150" width="{tw}" height="72" rx="14" fill="{c["panel"]}" stroke="{c["line"]}"/>')
        o.append(f'<text x="{x+22}" y="199" {F} font-size="36" font-weight="800" fill="{c["acc"]}">{v}</text>')
        o.append(f'<text x="{x+tw-20}" y="196" text-anchor="end" {M} font-size="11" letter-spacing="1.4" fill="{c["dim"]}">{l}</text>')

    panel(28, 240, 650, 210, t["monthly"])
    mx = max(max(mt.values()), 1)
    for i, k in enumerate(months):
        v = mt[k]
        bh = max(4, 110 * v / mx)
        x = 56 + i * 50
        col = c["heat"][4] if v == mx else c["heat"][2]
        o.append(f'<rect x="{x}" y="{398-bh:.1f}" width="32" height="{bh:.1f}" rx="6" fill="{col}"/>')
        o.append(f'<text x="{x+16}" y="{392-bh:.1f}" text-anchor="middle" {M} font-size="12" fill="{c["dim"]}">{v}</text>')
        o.append(f'<text x="{x+16}" y="426" text-anchor="middle" {M} font-size="12" fill="{c["dim"]}">{MES[k[1]-1]}</text>')

    panel(694, 240, 378, 210, t["langs"])
    cx, cy, r = 780, 357, 52
    circ = 2 * math.pi * r
    off = 0
    o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{c["line"]}" stroke-width="22" opacity=".3"/>')
    for (n, p), col in zip(langs, c["lc"]):
        ln = circ * p / 100
        o.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="22" '
                 f'stroke-dasharray="{max(ln-1.5, 0.1):.2f} {circ-ln+1.5:.2f}" stroke-dashoffset="{-off:.2f}" transform="rotate(-90 {cx} {cy})"/>')
        off += ln
    o.append(f'<text x="{cx}" y="{cy+6}" text-anchor="middle" {F} font-size="22" font-weight="800" fill="{c["fg"]}">{len(tot)}</text>')
    o.append(f'<text x="{cx}" y="{cy+22}" text-anchor="middle" {F} font-size="11" fill="{c["dim"]}">{t["langs_lc"]}</text>')
    for i, ((n, p), col) in enumerate(zip(langs, c["lc"])):
        y = 300 + i * 25
        o.append(f'<circle cx="868" cy="{y-4}" r="5" fill="{col}"/><text x="882" y="{y}" {F} font-size="13" fill="{c["fg"]}">{e(n or t["other"])}</text>'
                 f'<text x="1052" y="{y}" text-anchor="end" {M} font-size="12" fill="{c["dim"]}">{p:.0f}%</text>')

    panel(28, 466, 1044, 176, t["calendar"])
    first = days[0][0]
    step = 18.2
    for d, cnt, lvl in days:
        wk = (d - first).days // 7
        dow = (d.weekday() + 1) % 7
        x = 50 + wk * step
        y = 494 + dow * 17
        o.append(f'<rect x="{x:.1f}" y="{y}" width="14" height="14" rx="3" fill="{c["heat"][lvl]}"/>')
    o.append('</svg>')
    return "".join(o)


for lang, folder in (("en", "assets"), ("es", os.path.join("assets", "es"))):
    os.makedirs(os.path.join(ROOT, folder), exist_ok=True)
    for k, c in T.items():
        with open(os.path.join(ROOT, folder, f"activity-{k}.svg"), "w", encoding="utf-8") as f:
            f.write(render(c, lang))
print(total, active, longest, cur, commits, prs, issues, repos, [(k, round(p, 1)) for k, p in langs])
