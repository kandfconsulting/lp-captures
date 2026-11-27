# グラマラスパッツ 事業者側DB（2026-11-27）

- lp_parts.json：公式ページ4本（L01 自社LP／L02 ベルミス／L03 レグエース／L04 メディキュット商品ページ）のパーツ60。themes はペルソナCEPのテーマID（C08はユーザー判断で対象外）
- biz.json：商品・テーマ別の仕様の有無
- product_db.xlsx：商品DB（lmkit product_db 2026.11.26-pdb3 の出力）
- 画像：captures/glamorous-pats/20261127/（90日で消える）

作り直し（リポジトリの直下で）:
```
python3 -I tools/build_business_db.py specs/glamorous-pats/20261127/product_db.xlsx <ペルソナCEP.xlsx> specs/glamorous-pats/20261127/lp_parts.json <dictionary-jp>/categories/compression-leggings/dict.json <dictionary-jp>/common/lp_elements.json specs/glamorous-pats/20261127/biz.json <出力.xlsx>
```
限界：ベルミスLPは3,400〜7,000pxの画像が読み込まれていない。自社LPの全画面画像は65,000pxで切れている。
