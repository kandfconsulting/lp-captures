# lp-captures 索引（2026-12-05 更新）

どこに何があるかだけを書いた一覧です。`python3 tools/build_index.py` で作り直します。手で直さないでください。

## 読み方

| 知りたいこと | 場所 |
|---|---|
| LPの全画面画像と元データ（出どころ・本文） | captures/<案件>/<日付>/ |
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

## LP画像と元データ（17）

画像ごとの出どころ（ブランド・URL）と本文。元データは画像と同じフォルダの <名前>.source.json・<名前>.md（tools/save_source.py）。

| 案件 | 撮影日 | 画像 | ブランド | ページ | URL | 本文 | パーツ分解 |
|---|---|---|---|---|---|---|---|
| prior | 2026-11-24 | captures/prior/20261124/allinone-lp.png | 資生堂 プリオール | 薬用 うるおい美リフトゲル／薬用 リンクル美コルセットゲル n | https://www.shiseido.co.jp/pr/promotion/26aw/allinone/ | — | specs/prior/20261124/lp_parts.json（PR01） |
| mametetsu | 2026-11-26 | captures/mametetsu/20261126/l04-withmoon-yahoo.png | 女子のおまもり | Yahoo!の商品ページ | https://store.shopping.yahoo.co.jp/runrun/zz4580481663568rd.html | — | specs/mametetsu/20261126/lp_parts.json（L04） |
| mametetsu | 2026-11-26 | captures/mametetsu/20261126/l03-mamelab-rakuten.png | まめラボ | 楽天の商品ページ | https://item.rakuten.co.jp/merincosme/mame-lab_1/ | — | specs/mametetsu/20261126/lp_parts.json（L03） |
| mametetsu | 2026-11-26 | captures/mametetsu/20261126/l02-mamelab.png | まめラボ | ブランドサイト | https://mamelab.jp/ | — | specs/mametetsu/20261126/lp_parts.json（L02） |
| mametetsu | 2026-11-26 | captures/mametetsu/20261126/l01-lepeel.png | レピール（自社） | レピールまめ鉄 パウダー | https://lepeelorganics.jp/shop/products/peas-ma-teiki30-2980 | — | specs/mametetsu/20261126/lp_parts.json（L01） |
| ladire | 2026-11-25 | captures/ladire/20261125/ladire.png | ドクターリセラ AQUA VENUS | ラディール（セラム・ジェルクリーム） | https://www.dr-recella.com/cosme/product/aqua-venus/ladire | — | specs/ladire/20261125/lp_parts.json（LD01） |
| iore-gpu-server | 2026-12-02 | captures/iore-gpu-server/20261202/zerofield_minerfield_lp.png | ゼロフィールド | Minerfield 法人節税対応のGPUサーバー 特設LP | https://minerfield.com/lp/gpuserver-tax/ | — | specs/iore-gpu-server/20261202/lp_parts.json（L03） |
| iore-gpu-server | 2026-12-02 | captures/iore-gpu-server/20261202/klab_gpu_lp.png | KLab | KLab GPU AIクラウド 特設LP | https://klabgpu.cloud/ | — | specs/iore-gpu-server/20261202/lp_parts.json（L02） |
| iore-gpu-server | 2026-12-02 | captures/iore-gpu-server/20261202/eole_ai_dc_lp.png | イオレ（自社） | イオレ AIデータセンター事業 特設LP | https://ai-data-center.eole.co.jp/ | — | specs/iore-gpu-server/20261202/lp_parts.json（L01） |
| graceone | 2026-11-24 | captures/graceone/20261124/wrinkle-repair-gel-lp.png | コーセーコスメポート グレイスワン | 薬用リンクル リペアジェル | https://www.grace-one.com/product/index.html | — | specs/prior/20261124/lp_parts.json（GO01） |
| glamorouspats_20261201 | 2026-12-01 | captures/glamorouspats_20261201/20261201/lp.png | — | — | — | — | — |
| glamorous-pats | 2026-11-28 | captures/glamorous-pats/20261128/belmise_swh.png | ベルミス（競合） | ベルミス スリムウォーマーヒートプラス 特設LP | https://belmise.com/lp?u=belmise_swh3_chat_bc_adcd_2qsrrsfavnn | — | specs/glamorous-pats/20261128/lp_parts.json（L02） |
| glamorous-pats | 2026-11-27 | captures/glamorous-pats/20261127/own_lp.png | グラマラスパッツ（自社） | グラマラスパッツ 特設LP | https://ybl-store.net/lp?u=pnaitr | — | specs/glamorous-pats/20261127/lp_parts.json（L01） |
| glamorous-pats | 2026-11-27 | captures/glamorous-pats/20261127/mediqtto_sleep.png | — | — | — | — | — |
| glamorous-pats | 2026-11-27 | captures/glamorous-pats/20261127/mediqtto_ex.png | メディキュット | 寝ながらメディキュット スパッツ骨盤テーピングEX | https://www.mediqtto.jp/line-up/for-sleep/pelvis_hip/for-sleep-7/ | — | specs/glamorous-pats/20261127/lp_parts.json（L04） |
| glamorous-pats | 2026-11-27 | captures/glamorous-pats/20261127/legace_lp.png | レグエース | レグエース LP | https://precious-light-store.jp/shopping/lp.php?p=legace | — | specs/glamorous-pats/20261127/lp_parts.json（L03） |
| glamorous-pats | 2026-11-27 | captures/glamorous-pats/20261127/belmise_lp.png | ベルミス | ベルミス スリムレギンス color+ LP | https://belmise.com/lp? | — | specs/glamorous-pats/20261127/lp_parts.json（L02） |
