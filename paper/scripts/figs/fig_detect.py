#!/usr/bin/env python3
"""Fig. 3 (fig:detect): E-B detection per response mutation operator.

Reads bench/results/exp/detect/<run>/mutate.jsonl through paper/scripts/exp/detect_numbers.build(), so the
figure uses that script's per-operator counts; operator names come from packages/mutate/catalog.json.
Each bar partitions the operator's applicable calls into silent+flagged, silent+missed and tool error (loud);
flagged and tool-error rows never overlap (checked below). The number at each bar end is flagged/silent, the
paper's recall (silent = applicable - tool errors). Groups: operators coupled to a contract kind the shop
contracts contain, and the rest (not coupled; other checks may still flag them). Writes paper/figures/fig-detect.pdf and fig-detect.data.json.

Usage: python3 paper/scripts/figs/fig_detect.py [--check]
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import style as S  # noqa: E402

import detect_numbers as D  # noqa: E402

NAME = 'fig-detect'
GENERATOR = 'paper/scripts/figs/fig_detect.py'
CATALOG = os.path.join(S.ROOT, 'packages', 'mutate', 'catalog.json')
# Group ids keep the macro names (expDetect...Checked / ...Outside); titles use the paper's glossary term "coupled".
GROUPS = [('checked', 'Coupled to a contract kind the shop contracts contain'),
          ('other', 'Not coupled (other checks may still flag)')]
# Display forms of catalog names: Latin Modern glyphs for the ASCII spellings, and two long names shortened.
SHORT = {'M3': 'rename field (synonym)', 'M6': 'truncate array to 5'}
GLYPHS = [('x100', '×100'), ('/100', '÷100'), (' <-> ', '/'), ('(-400 d)', '(−400 d)')]


def display_name(op, catalog_name):
    s = SHORT.get(op, catalog_name)
    for a, b in GLYPHS:
        s = s.replace(a, b)
    return s


def compute():
    macros, stats, run_id = D.build(D.DEFAULT_DIR, None)
    if stats is None:
        raise SystemExit('fig_detect: no E-B mutation run')
    mpath = os.path.join(D.DEFAULT_DIR, run_id, 'mutate.jsonl')
    rows = D.read_jsonl(mpath)
    errs = []
    overlap = sum(1 for r in rows if r.get('applicable') and r.get('flagged') and r.get('toolError'))
    if overlap:
        errs.append(f'{NAME}: {overlap} rows are both flagged and tool error; the bar segments would not partition')
    catalog = {o['id']: o for o in json.load(open(CATALOG, encoding='utf-8'))['response']}
    ops = []
    for op in D.RESPONSE_OPS:
        s = stats[op]
        if (catalog[op]['coupledProperty'] or None) != (s['coupled'] or None):
            errs.append(f'{NAME}: {op} coupled kind {s["coupled"]!r} in the log, {catalog[op]["coupledProperty"]!r} in catalog')
        # Same rule as detect_numbers.mutate_numbers 'checked' (the paper's "coupled"): the coupled kind exists in
        # the shop contracts.
        checked = bool(s['coupled']) and s['coupledInContracts'] is not False
        silent = s['applicable'] - s['toolError']
        if s['applicable'] == 0:
            label = 'not applicable (no eligible call)'
        elif silent == 0:
            label = '0 silent (all tool errors)'
        else:
            label = f"{s['flagged']}/{silent}"
        ops.append({'op': op, 'name': display_name(op, catalog[op]['name']), 'group': 'checked' if checked else 'other',
                    'applicable': s['applicable'], 'flagged': s['flagged'], 'missed': silent - s['flagged'],
                    'toolError': s['toolError'], 'silent': silent, 'label': label})
    # Within a group: most silent mutants first, so the n = 1 rows do not lead.
    ops.sort(key=lambda o: ([g for g, _ in GROUPS].index(o['group']), -o['silent'], -o['applicable'], int(o['op'][1:])))
    groups = []
    for g, title in GROUPS:
        sel = [o for o in ops if o['group'] == g]
        groups.append({'id': g, 'title': title, 'flagged': sum(o['flagged'] for o in sel),
                       'silent': sum(o['silent'] for o in sel)})
    gk, go = groups
    errs += S.cross_check([
        ('expDetectFlaggedChecked', macros['expDetectFlaggedChecked'], gk['flagged']),
        ('expDetectMutantsCheckedSilent', macros['expDetectMutantsCheckedSilent'], gk['silent']),
        ('expDetectFlaggedOutside', macros['expDetectFlaggedOutside'], go['flagged']),
        ('expDetectMutantsOutsideSilent', macros['expDetectMutantsOutsideSilent'], go['silent']),
        ('expDetectMutants', macros['expDetectMutants'], sum(o['applicable'] for o in ops)),
        ('expDetectMutantsToolError', macros['expDetectMutantsToolError'], sum(o['toolError'] for o in ops)),
    ], NAME)
    # The committed macros file must be the one this run produces.
    errs += S.cross_check([('expDetectRunId', S.read_macros('exp-detect.tex')['expDetectRunId'], run_id)], NAME)
    for g in groups:
        g['label'] = f"flagged {g['flagged']} of {g['silent']} silent"
    values = {'groups': groups, 'operators': ops,
              'legend': ['silent, flagged', 'silent, missed', 'tool error (loud)'],
              'endLabel': 'bar-end number: flagged/silent',
              'xlabel': 'recorded v1 calls the operator applies to'}
    inputs = [mpath, os.path.join(D.DEFAULT_DIR, run_id, 'clean.jsonl'), CATALOG]
    sidecar = {'figure': 'fig:detect', 'generator': GENERATOR, 'run': run_id,
               'inputs': S.inputs_of(inputs), 'values': values}
    return sidecar, errs


def draw(v):
    from matplotlib.patches import Patch
    ops, groups = v['operators'], v['groups']
    pitch = 0.158
    n_lines = len(ops) + len(groups)
    top, bottom = 0.30, 0.36
    height = round(top + n_lines * pitch + bottom, 2)
    fig = S.plt.figure(figsize=(S.WIDTH, height))
    left, right = 1.74, 1.36  # inches: operator names | end labels
    ax = fig.add_axes([left / S.WIDTH, bottom / height, (S.WIDTH - left - right) / S.WIDTH,
                       n_lines * pitch / height])
    xmax = max(o['applicable'] for o in ops)
    ax.set_xlim(0, xmax)
    ax.set_ylim(-n_lines + 0.5, 0.5)
    ticks = list(range(0, xmax + 1, 8))
    y = 0
    op_y = []
    for g in groups:
        # Group header in the label column; the hairline grid skips header rows, so nothing crosses the text.
        ax.text(-left / (S.WIDTH - left - right) * xmax, y, r'\textit{' + S.tex(g['title']) + '}', ha='left',
                va='center', size=S.BASE_PT, transform=ax.transData, clip_on=False)
        ax.text(xmax * 1.0 + 0.6, y, r'\textit{' + S.tex(g['label']) + '}', ha='left', va='center',
                size=S.SMALL_PT, color=S.INK2, clip_on=False)
        y -= 1
        for o in [o for o in ops if o['group'] == g['id']]:
            for t in ticks[1:]:
                ax.plot([t, t], [y - 0.5, y + 0.5], color=S.GRID, lw=0.5, zorder=0)
            f, m, e = o['flagged'], o['missed'], o['toolError']
            kw = dict(height=0.62, edgecolor='white', linewidth=0.5, zorder=2)
            ax.barh(y, f, color=S.BLUE, **kw)
            ax.barh(y, m, left=f, color=S.ORANGE, hatch='//////', **kw)
            ax.barh(y, e, left=f + m, color=S.LGREY, **kw)
            # white box: grid hairlines pass behind long labels (M9, M14) instead of through them
            ax.text(o['applicable'] + 0.6, y, S.tex(o['label']), ha='left', va='center', size=S.SMALL_PT, color=S.INK2,
                    clip_on=False, zorder=3, bbox=dict(fc='white', ec='none', pad=0.6))
            op_y.append((y, S.tex(f"{o['op']}") + r'\enspace ' + S.tex(o['name'])))
            y -= 1
    ax.set_yticks([p for p, _ in op_y])
    ax.set_yticklabels([s for _, s in op_y], size=S.SMALL_PT, color=S.INK)
    ax.set_xticks(ticks)
    ax.tick_params(axis='x', labelsize=S.SMALL_PT, length=2, color=S.LGREY)
    ax.tick_params(axis='y', length=0, pad=4)
    for s in ('top', 'right', 'left'):
        ax.spines[s].set_visible(False)
    ax.set_xlabel(S.tex(v['xlabel']), size=S.SMALL_PT, color=S.INK2, labelpad=2)
    # Fourth legend entry, with no swatch: the key for the numbers at the bar ends, on the legend's own row.
    handles = [Patch(fc=S.BLUE, ec='white', lw=0.5), Patch(fc=S.ORANGE, ec='white', lw=0.5, hatch='//////'),
               Patch(fc=S.LGREY, ec='white', lw=0.5), Patch(fc='none', ec='none')]
    # Right-aligned, so the bar-end key ends over the column of bar-end numbers.
    leg = fig.legend(handles, [S.tex(t) for t in v['legend'] + [v['endLabel']]], loc='upper right',
                     bbox_to_anchor=(1.0, 1.0), ncol=4, fontsize=S.SMALL_PT, handlelength=1.6,
                     handleheight=0.9, columnspacing=1.6, borderaxespad=0.15, borderpad=0.2, labelcolor=S.INK2)
    leg.legend_handles[3].set_visible(False)
    return fig


def main():
    S.setup()
    sidecar, errs = compute()
    return S.write_or_check(NAME, sidecar, draw, S.main_args(), errs)


if __name__ == '__main__':
    sys.exit(main())
