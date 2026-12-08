"""Figure 3 draft: two proofs that there are infinitely many primes.

Two annotated routes (spine + steps) rather than box-and-arrow: the left
route has three widely spaced steps, the right five closely spaced ones,
and both end in the same conclusion band.

Canvas is laid out in millimetres (A4 text width = 160 mm).
Outputs: 300 dpi PNG, SVG (editable in Illustrator/Inkscape/Word) and PDF.
"""
import os
os.environ.setdefault("MPLCONFIGDIR", "/tmp/mplcache")

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Circle

plt.rcParams.update({
    "font.family": "Times New Roman",
    "mathtext.fontset": "custom",
    "mathtext.rm": "Times New Roman",
    "mathtext.it": "Times New Roman:italic",
    "mathtext.bf": "Times New Roman:bold",
    "svg.fonttype": "path",     # text stays where it is put
    "pdf.fonttype": 42,
})

W, H = 160.0, 112.0
fig = plt.figure(figsize=(W / 25.4, H / 25.4))
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W)
ax.set_ylim(0, H)
ax.set_aspect("equal")
ax.axis("off")

INK, RULE, BAND, ACCENT = "#111111", "#8A8A8A", "#E9E9E9", "#C46A1B"
LX, RX, BW = 8.0, 84.0, 68.0
LC, RC = LX + BW / 2, RX + BW / 2

# ------------------------------------------------------------------ header
ax.text(80, 106, "Are there infinitely many primes?",
        ha="center", va="center", fontsize=9.5, style="italic", color=INK)
ax.plot([LX, RX + BW], [102, 102], lw=0.6, color=RULE)
ax.text(LC, 98, "Euclid", ha="center", va="center", fontsize=9.5, color=INK)
ax.text(RC, 98, "Euler, 1744", ha="center", va="center", fontsize=9.5, color=INK)

TOP, BOT, LINE = 93.0, 10.0, 3.95

# (lines, text, key step?) -- every string is a claim already in the essay
left = [
    (2, "Assume $p_1, p_2, \\ldots, p_n$ is a\ncomplete list of the primes", False),
    (3, "$N = p_1p_2\\cdots p_n + 1$.\nNo prime on the list divides $N$.\n($N$ itself need not be prime.)", True),
    (2, "$N$ has a prime factor not on the list,\nso the list was not complete", False),
]
right = [
    (1, "Start from $1 + 1/2 + 1/3 + \\cdots$", False),
    (2, "Every positive integer has a unique\nprime factorisation", False),
    (2, "For each prime $p$:\n$1 + 1/p + 1/p^2 + \\cdots = p/(p-1)$", False),
    (2, "The product over all primes equals\n$1 + 1/2 + 1/3 + \\cdots$", True),
    (2, "Finitely many primes give a finite\nproduct, but the series diverges", False),
]

def route(items, spine_x, text_x, label):
    heights = [n * LINE for n, _, _ in items]
    gap = (TOP - BOT - sum(heights)) / len(items)
    ys, y = [], TOP
    for h, (n, t, key) in zip(heights, items):
        yc = y - h / 2
        ys.append(yc)
        ax.text(text_x, yc, t, ha="left", va="center", fontsize=8.0,
                color=INK, linespacing=1.4)
        ax.add_patch(Circle((spine_x, yc), 1.15,
                            facecolor=(ACCENT if key else "white"),
                            edgecolor=(ACCENT if key else INK),
                            linewidth=0.8, zorder=3))
        y = yc - h / 2 - gap
    ax.plot([spine_x, spine_x], [ys[0], BOT], lw=0.8, color=INK,
            zorder=1, solid_capstyle="butt")
    ax.annotate("", xy=(spine_x, BOT), xytext=(spine_x, BOT + 4),
                arrowprops=dict(arrowstyle="-|>", lw=0.8, color=INK,
                                shrinkA=0, shrinkB=0, mutation_scale=6))
    print(f"{label}: step gap {gap:.2f} mm")

route(left, LX + 2.0, LX + 7.5, "Euclid")
route(right, RX + 2.0, RX + 7.5, "Euler")

# ------------------------------------------------------------ conclusion
ax.add_patch(Rectangle((LX, BOT - 7), RX + BW - LX, 7, facecolor=BAND,
                       edgecolor=INK, linewidth=0.75, zorder=2))
ax.text((LX + RX + BW) / 2, BOT - 3.5, "There are infinitely many primes.",
        ha="center", va="center", fontsize=8.5, fontweight="bold",
        color=INK, zorder=3)

for ext in ("png", "svg", "pdf"):
    fig.savefig(f"euclid_euler_final.{ext}", dpi=300 if ext == "png" else None,
                facecolor="white")
print("done")
