"""Shared style and output helpers for the paper's data figures (Figs. 2-4).

Design (paper/design/figures-plan.md section 4): one colour scheme for all three figures,
blue = correct or caught, orange = silently wrong or missed, grey = withheld or loud. Identity never rests
on colour alone: Figs. 2 and 4 use glyph shape, Fig. 3 fixed segment order plus a hatch on "missed".
Blue and orange are the dataviz reference palette's slots 1-2 (validate_palette.js: all checks pass on white).

Every figure is drawn at the full text width (6.5 in) with a fixed layout (no bbox 'tight'), so the writer
includes it at width=\\linewidth and it prints at its native size: 8 pt base text, nothing below 7 pt.

Output contract (write_or_check):
  figures/<name>.pdf         vector, text as text, no creation date. Text is typeset by LaTeX (text.usetex with
                             lmodern, T1), so the embedded fonts are the paper's own Type 1 Latin Modern fonts and
                             \\textsc{fiks} / arm names look exactly as in the text. Needs latex on PATH.
  figures/<name>.data.json   figure, generator, run, inputs (path + sha256 of every log read), values
--check recomputes values and input hashes, compares them with the committed sidecar and fails (exit 1) on any
difference or a missing PDF. PDF bytes are not compared (font embedding differs between machines).
"""
import difflib
import hashlib
import json
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
PAPER = os.path.join(ROOT, 'paper')
FIG_DIR = os.path.join(PAPER, 'figures')
GEN_DIR = os.path.join(PAPER, 'generated')
sys.path.insert(0, os.path.join(PAPER, 'scripts'))
sys.path.insert(0, os.path.join(PAPER, 'scripts', 'exp'))

import matplotlib  # noqa: E402

matplotlib.use('pdf')
import matplotlib.pyplot as plt  # noqa: E402

WIDTH = 6.5  # inches, full text width of the one-column paper

BLUE = '#2a78d6'    # correct / caught
ORANGE = '#eb6834'  # silently wrong / missed
INK = '#0b0b0b'     # primary text
INK2 = '#52514e'    # secondary text, outlines of hollow glyphs
GREY = '#898781'    # muted glyphs (no answer)
LGREY = '#c3c2b7'   # loud tool errors
GRID = '#e1e0d9'    # hairlines

BASE_PT = 8
SMALL_PT = 7  # minimum size anywhere

PREAMBLE = r'\usepackage[T1]{fontenc}\usepackage{lmodern}\usepackage{textcomp}'
_TEX_ESC = [('\\', r'\textbackslash{}'), ('%', r'\%'), ('&', r'\&'), ('#', r'\#'), ('_', r'\_'),
            ('\u00d7', r'$\times$'), ('\u00f7', r'$\div$'), ('\u2212', r'$-$')]


def setup():
    plt.rcParams.update({
        'text.usetex': True,
        'text.latex.preamble': PREAMBLE,
        'font.family': 'serif',
        'font.size': BASE_PT,
        'axes.linewidth': 0.5,
        'axes.edgecolor': LGREY,
        'axes.labelcolor': INK,
        'text.color': INK,
        'xtick.color': INK2,
        'ytick.color': INK2,
        'xtick.major.width': 0.5,
        'ytick.major.width': 0.5,
        'hatch.color': 'white',
        'hatch.linewidth': 0.6,
        'legend.frameon': False,
    })


def tex(s):
    """Plain text (as stored in the sidecar) -> LaTeX source for usetex."""
    for a, b in _TEX_ESC:
        s = s.replace(a, b)
    return s


def fiks_tex(label):
    """'Drift, no fiks' -> 'Drift, no \\textsc{fiks}': the system name as the paper's \\fiks macro sets it."""
    return re.sub(r'\bfiks\b', r'\\textsc{fiks}', tex(label))


def canvas(height):
    """A figure WIDTH x height inches with one invisible axes whose data units are inches (origin bottom left)."""
    fig = plt.figure(figsize=(WIDTH, height))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, WIDTH)
    ax.set_ylim(0, height)
    ax.axis('off')
    return fig, ax


def text_width(fig, artist):
    """Width of a drawn text artist in inches (measured with an Agg renderer at the figure's dpi)."""
    from matplotlib.backends.backend_agg import RendererAgg
    w, h = fig.get_size_inches()
    r = RendererAgg(w * fig.dpi, h * fig.dpi, fig.dpi)
    return artist.get_window_extent(renderer=r).width / fig.dpi


def rel(path):
    return os.path.relpath(os.path.abspath(path), ROOT)


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 16), b''):
            h.update(chunk)
    return h.hexdigest()


def inputs_of(paths):
    return [{'path': rel(p), 'sha256': sha256(p)} for p in sorted(set(paths), key=rel)]


def read_macros(*names):
    """\\newcommand{\\name}{value} pairs from paper/generated/<name> files."""
    out = {}
    for n in names:
        with open(os.path.join(GEN_DIR, n), encoding='utf-8') as f:
            for m in re.finditer(r'\\newcommand\{\\([A-Za-z]+)\}\{(.*)\}\s*$', f.read(), re.M):
                out[m.group(1)] = m.group(2)
    return out


def cross_check(pairs, label):
    """pairs: [(macro name, macro value, value recomputed for the figure)]. Returns a list of error strings."""
    errs = []
    for name, macro, mine in pairs:
        if str(macro) != str(mine):
            errs.append(f'{label}: \\{name} is {macro!r} in generated/, figure data gives {mine!r}')
    return errs


def write_or_check(name, sidecar, draw, check, errors=()):
    """sidecar: dict with figure, generator, run, inputs, values. draw(values) -> matplotlib Figure."""
    pdf = os.path.join(FIG_DIR, f'{name}.pdf')
    side = os.path.join(FIG_DIR, f'{name}.data.json')
    text = json.dumps(sidecar, indent=1, sort_keys=True, ensure_ascii=False) + '\n'
    errors = list(errors)
    for e in errors:
        print(f'FAIL {e}')
    if check:
        bad = list(errors)
        if not os.path.isfile(pdf):
            print(f'FAIL {rel(pdf)} missing')
            bad.append('pdf')
        old = open(side, encoding='utf-8').read() if os.path.isfile(side) else ''
        if old != text:
            print(f'FAIL {rel(side)} differs from the recomputed data:')
            sys.stdout.writelines(difflib.unified_diff(old.splitlines(True), text.splitlines(True),
                                                       'committed', 'recomputed', n=1))
            bad.append('sidecar')
        print(f'{name} --check ' + ('FAIL' if bad else 'PASS'))
        return 1 if bad else 0
    if errors:
        print(f'{name}: not written (macro cross-check failed)')
        return 1
    os.makedirs(FIG_DIR, exist_ok=True)
    fig = draw(sidecar['values'])
    fig.savefig(pdf, metadata={'CreationDate': None, 'Creator': sidecar['generator'], 'Producer': None})
    plt.close(fig)
    with open(side, 'w', encoding='utf-8') as f:
        f.write(text)
    print(f'wrote {rel(pdf)} and {rel(side)}')
    return 0


def main_args():
    return '--check' in sys.argv[1:]
