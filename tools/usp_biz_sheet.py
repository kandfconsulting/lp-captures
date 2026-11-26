"""lm-usp-match の記入用シート（match_sheet.py の出力 md）に、事業者側DBのメッセージ・モール・第三者を足す。

  python3 tools/usp_biz_sheet.py <事業者側DB.xlsx> <記入_照合.md>

テーマ（### C03 …）ごとに、そのテーマIDが付いたLPパーツ（LP_ID#no）・AIOの集計を差し込み、末尾にモールの行を足す。
情報の条件の判定（根拠＝LP_ID）と、商品の条件の「自社LPの訴求に出ているか」を、パーツを見て付けられるようにする。
"""
import re, sys
import pandas as pd

dbf, md = sys.argv[1:3]
X = pd.read_excel(dbf, sheet_name=None)
P = X.get('メッセージ_LPパーツ'); A = X.get('第三者_AIO'); M = X.get('モール_最小分析')
if P is None: sys.exit('事業者側DBに「メッセージ_LPパーツ」がない（lm-business-db の出力を使う）')
P = P.fillna('')
lines = open(md).read().split('\n'); out = []
for ln in lines:
    out.append(ln)
    m = re.match(r'### ([CS]\d+) ', ln)
    if not m: continue
    t = m.group(1)
    hit = P[P['テーマID'].astype(str).str.split('／').apply(lambda xs: t in xs)]
    if len(hit):
        out.append('- LPパーツ（このテーマが付いたもの）：')
        out += [f"  - {r['LP_ID']}#{r['no']}［{r['パーツ種別']}］{r['見出し']}｜{str(r['要点'])[:80]}" for _, r in hit.iterrows()]
    else:
        out.append('- LPパーツ：このテーマが付いたパーツはない（どのLPも触れていない）')
    if A is not None and (A['テーマID'] == t).any():
        a = A[A['テーマID'] == t].iloc[0]
        ment = [c for c in A.columns if c.startswith('本文で言及：')]
        cite = {c.split('：')[1]: int(a[c]) for c in A.columns if c.startswith('引用元：')}
        out.append('- AIO：' + f"{int(a['AIOを取った語'])}語で取得／" + '・'.join(f"{c.split('：')[1]} 言及{int(a[c])}" + (f"・引用{cite[c.split('：')[1]]}" if c.split('：')[1] in cite else '') for c in ment))
if M is not None and len(M):
    out += ['', '## モール（最小分析。パーツなし）']
    for _, r in M.fillna('').iterrows():
        out.append(f"### {r['LP_ID']}（{r['商品ID']}・{r['ブランド']}・{r['モール']}）")
        out += [f"- 商品名の言葉：{r['商品名の言葉（辞書）']}", f"- サムネイル：{r['サムネイル']}", f"- 注意書き：{r['注意書き']}", f"- 気づき：{r['気づき']}"]
open(md, 'w').write('\n'.join(out)); print('updated', md, len(out), 'lines')
