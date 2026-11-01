#!/usr/bin/env python3
"""Fig. 4 (fig:ablation): E-A, do the arm's gates agree with the live check? One glyph per run.

Reads bench/results/exp/ablation/**/{record.json,eval.json} through paper/scripts/exp/ablation_numbers.compute(),
so the figure inherits that script's counting rules (infra errors excluded, head errors count as failures).
Arm labels follow the paper: FULL is the arm EXP-PLAN.md calls FIKS (data key 'fiks').
Writes paper/figures/fig-ablation.pdf and fig-ablation.data.json.

Usage: python3 paper/scripts/figs/fig_ablation.py [--check]
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import style as S  # noqa: E402

import ablation_numbers as A  # noqa: E402

NAME = 'fig-ablation'
GENERATOR = 'paper/scripts/figs/fig_ablation.py'
CLASSES = ['gatesPassLivePass', 'gatesPassLiveFail', 'gatesFailLiveFail', 'gatesFailLivePass']
LEGEND = {'gatesPassLivePass': 'gates pass, live check pass',
          'gatesPassLiveFail': 'gates pass, live check fail',
          'gatesFailLiveFail': 'gates fail (no PR), live check fail',
          'gatesFailLivePass': 'gates fail (no PR), live check pass'}


def cls(r):
    return ('gatesPass' if r['gates'] else 'gatesFail') + ('LivePass' if r['live'] else 'LiveFail')


def compute():
    root = A.DEFAULT_RESULTS
    n_records, cells, _ = A.compute(root)
    macros = S.read_macros('exp-ablation.tex')
    inputs = []
    for d in A.find_runs(root):
        inputs.append(os.path.join(d, 'record.json'))
        if os.path.isfile(os.path.join(d, 'eval.json')):
            inputs.append(os.path.join(d, 'eval.json'))
    arms, errs = [], []
    for a in A.ARMS:
        runs = [r for d in A.DRIFTS for r in cells[(d, a)]['runs']]
        counts = {c: sum(1 for r in runs if cls(r) == c) for c in CLASSES}
        live = sum(r['live'] for r in runs)
        arms.append({'arm': a, 'label': A.ARM_LABEL[a],
                     'cells': {d: [cls(r) for r in cells[(d, a)]['runs']] for d in A.DRIFTS},
                     'n': len(runs), 'live': f'{live}/{len(runs)}', 'counts': counts})
        mac = A.ARM_MACRO[a]
        errs += S.cross_check([
            (f'expLive{mac}', macros[f'expLive{mac}'], f'{live}/{len(runs)}'),
            (f'expGatesPassLiveFail{mac}', macros[f'expGatesPassLiveFail{mac}'], counts['gatesPassLiveFail']),
            (f'expGatesFailLiveFail{mac}', macros[f'expGatesFailLiveFail{mac}'], counts['gatesFailLiveFail']),
            (f'expGatesFailLivePass{mac}', macros[f'expGatesFailLivePass{mac}'], counts['gatesFailLivePass']),
        ], NAME)
    errs += S.cross_check([('expAblRecords', macros['expAblRecords'], n_records)], NAME)
    used = [c for c in CLASSES if any(arm['counts'][c] for arm in arms)]
    # The legend always shows the three classes the figure is about; a fourth appears only if it occurs.
    shown = [c for c in CLASSES[:3]] + [c for c in used if c not in CLASSES[:3]]
    values = {'drifts': A.DRIFTS, 'arms': arms, 'legend': [[c, LEGEND[c]] for c in shown],
              'addendumArm': 'alertplus'}
    sidecar = {'figure': 'fig:ablation', 'generator': GENERATOR, 'run': {'root': S.rel(root), 'records': n_records},
               'inputs': S.inputs_of(inputs), 'values': values}
    return sidecar, errs


def glyph(ax, x, y, c):
    if c == 'gatesPassLivePass':
        ax.plot(x, y, 'o', ms=5.2, mfc=S.BLUE, mec='white', mew=0.6)
    elif c == 'gatesPassLiveFail':
        ax.plot(x, y, 'X', ms=6.6, mfc=S.ORANGE, mec='white', mew=0.6)
    elif c == 'gatesFailLiveFail':
        ax.plot(x, y, 'o', ms=4.6, mfc='white', mec=S.INK2, mew=0.8)
    elif c == 'gatesFailLivePass':
        ax.plot(x, y, 's', ms=4.6, mfc=S.GREY, mec='white', mew=0.6)
    else:
        raise ValueError(c)


def draw(v):
    arms, drifts = v['arms'], v['drifts']
    pitch = 0.205
    top, foot = 0.62, 0.50
    height = round(top + pitch * len(drifts) + foot, 2)
    fig, ax = S.canvas(height)
    x_lab, x0 = 0.02, 0.55
    colw = (S.WIDTH - x0) / len(arms)
    spacing = 0.12
    # Legend
    ly = height - 0.11
    lx = x0
    for c, text in v['legend']:
        glyph(ax, lx + 0.05, ly, c)
        t = ax.text(lx + 0.13, ly, S.tex(text), ha='left', va='center', size=S.SMALL_PT, color=S.INK2)
        lx += 0.13 + S.text_width(fig, t) + 0.28
    # Column heads (arm names in small caps, as \armFull etc. in the text)
    hy = height - 0.40
    for j, arm in enumerate(arms):
        cx = x0 + (j + 0.5) * colw
        ax.text(cx, hy, r'\textsc{' + S.tex(arm['label'].lower()) + '}', size=S.BASE_PT, ha='center', va='baseline')
        if arm['arm'] == v['addendumArm']:
            ax.text(cx, hy - 0.13, '(addendum)', ha='center', va='baseline', size=S.SMALL_PT, color=S.INK2)
            xs = x0 + j * colw
            ax.plot([xs, xs], [0.04, hy + 0.12], color=S.GRID, lw=0.6)
    y = height - top - pitch / 2
    for i, d in enumerate(drifts):
        ax.text(x_lab, y, d, ha='left', va='center', size=S.BASE_PT)
        for j, arm in enumerate(arms):
            cx = x0 + (j + 0.5) * colw
            runs = arm['cells'][d]
            for k, c in enumerate(runs):
                glyph(ax, cx + (k - (len(runs) - 1) / 2) * spacing, y, c)
        y -= pitch
    # Footer: the per-arm 2x2 counts behind the glyphs
    fy = y + pitch / 2 - 0.10
    ax.plot([x_lab, S.WIDTH], [fy + 0.05, fy + 0.05], color=S.GRID, lw=0.5)
    for j, arm in enumerate(arms):
        cx = x0 + (j + 0.5) * colw
        k = arm['counts']
        lines = [f"live check {arm['live']}", f"gates pass, live fail: {k['gatesPassLiveFail']}",
                 f"gates fail (no PR): {k['gatesFailLiveFail'] + k['gatesFailLivePass']}"]
        for li, s in enumerate(lines):
            ax.text(cx, fy - 0.07 - li * 0.125, S.tex(s), ha='center', va='center', size=S.SMALL_PT,
                    color=S.INK if li == 0 else S.INK2)
    return fig


def main():
    S.setup()
    sidecar, errs = compute()
    return S.write_or_check(NAME, sidecar, draw, S.main_args(), errs)


if __name__ == '__main__':
    sys.exit(main())
