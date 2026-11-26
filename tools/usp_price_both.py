# usp_price_both.py：lm-usp-match の出力に、価格の比べ方「両方を並べる」を足す
"""
  python3 tools/usp_price_both.py <照合_訴求.xlsx> <事業者側DB.xlsx>

判定は続けたときの1日あたり（定期2回目以降、なければ単品）のまま。
初回の1日あたり（定期初回か単品の安いほう）を判定シートの「初回の比較（参考）」列と価格の参考シートに並べる。
参考の判定は比較の区分に使わない。usp_flow4.py のあとに実行する。
lmkit の usp3 の出力にだけ使う（usp4 からは match.py が同じ列を出す）。
"""
import sys, openpyxl, pandas as pd
out, db = sys.argv[1], sys.argv[2]
P = pd.read_excel(db, sheet_name='価格')
day = '1日あたりの価格'
def pick(u, forms):
    q = P[(P['提供単位ID'] == u) & P[day].notna()]
    for f in forms:
        r = q[q['購入形態'] == f]
        if not r.empty: return float(r[day].min()), f
    return None, ''
units = list(dict.fromkeys(P['提供単位ID']))
cont = {u: pick(u, ['定期（2回目以降）', '単品']) for u in units}
def first(u):
    q = P[(P['提供単位ID'] == u) & P[day].notna() & P['購入形態'].isin(['定期（初回）', '単品'])]
    if q.empty: return None, ''
    r = q.loc[q[day].idxmin()]; return float(r[day]), r['購入形態']
fst = {u: first(u) for u in units}
cmin = min(v for v, _ in cont.values() if v); fmin = min(v for v, _ in fst.values() if v)
g = lambda r: '○' if r <= 1.2 else ('△' if r <= 2 else '×')
wb = openpyxl.load_workbook(out)
ws = wb['判定']; h = [c.value for c in ws[1]]
ci, ti, ri = h.index('条件ID'), h.index('対象ID'), h.index('理由')
col = ws.max_column + 1; ws.cell(1, col, '初回の比較（参考）')
for row in ws.iter_rows(min_row=2):
    cid, t = row[ci].value, row[ti].value
    if str(cid).endswith('_P') and t in fst and fst[t][0]:
        v, f = fst[t]; r = v / fmin
        ws.cell(row[0].row, col, f'{f} 1日{v:.0f}円（初回の最安の{r:.1f}倍・参考{g(r)}）')
ws2 = wb['価格の参考']; ws2.delete_rows(1, ws2.max_row)
ws2.append(['提供単位ID', '続けたとき（判定に使う）', '1日あたり', '最安との比', '判定', '初回（参考）', '1日あたり', '初回の最安との比', '参考の判定'])
for u in units:
    (cv, cf), (fv, ff) = cont[u], fst[u]
    ws2.append([u, cf, round(cv, 1), round(cv / cmin, 1), g(cv / cmin), ff, round(fv, 1), round(fv / fmin, 1), g(fv / fmin)])
ws2.append([]); ws2.append(['元の行（事業者側DBの価格シート）'])
ws2.append(['提供単位ID', 'LP_ID', '購入形態', '税込価格', day, '条件'])
for _, r in P.iterrows(): ws2.append([r['提供単位ID'], r['LP_ID'], r['購入形態'], int(r['税込価格']), r[day], None if pd.isna(r['条件']) else r['条件']])
ws3 = wb['定義']; ws3.append(['価格の比べ方（両方を並べる）', '判定は続けたときの1日あたり（定期2回目以降、なければ単品）。初回の1日あたり（定期初回か単品の安いほう）を判定シートの「初回の比較（参考）」列と価格の参考シートに並べる。参考の判定は判定の区分に使わない'])
wb.save(out)
for u in units: print(u, cont[u], fst[u])
