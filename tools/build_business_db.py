"""事業者側DB（lm-business-db）を1本のExcelにまとめる。

  python3 tools/build_business_db.py <商品DB.xlsx> <ペルソナCEP.xlsx> <lp_parts.json> <dict.json> <lp_elements.json> <biz.json> <出力.xlsx>

- メッセージ層：build_lp_parts_db.py の出力（切り抜き画像つきのパーツDB・比較シート）をそのまま土台にする
- 仕様層：商品DB（lm-product-db の pdb.py の出力）のシートを、名前を変えずに値で写す（lm-usp-match が商品DBとしてそのまま読める）
- モール：biz.json の mall を「モール_最小分析」にする（商品名の言葉は辞書と自動で照合）
- 第三者：ペルソナCEPの AIO_RAW・AIO_引用元 をテーマ（C・S）別に集計する（追加の取得なし）。P7でAIOを足していなければ、その旨の1行だけを出す
- 照合の下ごしらえ：biz.json の spec_themes（テーマごとの仕様の有無）× パーツの themes（LPで伝えているか）の参考分類

biz.json の形：
{
 "products": {"P01": "レピール", "P02": "まめラボ", ...},        # 先頭が自社
 "own": "P01",
 "lp_products": {"L01": "P01", "L02": "P02", ...},               # パーツDBのLP（公式のみ）
 "brand_patterns": {"P01": "（自社）", "P02": "まめラボ", ...},   # AIOの言及ブランド・引用元タイトルで探す文字
 "other_brands_regex": "DHC|ディアナチュラ",                      # 量販など（任意）
 "spec_themes": [["S06", "あり", "あり", "あり", "根拠"], ...],   # products の順
 "mall": [{"LP_ID":..., "商品ID":..., "ブランド":..., "モール":..., "URL":..., "商品名":..., "サムネイル":...,
           "価格":..., "実績":..., "レビュー":..., "注意書き":..., "気づき":...}],
 "readme": [["項目", "内容"], ...]                                  # 説明シートに足す行（任意）
}
lp_parts.json のパーツには themes（"C03／S12" の形）を付けておく。
<lp_parts.json> には公式のLP・商品ページだけのファイル（例 specs/mametetsu/20261126/lp_parts_nomall.json）を渡す。
モールの商品ページはパーツに区切らず、biz.json の mall（モール_最小分析）で見る。モールのパーツ入りの lp_parts.json を渡すと、
usp_biz_sheet.py の記入用シートにモールのパーツが出て、照合の方針（モールは最小分析だけ）とずれる。
"""
import json, sys, os
import pandas as pd, openpyxl
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_lp_parts_db as BLD

H = Font(bold=True, color='FFFFFF'); FILL = PatternFill('solid', fgColor='1F3A5F')
W = {'消費者の言葉（辞書）': 28, '辞書にない言葉': 28, '注記・気づき': 40, '見出し': 36, '要点': 44, 'テーマ名': 28,
     '根拠': 50, '引用元の上位ドメイン': 44, 'URL': 30, '商品名': 50, '商品名の言葉（辞書）': 36, '言葉の区分': 30,
     'サムネイル': 44, '価格': 30, '実績': 28, 'レビュー': 24, '注意書き': 34, '気づき': 50, '内容': 110}


def add(wb, name, df, first=False):
    ws = wb.create_sheet(name, 0 if first else None)
    ws.append(list(df.columns))
    for c in ws[1]: c.font, c.fill = H, FILL
    for v in df.itertuples(index=False): ws.append([None if pd.isna(x) else x for x in v])
    for i, col in enumerate(df.columns): ws.column_dimensions[get_column_letter(i + 1)].width = W.get(col, 16)
    for row in ws.iter_rows(min_row=2):
        for c in row: c.alignment = Alignment(wrap_text=True, vertical='top')
    ws.freeze_panes = 'A2'


def vocab(dic):
    v = [(f'選ぶ条件：{g}', t) for g, ts in dic.get('choice_conditions', {}).items() for t in ts]
    return v + [(f'悩み・目的：{g}', t) for g, ts in dic.get('concerns_goals', {}).items() for t in ts]


def title_words(title, dic):
    low, hit = title.lower(), []
    for cat, t in vocab(dic):
        if t and str(t).lower() in low and t not in [h[1] for h in hit]: hit.append((cat, t))
    return '／'.join(t for _, t in hit), '／'.join(sorted({c for c, _ in hit}))


def main(pdb, per, spec_p, dict_p, elem_p, biz_p, out):
    biz = json.load(open(biz_p)); dic = json.load(open(dict_p)); spec = json.load(open(spec_p))
    prods = biz['products']; own = biz['own']; pids = list(prods)

    cep = pd.read_excel(per, 'CEP'); sel = pd.read_excel(per, '選び方・手段の入口')
    names = dict(zip(cep['ID'], cep['名前'])) | dict(zip(sel['ID'], sel['名前']))
    size = dict(zip(cep['ID'], cep['規模（合計検索数）']))

    parts = pd.DataFrame([{'LP_ID': l['id'], '商品ID': biz['lp_products'].get(l['id'], ''), 'no': p['no'],
        'パーツ種別': p['part_type'], '見出し': p['heading'], '要点': p['body'], 'テーマID': p.get('themes', ''),
        '情報源': p['source'], '消費者の言葉（辞書）': '／'.join(p['consumer']), '辞書にない言葉': '／'.join(p['unconfirmed']),
        '注記・気づき': p['note']} for l in spec['lps'] for p in l['parts']])
    parts['テーマ名'] = parts['テーマID'].fillna('').map(lambda s: '／'.join(names.get(x, x) for x in s.split('／') if x))

    st = pd.DataFrame(biz['spec_themes'], columns=['テーマID'] + pids + ['根拠'])

    # 第三者（AIO）
    sheets = pd.ExcelFile(per).sheet_names
    if 'AIO_RAW' not in sheets or 'AIO_引用元' not in sheets:  # P7でAIOを足していない
        raw = pd.DataFrame(columns=['KW', '単位ID', '言及ブランド']); cit = pd.DataFrame(columns=['KW', 'ドメイン', 'タイトルに出るブランド', '自社'])
    else:
        raw = pd.read_excel(per, 'AIO_RAW'); cit = pd.read_excel(per, 'AIO_引用元')
    cit['テーマID'] = cit['KW'].map(dict(zip(raw['KW'], raw['単位ID'])))
    has = lambda s, b: s.fillna('').str.contains(b, regex=False)
    rows = []
    for t, g in raw.groupby('単位ID'):
        c = cit[cit['テーマID'] == t]
        r = {'テーマID': t, 'テーマ名': names.get(t, t), 'AIOを取った語': len(g)}
        for p in pids: r[f'本文で言及：{prods[p]}'] = int(has(g['言及ブランド'], biz['brand_patterns'][p]).sum())
        if biz.get('other_brands_regex'):
            r['本文で言及：その他のブランド'] = int(g['言及ブランド'].fillna('').str.contains(biz['other_brands_regex']).sum())
        r['引用元の数'] = len(c)
        for p in pids:
            n = int(has(c['タイトルに出るブランド'], biz['brand_patterns'][p]).sum())
            if p == own: n += int((c['自社'] == '○').sum())
            r[f'引用元：{prods[p]}'] = n
        r['引用元の上位ドメイン'] = '／'.join(c['ドメイン'].value_counts().head(3).index)
        rows.append(r)
    aio = pd.DataFrame(rows) if rows else pd.DataFrame([{'テーマID': '', 'テーマ名': 'ペルソナCEPにAIO（AIO_RAW）がないため集計していない'}])

    # 照合の下ごしらえ（参考）
    told = lambda p, t: any(t in str(x).split('／') for x in parts[parts['商品ID'] == p]['テーマID'])
    lp_p = set(parts['商品ID'])
    m = []
    for _, r in st.iterrows():
        t = r['テーマID']
        for p in pids:
            s, w = r[p], told(p, r['テーマID'])
            if p not in lp_p: k = '（公式LPなし・モールのみ）' if s == 'あり' else ('仕様なし' if s == 'なし' else '要確認（仕様が不明）')
            elif s == 'あり': k = '仕様あり・伝えている' if w else '仕様あり・伝えていない'
            elif s == 'なし': k = '仕様なし'
            else: k = '要確認（仕様が不明）'
            m.append({'テーマID': t, 'テーマ名': names.get(t, t), '規模（CEPの検索数）': size.get(t, ''), '商品ID': p,
                      'ブランド': prods[p], '仕様': s, 'LPで伝えている': '○' if w else '', '分類（参考）': k, '根拠': r['根拠']})
    mt = pd.DataFrame(m)
    ow = mt[mt['商品ID'] == own].copy()
    comp = mt[mt['商品ID'] != own].groupby('テーマID')['仕様'].apply(lambda s: (s == 'あり').sum())
    ow['競合で仕様ありの社数'] = ow['テーマID'].map(comp)
    ow['競合も応えていない'] = ow.apply(lambda r: '○' if r['仕様'] == 'あり' and r['競合で仕様ありの社数'] == 0 else '', axis=1)

    # 土台：パーツDB（画像つき）の workbook を受け取る
    cap = {}; orig = openpyxl.Workbook.save
    openpyxl.Workbook.save = lambda self, path: cap.__setitem__('wb', self)
    try: BLD.main(spec_p, dict_p, elem_p, out)
    finally: openpyxl.Workbook.save = orig
    wb = cap['wb']

    src = openpyxl.load_workbook(pdb)
    for ws0 in src.worksheets:
        ws1 = wb.create_sheet(ws0.title)  # 名前は商品DBのまま（lm-usp-match がそのまま読む）
        for row in ws0.iter_rows(values_only=True): ws1.append(list(row))
        for c in ws1[1]: c.font, c.fill = H, FILL
        for i in range(1, ws1.max_column + 1): ws1.column_dimensions[get_column_letter(i)].width = 18
        ws1.freeze_panes = 'A2'

    if biz.get('mall'):
        mrows = []
        for r in biz['mall']:
            w, cat = title_words(r['商品名'], dic)
            mrows.append({k: r.get(k, '') for k in ['LP_ID', '商品ID', 'ブランド', 'モール', 'URL', '商品名']}
                         | {'商品名の言葉（辞書）': w, '言葉の区分': cat}
                         | {k: r.get(k, '') for k in ['サムネイル', '価格', '実績', 'レビュー', '注意書き', '気づき']})
        add(wb, 'モール_最小分析', pd.DataFrame(mrows))
    add(wb, '照合の下ごしらえ_自社', ow)
    add(wb, '照合の下ごしらえ_全社', mt)
    add(wb, '第三者_AIO', aio)
    add(wb, 'メッセージ_LPパーツ', parts)
    add(wb, '仕様_テーマ別', st.assign(テーマ名=st['テーマID'].map(names)))
    readme = [('このファイル', '事業者側DB。仕様（商品DB）・メッセージ（LPパーツDB）・モール・第三者（AIO）を1本にしたもの'),
              ('仕様', '「引き継ぎ情報」「一覧」〜「定義」は lm-product-db の pdb.py の出力そのもの（シート名も同じ）。「仕様_テーマ別」はテーマごとの仕様の有無（人が商品DBの値から判定）'),
              ('メッセージ', '「パーツDB_L..」（切り抜き画像つき）と比較シートは build_lp_parts_db.py の出力そのもの。公式のLP・商品ページだけを対象にする'),
              ('モール', '「モール_最小分析」。モールの商品ページはパーツに区切らず、商品名の言葉・サムネイル・価格・実績・レビュー・注意書きを1ページ1行で持つ'),
              ('第三者', '「第三者_AIO」。ペルソナCEPの AIO_RAW・AIO_引用元 をテーマ別に集計（追加の取得なし）'),
              ('照合の下ごしらえ', '仕様の有無×LPで伝えているかの参考分類。最終の判定と訴求は lm-usp-match で行う'),
              ('テーマID', 'ペルソナCEPのC（CEP）・S（選び方・手段の入口）')] + [tuple(x) for x in biz.get('readme', [])]
    add(wb, '事業者側DB_説明', pd.DataFrame(readme, columns=['項目', '内容']), first=True)
    wb.save(out); print('saved', out)
    print(ow[['テーマID', 'テーマ名', '仕様', 'LPで伝えている', '分類（参考）', '競合も応えていない']].to_string(index=False))


if __name__ == '__main__':
    if len(sys.argv) != 8: print(__doc__); sys.exit(1)
    main(*sys.argv[1:])
