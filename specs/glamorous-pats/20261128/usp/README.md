# グラマラスパッツ 照合と訴求（2026-11-28・プロセス3 lm-usp-match）

- テーマ：C01・C02・C03・S01・S03・C04・S04・S05・S06・C05・C06（上位10＋C06産後、ユーザー判断）
- 記入：conditions.tsv（条件26）・judgments.tsv（判定102）・axes.tsv（訴求ポイント17）。共通の条件（_P・_R・_O）はスクリプトが足す
- product_db.xlsx：商品DB（../product_db.xlsx と同じもの）
- 出力：lm-cases の cases/glamorous-pats/p3/照合_訴求_グラマラスパッツ_20261128.xlsx
- kit：lm_kit release/v2026.11.28（usp_match 2026.11.26-usp4）

作り直し（lp-captures の直下で。lmkit は lm_kit の release/v2026.11.28 から取る）:
```
python3 -I tools/build_business_db.py specs/glamorous-pats/20261128/product_db.xlsx <ペルソナCEP.xlsx> specs/glamorous-pats/20261128/lp_parts.json <dictionary-jp>/categories/compression-leggings/dict.json <dictionary-jp>/common/lp_elements.json specs/glamorous-pats/20261128/biz.json <事業者側DB.xlsx>
python3 -I -W ignore lmkit/usp_match/match.py <事業者側DB.xlsx> <共通ブリーフ.xlsx> specs/glamorous-pats/20261128/usp <照合_訴求.xlsx>
python3 -I tools/usp_flow4.py <照合_訴求.xlsx>
```
確認：2026-11-28 に上の手順で作り直し、引き継ぎ情報以外の全シートが送ったExcelと一致した。

限界：
- 価格はベルミスの価格・自社の単品価格が未確認のため、共通の条件の価格はすべて不明
- オファーはLPのオファー欄の文から判定。自社は「30日間サイズ交換」、ベルミスは「サイズ交換保証100日」（11/2〜11/29のキャンペーン、単品以外）で、ベルミスが○・自社が△
- S06（色）は自社の色展開の表示がないため見送り。S03・C04・C06は実績の後押しの訴求を置かない（C04は痩身、C06は妊娠中の表現のリスクのため）
