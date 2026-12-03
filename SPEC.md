# 過去の出来事データ（spotnow のアーカイブ）

data/events/<slug>.json に1つの出来事を1ファイルで置く（JSON オブジェクト）。

{
  "slug": "2024-05-11-aurora-hokkaido",        // 日付-英小文字
  "date": "2024-05-11",                        // 日本時間の日付
  "title": "北海道で低緯度オーロラ",              // 短い見出し（自分の言葉）
  "category": "aurora|eclipse|meteor|comet|diamond-fuji|sunrise|fuji|volcano|snow|typhoon|fireworks|crowd|sakura|other",
  "summary": "2〜3文。何が起きたか・なぜ珍しいか。自分の言葉で。数字は出典にあるものだけ。",
  "sources": ["出典URL（気象庁・天文台・報道など）"],
  "clips": [{
    "videoId": "jpsZJLEfsr0",
    "channel": "ウェザーニュース",
    "videoTitle": "…",
    "t": 2460,                                  // 見どころの開始秒
    "url": "https://www.youtube.com/watch?v=jpsZJLEfsr0&t=2460s",
    "what": "その時刻に何が映っているか（自分で画像を見て書く）",
    "verified": "storyboard" ,                  // storyboard=プレビュー画像で自分の目で確認 / chapter=配信者のチャプターのみ
    "wasLive": true, "views": 1373074, "camera": "名寄市立天文台の高感度カメラ（北海道名寄市）",
    "lat": 44.35, "lng": 142.46                 // わかる範囲で
  }],
  "share": "SNS に出すときの一言（60字程度、自分の言葉）"
}

## 道具
tools/yt.py
- `python3 yt.py search "<語>"` 検索
- `python3 yt.py info <videoId>` 情報・チャプター・配信の開始終了
- `<venv>/bin/python yt.py sheet <videoId> <out.png> [開始秒] [終了秒]` プレビュー一覧画像（時刻つき）。Read で画像を見て、映っている時刻を確かめる。範囲を絞ると細かく見られる。
  venv: /private/tmp/claude-501/-Users-noriknu--orca-bots-bot-2/815b7461-810c-4f0b-a50e-c34694a5b06b/scratchpad/venv（Pillow 入り）

## 基準
- 必ず実在の YouTube 動画で、info の playable が OK のもの。見どころの時刻は sheet の画像を自分で見て確かめる（チャプターだけなら verified=chapter と書く）。確かめられないものは載せない。
- ライブ配信のアーカイブ（wasLive=true）や、定点カメラ・天文台・公式の配信を優先。切り抜きの転載・まとめ動画は使わない。
- 人の被害が映るもの（地震・津波・事故の被害、けが人）は載せない。噴火・大雪・台風は景色として映っているものだけ。
- 1つの出来事に clips は1〜3本。
