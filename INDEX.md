# lp-captures 索引（2026-12-05 更新）

どこに何があるかだけを書いた一覧です。`python3 tools/build_index.py` で作り直します。手で直さないでください。

## 読み方

| 知りたいこと | 場所 |
|---|---|
| LPの全画面画像 | captures/<案件>/<日付>/ |
| パーツ分解・事業者側DB・照合の元データ | specs/<案件>/<日付>/ |
| 作り直しの手順 | specs/<案件>/<日付>/README.md |
| 言葉・ブランド・検索数 | dictionary-jp の INDEX.md（案件名は下の表の「辞書の案件」） |

## 案件と日付（8）

画像・specs とも消しません（保存期間の制限なし）。撮影日は captures/<案件>/<日付>/ の日付です。

| 案件 | 日付 | 辞書の案件 | 画像 | 撮影日 | specs |
|---|---|---|---|---|---|
| iore-gpu-server | 20261202 | eole-gpu | 3 | 2026-12-02 | LPパーツ・事業者側DB・入力 |
| glamorouspats_20261201 | 20261201 | glamorous-pats | 1 | 2026-12-01 | — |
| glamorous-pats | 20261128 | glamorous-pats | 1 | 2026-11-28 | LPパーツ・事業者側DB・照合・入力 |
| glamorous-pats | 20261127 | glamorous-pats | 5 | 2026-11-27 | LPパーツ・事業者側DB・照合 |
| mametetsu | 20261126 | lepeel-mamatetsu | 4 | 2026-11-26 | LPパーツ・事業者側DB・照合 |
| ladire | 20261125 | ladire | 1 | 2026-11-25 | LPパーツ |
| prior | 20261124 | shiseido-prior | 1 | 2026-11-24 | LPパーツ |
| graceone | 20261124 | shiseido-prior | 1 | 2026-11-24 | — |

## LPパーツのLP（16）

案件ごとに、パーツ分解したLPのブランドとURL。元は specs/<案件>/<日付>/lp_parts*.json。

| 案件 | 日付 | LP_ID | ブランド | ページ | URL | 画像 | 撮影日 | パーツ数 |
|---|---|---|---|---|---|---|---|---|
| prior | 20261124 | PR01 | 資生堂 プリオール | 薬用 うるおい美リフトゲル／薬用 リンクル美コルセットゲル n | https://www.shiseido.co.jp/pr/promotion/26aw/allinone/ | captures/prior/20261124/allinone-lp.png | 2026-11-24 | 21 |
| prior | 20261124 | GO01 | コーセーコスメポート グレイスワン | 薬用リンクル リペアジェル | https://www.grace-one.com/product/index.html | captures/graceone/20261124/wrinkle-repair-gel-lp.png | 2026-11-24 | 11 |
| mametetsu | 20261126 | L01 | レピール（自社） | レピールまめ鉄 パウダー | https://lepeelorganics.jp/shop/products/peas-ma-teiki30-2980 | captures/mametetsu/20261126/l01-lepeel.png | 2026-11-26 | 19 |
| mametetsu | 20261126 | L02 | まめラボ | ブランドサイト | https://mamelab.jp/ | captures/mametetsu/20261126/l02-mamelab.png | 2026-11-26 | 8 |
| mametetsu | 20261126 | L03 | まめラボ | 楽天の商品ページ | https://item.rakuten.co.jp/merincosme/mame-lab_1/ | captures/mametetsu/20261126/l03-mamelab-rakuten.png | 2026-11-26 | 23 |
| mametetsu | 20261126 | L04 | 女子のおまもり | Yahoo!の商品ページ | https://store.shopping.yahoo.co.jp/runrun/zz4580481663568rd.html | captures/mametetsu/20261126/l04-withmoon-yahoo.png | 2026-11-26 | 24 |
| ladire | 20261125 | LD01 | ドクターリセラ AQUA VENUS | ラディール（セラム・ジェルクリーム） | https://www.dr-recella.com/cosme/product/aqua-venus/ladire | captures/ladire/20261125/ladire.png | 2026-11-25 | 21 |
| iore-gpu-server | 20261202 | L01 | イオレ（自社） | イオレ AIデータセンター事業 特設LP | https://ai-data-center.eole.co.jp/ | captures/iore-gpu-server/20261202/eole_ai_dc_lp.png | 2026-12-02 | 15 |
| iore-gpu-server | 20261202 | L02 | KLab | KLab GPU AIクラウド 特設LP | https://klabgpu.cloud/ | captures/iore-gpu-server/20261202/klab_gpu_lp.png | 2026-12-02 | 10 |
| iore-gpu-server | 20261202 | L03 | ゼロフィールド | Minerfield 法人節税対応のGPUサーバー 特設LP | https://minerfield.com/lp/gpuserver-tax/ | captures/iore-gpu-server/20261202/zerofield_minerfield_lp.png | 2026-12-02 | 10 |
| glamorous-pats | 20261128 | L01 | グラマラスパッツ（自社） | グラマラスパッツ 特設LP | https://ybl-store.net/lp?u=pnaitr | captures/glamorous-pats/20261127/own_lp.png | 2026-11-27 | 35 |
| glamorous-pats | 20261128 | L02 | ベルミス（競合） | ベルミス スリムウォーマーヒートプラス 特設LP | https://belmise.com/lp?u=belmise_swh3_chat_bc_adcd_2qsrrsfavnn | captures/glamorous-pats/20261128/belmise_swh.png | 2026-11-28 | 23 |
| glamorous-pats | 20261127 | L01 | グラマラスパッツ（自社） | グラマラスパッツ 特設LP | https://ybl-store.net/lp?u=pnaitr | captures/glamorous-pats/20261127/own_lp.png | 2026-11-27 | 35 |
| glamorous-pats | 20261127 | L02 | ベルミス | ベルミス スリムレギンス color+ LP | https://belmise.com/lp? | captures/glamorous-pats/20261127/belmise_lp.png | 2026-11-27 | 5 |
| glamorous-pats | 20261127 | L03 | レグエース | レグエース LP | https://precious-light-store.jp/shopping/lp.php?p=legace | captures/glamorous-pats/20261127/legace_lp.png | 2026-11-27 | 16 |
| glamorous-pats | 20261127 | L04 | メディキュット | 寝ながらメディキュット スパッツ骨盤テーピングEX | https://www.mediqtto.jp/line-up/for-sleep/pelvis_hip/for-sleep-7/ | captures/glamorous-pats/20261127/mediqtto_ex.png | 2026-11-27 | 4 |
