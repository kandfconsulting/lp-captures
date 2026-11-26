# レピールまめ鉄（2026-11-26）

## ファイル
- `biz.json`：事業者側DBの設定（商品・LP・モールの最小分析・テーマ別の仕様の有無）
- `lp_parts_nomall.json`：公式のLP・商品ページだけのパーツ（L01 19・L02 8）。**事業者側DBはこちらから作る**
- `lp_parts.json`：モールの商品ページ（L03・L04）もパーツに区切った版。照合には使わない（モールは最小分析だけで見る方針）
- `product_db.xlsx`：商品DB（lm-product-db の pdb.py の出力。lmkit 2026.11.26-pdb3）
- `usp/conditions.tsv`・`usp/judgments.tsv`・`usp/axes.tsv`：lm-usp-match の記入（全25テーマ・条件53・判定234・訴求42本。共通の条件はスクリプトが足す）

## 作り直す手順
リポジトリの直下で実行する（パーツの画像を captures/ から読むため）。dictionary-jp を `/home/claude/dictionary-jp` に、lmkit_2026.11.26.zip（usp_match/VERSION が 2026.11.26-usp4）を作業フォルダに展開しておく。ペルソナCEP と共通ブリーフは11/26版を使う。

```
python3 -I tools/build_business_db.py specs/mametetsu/20261126/product_db.xlsx ペルソナCEP.xlsx \
  specs/mametetsu/20261126/lp_parts_nomall.json /home/claude/dictionary-jp/categories/iron-supplement/dict.json \
  /home/claude/dictionary-jp/common/lp_elements.json specs/mametetsu/20261126/biz.json 事業者側DB.xlsx
python3 -I -W ignore lmkit/usp_match/match.py 事業者側DB.xlsx 共通ブリーフ.xlsx specs/mametetsu/20261126/usp 照合_訴求.xlsx
python3 -I tools/usp_flow4.py 照合_訴求.xlsx
```

## 確認済みのこと
- この手順で、照合_訴求_レピールまめ鉄_20261126.xlsx（引き継ぎ情報以外の全シート）と同じ値が出る
- 作り直した事業者側DBで、前回の上位10テーマの照合（判定160・条件30・訴求13）が同じ値で出る
- 価格：判定は定期2回目以降。初回は参考（利用者の確認：両方を並べる）。usp4 では match.py が並べる
- オファー（_O）：usp4 で共通の条件に戻した。弱みのある7テーマ（S01・S05・S06・S04・S11・C11・S14）に試しやすさ・保証の訴求を足した
- モールのページで最小分析の範囲に出ない情報は不明のまま（利用者の確認）
