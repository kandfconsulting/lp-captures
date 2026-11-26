"""lm-usp-match の出力（照合_訴求.xlsx）に、基本フローの4分類を足す。

  python3 tools/usp_flow4.py <照合_訴求.xlsx>

比較シートの各条件に次の2列を足し、「基本フローの分類」シート（テーマ×分類の件数と条件の一覧）を作る。
- 基本フローの分類：守る／すぐ打てる／商品課題／要確認
    商品の条件：自社○△かつLP対応「今のLPで受けられる」＝守る、「訴求を足せば受けられる」＝すぐ打てる、自社×＝商品課題
    情報の条件：「今のLPで受けられる」＝守る、「一部を受けている」「情報を足すページが要る」＝すぐ打てる
    共通の条件（価格・実績・オファー）は商品の条件と同じ扱い（オファーを足すのは販売条件の変更なので商品課題）
    自社が不明＝要確認
- 差別化の余地：競合に○がない（比較の区分が「差別化の候補」「共通の空白」）とき ○。
    自社○なら先に言い切れる、自社×なら先に応えれば差になる（商品側の機会）
"""
import sys
import pandas as pd, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

f = sys.argv[1]
CP = pd.read_excel(f, sheet_name='比較')

def flow(r):
    o, fit, kind = r['自社'], str(r['LP対応']), r['種類']
    if o == '不明': return '要確認'
    if kind == '情報':
        return '守る' if fit == '今のLPで受けられる' else 'すぐ打てる'
    if o == '×' or fit in ('商品では応えられない',) or 'オファーを足す' in fit: return '商品課題'
    return '守る' if fit == '今のLPで受けられる' else 'すぐ打てる'

CP['基本フローの分類'] = CP.apply(flow, axis=1)
CP['差別化の余地'] = CP['比較の区分'].astype(str).map(lambda s: '○' if s.startswith('差別化の候補') or s == '共通の空白' else '')
order = ['守る', 'すぐ打てる', '商品課題', '要確認']
sm = CP.pivot_table(index=['テーマID', 'テーマ名'], columns='基本フローの分類', values='条件ID', aggfunc='count', fill_value=0)
sm = sm.reindex(columns=[c for c in order if c in sm.columns]).reset_index()
sm['差別化の余地'] = sm['テーマID'].map(CP[CP['差別化の余地'] == '○'].groupby('テーマID')['条件ID'].count()).fillna(0).astype(int)

wb = openpyxl.load_workbook(f)
ws = wb['比較']; hdr = [c.value for c in ws[1]]
for name in ['基本フローの分類', '差別化の余地']:
    if name in hdr: col = hdr.index(name) + 1
    else: col = ws.max_column + 1; ws.cell(1, col, name); hdr.append(name)
    ws.cell(1, col).font = Font(bold=True)
    for i, v in enumerate(CP[name], start=2): ws.cell(i, col, v)
if '基本フローの分類' in wb.sheetnames: del wb['基本フローの分類']
ws2 = wb.create_sheet('基本フローの分類', 1)
H = Font(bold=True, color='FFFFFF'); FILL = PatternFill('solid', fgColor='1F3A5F')
ws2.append(list(sm.columns))
for c in ws2[1]: c.font, c.fill = H, FILL
for v in sm.itertuples(index=False): ws2.append(list(v))
ws2.append([])
lst = CP[['テーマID', 'テーマ名', '条件ID', '条件', '種類', '自社', '比較の区分', 'LP対応', '基本フローの分類', '差別化の余地']]
ws2.append(list(lst.columns)); r0 = ws2.max_row
for c in ws2[r0]: c.font, c.fill = H, FILL
for v in lst.sort_values(['基本フローの分類', 'テーマID']).itertuples(index=False): ws2.append([None if pd.isna(x) else x for x in v])
for i, w in enumerate([10, 18, 12, 40, 8, 8, 16, 22, 16, 12]): ws2.column_dimensions[get_column_letter(i + 1)].width = w
for row in ws2.iter_rows():
    for c in row: c.alignment = Alignment(wrap_text=True, vertical='top')
if '定義' in wb.sheetnames:
    d = wb['定義']
    d.append(['基本フローの分類', '守る＝自社が応え、今のLPで受けている／すぐ打てる＝自社が応えるがLPで伝えていない（訴求・情報を足す）／商品課題＝自社が応えていない（商品・販売条件の変更が要る）／要確認＝自社が不明'])
    d.append(['差別化の余地', '競合に○がない条件（差別化の候補・共通の空白）。自社○なら先に言い切る、自社×なら商品側の機会'])
wb.save(f)
print(sm.to_string(index=False))
