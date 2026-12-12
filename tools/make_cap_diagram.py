import subprocess

W = H = 1080
SP = "images"

BG1, BG2 = "#0B1020", "#111A33"
CARD = "#141C33"
TEXT = "#F1F5FF"
MUTED = "#93A3C2"
CYAN, GREEN, AMBER = "#22D3EE", "#4ADE80", "#FBBF24"

C = (540, 330)
A = (200, 780)
P = (880, 780)
R = 58


def mid(p, q):
    return ((p[0] + q[0]) / 2, (p[1] + q[1]) / 2)


def text(x, y, t, size=18, fill=TEXT, anchor="middle", weight="500"):
    return (f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="{size}" '
            f'font-weight="{weight}" fill="{fill}">{t}</text>')


def grad(id_, p, q, c1, c2):
    return (f'<linearGradient id="{id_}" gradientUnits="userSpaceOnUse" x1="{p[0]}" y1="{p[1]}" '
            f'x2="{q[0]}" y2="{q[1]}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>')


def badge(center, label, color, dim=False):
    x, y = center
    op = "0.55" if dim else "1"
    return (f'<rect x="{x-34}" y="{y-21}" width="68" height="42" rx="21" fill="{CARD}" stroke="{color}" '
            f'stroke-width="2.5" stroke-opacity="{op}"/>'
            f'<text x="{x}" y="{y+8}" text-anchor="middle" font-size="22" font-weight="700" fill="{color}" '
            f'fill-opacity="{op}">{label}</text>')


def node(center, letter, color, ring=False):
    x, y = center
    s = ""
    if ring:
        s += f'<circle cx="{x}" cy="{y}" r="{R+14}" fill="none" stroke="{color}" stroke-width="2" stroke-dasharray="3 7" stroke-opacity="0.8"/>'
    s += (f'<circle cx="{x}" cy="{y}" r="{R}" fill="{CARD}" stroke="{color}" stroke-width="3.5" filter="url(#glow)"/>'
          f'<text x="{x}" y="{y+19}" text-anchor="middle" font-size="56" font-weight="700" fill="{color}">{letter}</text>')
    return s


mCP, mAP, mCA = mid(C, P), mid(A, P), mid(C, A)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
<defs>
  <radialGradient id="bg" cx="50%" cy="40%" r="80%"><stop offset="0%" stop-color="{BG2}"/><stop offset="100%" stop-color="{BG1}"/></radialGradient>
  <pattern id="dots" width="36" height="36" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.3" fill="#FFFFFF" fill-opacity="0.05"/></pattern>
  <filter id="glow" filterUnits="userSpaceOnUse" x="0" y="0" width="{W}" height="{H}">
    <feGaussianBlur stdDeviation="3.5" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  {grad("g-cp", C, P, CYAN, AMBER)}
  {grad("g-ap", A, P, GREEN, AMBER)}
  {grad("g-ca", C, A, CYAN, GREEN)}
</defs>
<style>text {{ font-family: Inter, 'DejaVu Sans', sans-serif; }}</style>
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" fill="url(#dots)"/>
{text(W/2, 72, "CAP Theorem", 36, TEXT, weight="700")}
{text(W/2, 110, "Consistency · Availability · Partition tolerance: pick two", 19, MUTED)}

<!-- edges -->
<line x1="{C[0]}" y1="{C[1]}" x2="{A[0]}" y2="{A[1]}" stroke="url(#g-ca)" stroke-width="4" stroke-dasharray="4 12" stroke-linecap="round" stroke-opacity="0.45"/>
<line x1="{C[0]}" y1="{C[1]}" x2="{P[0]}" y2="{P[1]}" stroke="url(#g-cp)" stroke-width="5" stroke-linecap="round" filter="url(#glow)"/>
<line x1="{A[0]}" y1="{A[1]}" x2="{P[0]}" y2="{P[1]}" stroke="url(#g-ap)" stroke-width="5" stroke-linecap="round" filter="url(#glow)"/>

{node(C, "C", CYAN)}
{node(A, "A", GREEN)}
{node(P, "P", AMBER, ring=True)}

<!-- node labels -->
{text(C[0], 238, "Consistency", 26, CYAN, weight="700")}
{text(C[0], 262, "a read returns the latest write", 16, MUTED)}
{text(A[0], 878, "Availability", 26, GREEN, weight="700")}
{text(A[0], 902, "system keeps responding", 16, MUTED)}
{text(P[0], 878, "Partition tolerance", 26, AMBER, weight="700")}
{text(P[0], 902, "works despite network splits", 16, MUTED)}

<!-- edge badges and explanations -->
{badge(mCP, "CP", CYAN)}
{text(mCP[0]+62, mCP[1]-8, "Sacrifice availability", 19, TEXT, "start", "700")}
{text(mCP[0]+62, mCP[1]+16, "Reject or delay risky requests", 16, MUTED, "start")}
{text(mCP[0]+62, mCP[1]+38, "e.g. bank transactions", 16, CYAN, "start", "600")}

{badge(mAP, "AP", GREEN)}
{text(mAP[0], mAP[1]+56, "Sacrifice consistency", 19, TEXT, "middle", "700")}
{text(mAP[0], mAP[1]+80, "Serve users, even if data is stale", 16, MUTED)}
{text(mAP[0], mAP[1]+102, "e.g. a like counter", 16, GREEN, "middle", "600")}

{badge(mCA, "CA", MUTED, dim=True)}
{text(mCA[0]-62, mCA[1]-8, "Only without partitions", 17, MUTED, "end", "600")}
{text(mCA[0]-62, mCA[1]+16, "e.g. a single node", 16, MUTED, "end")}

<!-- footer -->
<rect x="190" y="962" width="700" height="52" rx="26" fill="{AMBER}" fill-opacity="0.10" stroke="{AMBER}" stroke-width="1.8"/>
{text(W/2, 995, "Partitions are inevitable, so the real choice is C or A.", 20, TEXT, weight="600")}
</svg>'''

path = f"{SP}/cap-theorem.svg"
open(path, "w").write(svg)
subprocess.run(["rsvg-convert", "-w", str(W), "-h", str(H), path, "-o", f"{SP}/cap-theorem.png"], check=True)
print("ok")
