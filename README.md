# spotnow-archive

日本のライブカメラに映った「過去の出来事」の記録。オーロラ、月食、ダイヤモンド富士、噴火、大雪、年越し、花火など。
映像はコピーせず、YouTube の配信アーカイブへの**時刻つきリンク**で示す。spotnow.net のサイトと SNS の元データ。

- `data/events/<slug>.json` 1つの出来事（形式は SPEC.md）
- `data/index.json` 一覧（`python3 tools/validate.py` で作り直す）
- `backlog.json` これから記録する候補
- `tools/yt.py` YouTube の検索・情報・プレビュー一覧（時刻の確認用）
- `tools/post_bsky.py` Bluesky への投稿

毎日の自動化で、前日の出来事と候補から記録を足していく。
