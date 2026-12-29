import openpyxl, sys, datetime, re, pathlib
from openpyxl.utils import get_column_letter

MAXCOL = 9  # A..I = partner input (green); J..Q = JRC example (pink) -> ignored
DARK, SECTION, SUB, HDR, KV_LBL = 'FF234936', 'FFD9EAD3', 'FF66886E', 'FFDCE8D8', 'FFDCE8D8'

def fill(c):
    return c.fill.fgColor.rgb if c.fill and c.fill.fill_type else None

def fmt(v):
    if v is None: return ''
    if isinstance(v, datetime.datetime): return v.strftime('%Y-%m-%d')
    if isinstance(v, float) and v.is_integer(): return str(int(v))
    s = str(v).replace('\r', '').strip()
    return s

def cell_md(s):  # for table cells
    return s.replace('|', r'\|').replace('\n', '<br>')

def para_md(s):  # for free text: keep line breaks
    lines = [l.rstrip() for l in s.split('\n')]
    return '  \n'.join(lines)

def convert(path):
    wb = openpyxl.load_workbook(path)
    ws = wb.worksheets[0]
    rows = list(ws.iter_rows(min_col=1, max_col=MAXCOL))
    start = next(i for i, r in enumerate(rows) if fmt(r[0].value).startswith('1. DESCRIPTION'))
    out, table = [], None   # table = list of (header, [col idx])
    uc_id = uc_name = ''
    def end_table():
        nonlocal table
        if table is not None: out.append('')
        table = None
    for r in rows[start:]:
        vals = [fmt(c.value) for c in r]
        if not any(vals): continue
        a, fa = vals[0], fill(r[0])
        if a == 'PARTNER INPUT': continue
        if fa == DARK:
            end_table(); out += [f'## {a}', '']; continue
        if fa == SECTION and not any(vals[1:]):
            end_table(); out += [f'### {a}', '']; continue
        if fa == SUB and not any(vals[1:]):
            end_table(); out += [f'#### {a}', '']; continue
        hdr_cells = [i for i in range(MAXCOL) if vals[i] and fill(r[i]) == HDR]
        if fa == HDR and len(hdr_cells) > 1:
            end_table()
            cols = []  # adjacent duplicate headers (hidden C / visible D): keep only the later, visible column
            for i in hdr_cells:
                if cols and cols[-1][0] == vals[i]: cols[-1] = (vals[i], [i])
                else: cols.append((vals[i], [i]))
            table = cols
            out.append('| ' + ' | '.join(cell_md(h) for h, _ in cols) + ' |')
            out.append('|' + '---|' * len(cols))
            continue
        if fa == KV_LBL:
            end_table()
            v = ' '.join(x for x in vals[1:] if x)
            if a == 'Use Case ID': uc_id = v
            if a == 'Use Case Name': uc_name = v
            if '\n' in v or len(v) > 120:
                out += [f'**{a}:**', '', para_md(v), '']
            else:
                out += [f'**{a}:** {v}', '']
            continue
        if table is not None:
            out.append('| ' + ' | '.join(cell_md(' '.join(vals[i] for i in idx if vals[i])) for _, idx in table) + ' |')
            continue
        end_table(); out += [para_md(' '.join(x for x in vals if x)), '']
    title = f'# {uc_id} — {uc_name}' if uc_id else f'# {pathlib.Path(path).stem}'
    text = '\n'.join([title, ''] + out)
    text = re.sub(r'\n{3,}', '\n\n', text).strip() + '\n'
    md = pathlib.Path(path).with_suffix('.md')
    md.write_text(text, encoding='utf-8')
    print('wrote', md.name)

for p in sys.argv[1:]: convert(p)
