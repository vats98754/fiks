#!/usr/bin/env python3
"""Fig. 2 (fig:bench): bench outcomes per task x condition, one glyph per trial.

Reads the committed bench runs through paper/scripts/pilot_numbers.py (RUNS, load_run, run_stats, outcome_of),
so the figure uses the paper's counting rules, including the no-answer rule. Writes
paper/figures/fig-bench.pdf and fig-bench.data.json.

Usage: python3 paper/scripts/figs/fig_bench.py [--check]
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import style as S  # noqa: E402

import pilot_numbers as P  # noqa: E402

NAME = 'fig-bench'
GENERATOR = 'paper/scripts/figs/fig_bench.py'
# Bench conditions (glossary in paper/RESTRUCTURE.md). The R1 pair is the 2026-10-18 history run.
ROWS = [
    ('A', 'Before drift', 'main'),
    ('Bd', 'Drift, no fiks', 'main'),
    ('B', 'Drift + receipts', 'main'),
    ('C', 'Fixes merged', 'main'),
    ('Bdold', 'Drift, no fiks (R1 day)', 'history'),
    ('Bold', 'R1 receipts', 'history'),
]
CLASSES = ['correct', 'wrong', 'declined', 'noAnswer']
LEGEND = {'correct': 'correct', 'wrong': 'wrong answer', 'declined': 'declined',
          'noAnswer': 'no answer (never submitted)'}


def pct(x):
    return f'{100 * x:.1f}%'


def compute():
    inputs, rows, errs = [], [], []
    macros = S.read_macros('pilot.tex')
    task_drift = {}
    for key, label, group in ROWS:
        run_id = P.RUNS[key]
        d = os.path.join(P.RES, run_id)
        inputs += [os.path.join(d, 'meta.json'), os.path.join(d, 'trials.jsonl')]
        _, trials = P.load_run(run_id)
        cells = {}
        for t in sorted(trials, key=lambda t: (t['taskId'], t['trial'])):
            cells.setdefault(t['taskId'], []).append(P.outcome_of(t))
            task_drift.setdefault(t['taskId'], t.get('drift'))
        st = P.run_stats(run_id)
        counts = {c: sum(v.count(c) for v in cells.values()) for c in CLASSES}
        rows.append({'key': key, 'label': label, 'group': group, 'run': run_id, 'cells': cells,
                     'pass1': pct(st['passk'][0]), 'pass5': pct(st['passk'][4]), 'counts': counts})
        # The figure's numbers must equal the macros the text uses.
        m = lambda n: macros[f'{n}{key}'].replace('\\%', '%')  # noqa: E731
        errs += S.cross_check([
            (f'pOne{key}', m('pOne'), pct(st['passk'][0])),
            (f'pFive{key}', m('pFive'), pct(st['passk'][4])),
            (f'wrong{key}', m('wrong'), counts['wrong']),
            (f'declined{key}', m('declined'), counts['declined']),
            (f'noAnswer{key}', m('noAnswer'), counts['noAnswer']),
            (f'trials{key}', m('trials'), sum(len(v) for v in cells.values())),
        ], NAME)
    tasks = []
    for tid in sorted(task_drift):
        dr = task_drift[tid]
        tasks.append({'id': tid, 'drift': dr, 'head': f'{tid} \u00b7 {dr}' if dr else tid,
                      'sub': P.DRIFT_INFO[dr][0] if dr else 'control'})
    m = re.search(r'_(\d{4})(\d{2})(\d{2})T', P.RUNS['Bdold'])
    history = f'{m.group(1)}-{m.group(2)}-{m.group(3)}'
    values = {'tasks': tasks, 'rows': rows, 'historyDate': history, 'legend': [LEGEND[c] for c in CLASSES]}
    sidecar = {'figure': 'fig:bench', 'generator': GENERATOR, 'run': {r['key']: r['run'] for r in rows},
               'inputs': S.inputs_of(inputs), 'values': values}
    return sidecar, errs


def glyph(ax, x, y, cls):
    if cls == 'correct':
        ax.plot(x, y, 'o', ms=5, mfc=S.BLUE, mec='white', mew=0.6)
    elif cls == 'wrong':
        ax.plot(x, y, 'X', ms=6.2, mfc=S.ORANGE, mec='white', mew=0.5)
    elif cls == 'declined':
        ax.plot(x, y, 'o', ms=4.4, mfc='white', mec=S.INK2, mew=0.8)
    elif cls == 'noAnswer':
        ax.plot(x, y, '_', ms=5.5, mec=S.GREY, mew=1.4)
    else:
        raise ValueError(cls)


def draw(v):
    rows, tasks = v['rows'], v['tasks']
    pitch, gap = 0.235, 0.40
    n_main = sum(1 for r in rows if r['group'] == 'main')
    n_hist = len(rows) - n_main
    top_rows = 0.78  # space above the first row: legend and column heads
    height = round(top_rows + pitch * (len(rows) - 1) + gap - pitch + 0.16, 2)
    fig, ax = S.canvas(height)
    x_lab, x0, colw = 0.0, 1.32, 0.69
    x_p1, x_p5 = 5.93, 6.48
    spacing = 0.098

    # Legend (one row, top)
    ly = height - 0.11
    lx = x0 - 0.05
    for cls, text in zip(CLASSES, v['legend']):
        glyph(ax, lx + 0.05, ly, cls)
        t = ax.text(lx + 0.13, ly, S.tex(text), va='center', ha='left', size=S.SMALL_PT, color=S.INK2)
        lx += 0.13 + S.text_width(fig, t) + 0.22
    # Column heads
    hy = height - 0.38
    for j, t in enumerate(tasks):
        cx = x0 + (j + 0.5) * colw
        ax.text(cx, hy, S.tex(t['head']).replace('\u00b7', r'$\cdot$'), ha='center', va='baseline', size=S.BASE_PT)
        ax.text(cx, hy - 0.15, t['sub'], ha='center', va='baseline', size=S.SMALL_PT, color=S.INK2)
    # superscript set at 7 pt (a plain $^k$ would drop to 6 pt, below the 7 pt floor)
    sup = r'pass\raisebox{0.6ex}{\fontsize{7}{7}\selectfont %d}'
    ax.text(x_p1, hy, sup % 1, ha='right', va='baseline', size=S.BASE_PT)
    ax.text(x_p5, hy, sup % 5, ha='right', va='baseline', size=S.BASE_PT)
    ax.plot([x_lab, S.WIDTH], [hy - 0.23, hy - 0.23], color=S.GRID, lw=0.5)

    y = height - top_rows
    for i, r in enumerate(rows):
        if i == n_main:
            y -= gap - pitch
            ax.text(x_lab, y + pitch * 0.62 + 0.02, r'\textit{' + S.tex(f"History run, {v['historyDate']}: receipt wording R1") + '}',
                    ha='left', va='center', size=S.SMALL_PT, color=S.INK2)
        ax.text(x_lab, y, S.fiks_tex(r['label']), ha='left', va='center', size=S.BASE_PT)
        for j, t in enumerate(tasks):
            outs = r['cells'][t['id']]
            cx = x0 + (j + 0.5) * colw
            for k, cls in enumerate(outs):
                glyph(ax, cx + (k - (len(outs) - 1) / 2) * spacing, y, cls)
        ax.text(x_p1, y, S.tex(r['pass1']), ha='right', va='center', size=S.BASE_PT, color=S.INK)
        ax.text(x_p5, y, S.tex(r['pass5']), ha='right', va='center', size=S.BASE_PT, color=S.INK)
        y -= pitch
    assert n_hist >= 0
    return fig


def main():
    S.setup()
    sidecar, errs = compute()
    return S.write_or_check(NAME, sidecar, draw, S.main_args(), errs)


if __name__ == '__main__':
    sys.exit(main())
