# イオレGPUサーバー 事業者側DB（2026-12-02・プロセス3）

- 比べる商品：自社イオレ GPUサーバー（L01）／KLab GPU AIクラウド（L02）／ゼロフィールド Minerfield（L03）。確認①でユーザーが決定
- lp_parts.json：公式LP3本・パーツ35（L01 15、L02 10、L03 10）。themes は ペルソナCEP_イオレGPUサーバー_20261202 のテーマID
- biz.json：商品・テーマ別の仕様の有無
- product_db.xlsx：商品DB（lmkit product_db 2026.11.26-pdb3）。入力は conf/（items.tsv・case.tsv・入力.xlsx）
- 画像：captures/iore-gpu-server/20261202/（ユーザーが渡した全画面スクリーンショット。イオレは2812×29984の高解像度版、フォームのメールアドレスは塗りつぶし）

取得：Firecrawl未接続のため、本文はWebFetch（要約の形で返る）、画像はユーザー提供。取得手段は本文由来＝「Web検索」、画像から読んだ値＝「手入力」と記録した。

作り直し（リポジトリの直下で）:
```
python3 -I lmkit/product_db/pdb.py <基本DB.xlsx> <ペルソナCEP.xlsx> specs/iore-gpu-server/20261202/conf specs/iore-gpu-server/20261202/product_db.xlsx specs/iore-gpu-server/20261202/conf/入力.xlsx
python3 -I tools/build_business_db.py specs/iore-gpu-server/20261202/product_db.xlsx <ペルソナCEP.xlsx> specs/iore-gpu-server/20261202/lp_parts.json <dictionary-jp>/categories/gpu-server-tax/dict.json <dictionary-jp>/common/lp_elements.json specs/iore-gpu-server/20261202/biz.json <出力.xlsx>
```
限界：イオレ・ゼロフィールドの画像はFV（メインビジュアル）が写っておらず本文で補った。KLabはアニメーションが読み込まれず多くのパーツが薄く、本文で補った（シミュレーションの税金の数値は読み取りの確度が低い）。
