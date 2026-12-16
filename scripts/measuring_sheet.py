"""Printable caliper sheet (PDF) for the sockets in reference/sockets.csv.

Two numbers per socket: widest outside diameter and overall length, which is
all socket_holder.py uses. One table per module and system, two tables side
by side. Use a PDF rather than a spreadsheet: Excel turns sizes like 5/16 into
dates.

    python scripts/measuring_sheet.py --modules S-38 D-38 B-38 SP-38 \\
        --title "3/8 in Sockets" --out "3-8 in Socket Measuring Sheet.pdf"

Needs reportlab (pip install reportlab).
"""
import argparse
import csv
from pathlib import Path

from reportlab.lib.colors import HexColor, black
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas

REPO = Path(__file__).resolve().parents[1]
W, H = letter
M = 40
GREY, LIGHT, ACCENT = HexColor("#555555"), HexColor("#eeeeee"), HexColor("#2e7d32")
ROW = 26
TABLE_W = 255
NAMES = {"S": "shallow", "D": "deep", "B": "bit", "SP": "spark plug"}


def groups(path, modules):
    rows = [r for r in csv.DictReader(open(path, newline="")) if r["module"] in modules]
    out = {}
    for r in rows:
        out.setdefault((r["module"], r["system"]), []).append(r["size"])
    return [(m, s, sizes) for (m, s), sizes in out.items()]


def header(c, title, first):
    y = H - M
    c.setFillColor(black); c.setFont("Helvetica-Bold", 18)
    c.drawString(M, y - 14, f"{title}: Measuring Sheet" + ("" if first else " (cont.)"))
    c.setFont("Helvetica", 10.5); c.setFillColor(GREY)
    c.drawString(M, y - 31, "FHHS ToolGrid. DEWALT DWMT72165 sockets only. Calipers in mm, to 0.1 mm.")
    if not first:
        return y - 50
    c.setFillColor(black)
    c.drawString(M, y - 52, "Date: ______________      Measured by: ______________________")
    c.setFont("Helvetica-Bold", 11.5); c.drawString(M, y - 80, "Two numbers per socket")
    c.setFont("Helvetica", 10.5)
    lines = ["Widest: outside diameter at the widest point, whichever end that is.",
             "Length: overall length, end to end (bit sockets: include the bit).",
             "Deep sockets are about twice as long as shallow ones. If a length",
             "doesn't fit the table it's on, check you have the right socket."]
    for i, l in enumerate(lines):
        c.drawString(M, y - 97 - i * 15, l)
    # small socket diagram
    dx, dy = W - M - 110, y - 170
    c.setStrokeColor(black); c.setLineWidth(1.3); c.setFillColor(LIGHT)
    p = c.beginPath()
    for pt in [(-22, 0), (22, 0), (22, 30), (28, 44), (28, 82), (-28, 82), (-28, 44), (-22, 30)]:
        (p.moveTo if pt == (-22, 0) else p.lineTo)(dx + pt[0], dy + pt[1])
    p.close(); c.drawPath(p, fill=1, stroke=1)
    c.setStrokeColor(ACCENT); c.setFillColor(ACCENT); c.setLineWidth(1)
    c.line(dx - 28, dy + 92, dx + 28, dy + 92); c.line(dx + 46, dy, dx + 46, dy + 82)
    c.setFont("Helvetica-Bold", 10); c.drawCentredString(dx, dy + 97, "Widest"); c.drawString(dx + 51, dy + 37, "Length")
    c.setFillColor(black)
    return y - 185


def table(c, x, top, title, sizes):
    cols = [("Size", 95), ("Widest", 80), ("Length", 80)]
    c.setFillColor(black); c.setFont("Helvetica-Bold", 12.5); c.drawString(x, top + 8, title)
    yy = top - ROW
    c.setFillColor(LIGHT); c.rect(x, yy, TABLE_W, ROW, fill=1, stroke=0); c.setFillColor(black)
    cx = x
    for name, w in cols:
        c.setFont("Helvetica-Bold", 10.5); c.drawCentredString(cx + w / 2, yy + 14, name)
        if name != "Size":
            c.setFont("Helvetica", 7.5); c.drawCentredString(cx + w / 2, yy + 4, "mm")
        cx += w
    for i, s in enumerate(sizes):
        c.setFont("Helvetica-Bold", 11.5); c.drawCentredString(x + 47.5, yy - (i + 1) * ROW + 9, s)
    bottom = yy - len(sizes) * ROW
    c.setStrokeColor(black); c.setLineWidth(0.8)
    for i in range(len(sizes) + 2):
        c.line(x, top - i * ROW, x + TABLE_W, top - i * ROW)
    cx = x
    for _, w in cols + [("", 0)]:
        c.line(cx, top, cx, bottom); cx += w


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--modules", nargs="+", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--csv", type=Path, default=REPO / "reference" / "sockets.csv")
    ap.add_argument("--out", type=Path, required=True)
    a = ap.parse_args()
    gs = groups(a.csv, a.modules)
    c = canvas.Canvas(str(a.out), pagesize=letter); c.setTitle(f"{a.title}: Measuring Sheet")
    y, pages = header(c, a.title, True), 1
    for i in range(0, len(gs), 2):
        band = gs[i:i + 2]
        need = max(len(g[2]) for g in band) * ROW + ROW + 40
        if y - need < M:
            c.showPage(); pages += 1; y = header(c, a.title, False)
        for j, (mod, system, sizes) in enumerate(band):
            kind = NAMES.get(mod.split("-")[0], "")
            title = f"{mod} {system}" + (f" {kind}" if kind and kind not in system else "") + f" ({len(sizes)})"
            table(c, M + j * (W - 2 * M - TABLE_W), y - 20, title, sizes)
        y -= need
    c.save()
    print(f"{a.out}: {len(gs)} tables, {pages} pages")


if __name__ == "__main__":
    main()
