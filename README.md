# lp-captures

Firecrawl で撮った LP のスクリーンショットを、Claude の作業環境から storage.googleapis.com に直接アクセスせずに受け取るための非公開リポジトリ。

## 使い方

1. `requests/<案件名>/<YYYYMMDD>/<名前>.txt` に、Firecrawl が返した画像URLを1行で書いて main に push する
   - 案件名・名前は英数字と `-` `_` のみ（例：`requests/prior/20261124/allinone-lp.txt`）
2. GitHub Actions（fetch-capture）が画像を取得し、`captures/<案件名>/<YYYYMMDD>/<名前>.png` に保存して、依頼ファイルを消す
3. `git pull` で画像を受け取る。結果は `logs/<日付>.log` に OK / REJECT / FAIL で残る

## 安全のための制限（Actions 側で強制）

- 取得するのは `https://storage.googleapis.com/firecrawl-scrape-media/` で始まるURLだけ
- リダイレクトは追わない、https のみ、40MBまで
- 中身が PNG / JPEG / WebP の画像でなければ保存しない
- 案件名・名前・日付の形式が違う依頼は取得せずに捨てる

## 保存期間

- cleanup が毎日、日付フォルダが90日より前の画像とログを削除する
