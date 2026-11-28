# グラマラスパッツ 事業者側DB（2026-11-28・プロセス3）

- 比べる商品：自社グラマラスパッツ（L01、2026-11-27の取得物を使う）／ベルミス スリムウォーマーヒートプラス（L02、AIOで引用されたLP）
- lp_parts.json：公式LP2本・パーツ58（L01 35、L02 23）。themes は ペルソナCEP_グラマラスパッツ_20261128 のテーマID（C01〜C07・S01〜S06）に付け直した
- biz.json：商品・テーマ別の仕様の有無
- product_db.xlsx：商品DB（lmkit product_db 2026.11.26-pdb3）。入力は conf/（items.tsv・case.tsv・入力.xlsx）
- 画像：captures/glamorous-pats/20261127/own_lp.png、captures/glamorous-pats/20261128/belmise_swh.png（90日で消える）

作り直し（リポジトリの直下で）:
```
python3 -I lmkit/product_db/pdb.py <基本DB.xlsx> <ペルソナCEP.xlsx> specs/glamorous-pats/20261128/conf <商品DB.xlsx> specs/glamorous-pats/20261128/conf/入力.xlsx
python3 -I tools/build_business_db.py specs/glamorous-pats/20261128/product_db.xlsx <ペルソナCEP.xlsx> specs/glamorous-pats/20261128/lp_parts.json <dictionary-jp>/categories/compression-leggings/dict.json <dictionary-jp>/common/lp_elements.json specs/glamorous-pats/20261128/biz.json <出力.xlsx>
```
限界：ベルミスLPは waitFor 10秒でも19,600px以降の画像の大半が読み込まれず、L02-14〜23は本文の画像の代替テキストから書いた（yは目安）。ベルミスの価格は画像の中のため未確認。自社LPの画像は65,000pxで切れ、単品価格は未確認。
