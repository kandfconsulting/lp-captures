# lp-captures

Firecrawl で撮った LP のスクリーンショットを、Claude の作業環境から storage.googleapis.com に直接アクセスせずに受け取るための非公開リポジトリ。

## 索引

`INDEX.md` に、案件・日付ごとに画像と specs の有無、パーツ分解したLPのブランド・URL・撮影日をまとめている。main への push のあとと毎日、GitHub Actions（index）が `tools/build_index.py` で作り直す（手で直さない）。

## 使い方

1. `requests/<案件名>/<YYYYMMDD>/<名前>.txt` に、Firecrawl が返した画像URLを1行で書いて main に push する
   - 案件名・名前は英数字と `-` `_` のみ（例：`requests/prior/20261124/allinone-lp.txt`）
2. GitHub Actions（fetch-capture）が画像を取得し、`captures/<案件名>/<YYYYMMDD>/<名前>.png` に保存して、依頼ファイルを消す
3. `git pull` で画像を受け取る。結果は `logs/<日付>.log` に OK / REJECT / FAIL で残る
4. 元データを画像の隣に保存する：`python3 tools/save_source.py captures/<案件名>/<YYYYMMDD>/<名前> --brand <ブランド> --url <LPのURL> --page <ページ名> --page-type <種類> --md <Firecrawlのmarkdownを書いたファイル>`
   - `<名前>.source.json`（ブランド・ページ・URL・ページの種類・撮影日・本文の場所）と `<名前>.md`（ページの本文）ができる。html も残すときは `--html`
   - Firecrawl の取得は formats に markdown を入れておく（追加のクレジットはかからない）
   - 2026-12-05 より前の画像は `--backfill` で specs の lp_parts から出どころだけを付けた（本文はない）

## 安全のための制限（Actions 側で強制）

- 取得するのは `https://storage.googleapis.com/firecrawl-scrape-media/` で始まるURLだけ
- リダイレクトは追わない、https のみ、40MBまで
- 中身が PNG / JPEG / WebP の画像でなければ保存しない
- 案件名・名前・日付の形式が違う依頼は取得せずに捨てる

## 保存期間

- 制限なし（2026-12-05 利用者が決定。以前の90日で消す cleanup はやめた）。画像は消さない
- 撮影日は captures/<案件>/<日付>/ の日付。INDEX.md の「撮影日」と、LPごとの表（ブランド・URL・画像・撮影日）で分かる

## LPパーツDB（スキル lp-parts-db）の道具

- `tools/blank_check.py`：全画面スクリーンショットの空白（ほぼ単色が200px以上続く部分）を調べて `<画像>.blank.json` に書く。空白が2割を超えたら終了コード3（撮影の失敗とみなす）
- `tools/pdf_to_png.py`：手動で保存したLPのPDFを、幅440pxの縦長PNG 1枚にする（Firecrawlで空白が2割を超えたときの撮り直し用）
- `tools/ruler.py`：全画面スクリーンショットに目盛りを入れて分割し、パーツの境目（上端・下端のpx）を決める。`<画像>.blank.json` があれば空白を省いて灰色の帯にする（目盛りは元画像のpxのまま）
- `tools/contact_sheet.py`：切り抜き画像を一覧にして、境目のずれを確かめる
- `tools/build_lp_parts_db.py`：`specs/<案件>/<日付>/lp_parts.json` から LPパーツDB（Excel）を作る。消費者の言葉は dictionary-jp のカテゴリ辞書、分類は dictionary-jp の `common/lp_elements.json` を読む
- `specs/`：案件ごとのパーツ分解の結果（JSON）。Excel を作り直すときの元データ
- 例：`specs/prior/20261124/lp_parts.json`（プリオール特設LPとグレイスワン商品ページ、32パーツ）

## 事業者側DB・照合（スキル lm-business-db・lm-usp-match）の道具

- `tools/build_business_db.py`：商品DB・ペルソナCEP・公式LPだけのパーツ（`lp_parts_nomall.json`）・biz.json から事業者側DB（Excel）を作る
- `tools/usp_biz_sheet.py`：lm-usp-match の記入用シートに、テーマ別のLPパーツ・AIO・モールの行を足す
- `tools/usp_flow4.py`：照合の出力に基本フローの4分類（守る／すぐ打てる／商品課題／差別化の余地）を足す
- `tools/usp_price_both.py`：価格を「両方を並べる」で見るとき、判定（定期2回目以降）のほかに初回の1日あたりを参考として並べる。usp_flow4.py のあとに実行する
- `tools/cep_reach.py`：CEP・選び方ごとのブランド到達率をペルソナCEPに足す
- 例：`specs/mametetsu/20261126/`（レピールまめ鉄。作り直しの手順は同じフォルダの README.md）
