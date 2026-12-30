# omalauncher-widgets

Omalauncher 用に自作した OWL のアプリ・フェイス・ウィジェット・壁紙をまとめたリポジトリです。

## 収録しているもの

| 種類 | 名前 | ファイル | 説明 |
| --- | --- | --- | --- |
| アプリ | folder manager | `apps/tomoasleep/folder-manager/app.owl` | ホーム画面の simple-folder ウィジェットを一覧して、追加・名前の変更・削除・ベースからの更新ができるアプリ |
| フェイス | Tech Feed | `faces/tomoasleep/tech-feed/face.owl` | Qiita・Zenn・Publickey の記事をまとめて読めるホーム画面フェイス |
| フェイス | Dashboard | `faces/tomoasleep/dashboard/face.owl` | 時計・月齢・天気・カレンダー・音楽プレイヤー・Qiita 記事をまとめたダッシュボードフェイス |
| ウィジェット | sparkDash | `widgets/tomoasleep/sparkdash/widget.owl` | sparkDash の GPU 温度・LLM 速度・トークン使用量を表示するウィジェット |
| ウィジェット | Bambu Lab | `widgets/tomoasleep/bambu-lab/widget.owl` | LAN 接続した Bambu Lab プリンターの印刷状態を表示するウィジェット |
| 壁紙 | Moonlit Lake | `wallpapers/tomoasleep/moonlit-lake/wallpaper.owl` | 月明かりの湖。水面に月の光が揺らめくアニメーション壁紙 |

## 使い方

### アプリ: folder manager

`~/.config/omalauncher/widgets/folder-manager.owl` にコピーし、`add-folder.sh` を `~/.local/share/omalauncher/simple-folders/add-folder.sh` に置いて実行権限を付けます。

```sh
cp apps/tomoasleep/folder-manager/app.owl ~/.config/omalauncher/widgets/folder-manager.owl
mkdir -p ~/.local/share/omalauncher/simple-folders
cp apps/tomoasleep/folder-manager/add-folder.sh ~/.local/share/omalauncher/simple-folders/add-folder.sh
chmod +x ~/.local/share/omalauncher/simple-folders/add-folder.sh
```

`jq` が必要です（`pacman -S jq`）。

### フェイス: Tech Feed / Dashboard

`~/.config/omalauncher/widgets/` にコピーし、`~/.config/omalauncher/home/layout.toml` で指定します。どちらも `python` と `ca-certificates` が必要です。

```sh
cp faces/tomoasleep/tech-feed/face.owl ~/.config/omalauncher/widgets/tech-feed.owl
cp faces/tomoasleep/dashboard/face.owl ~/.config/omalauncher/widgets/dashboard.owl
```

```toml
[[page]]
face = "tech-feed.owl"

[[page]]
face = "dashboard.owl"
```

### ウィジェット: sparkDash

`~/.config/omalauncher/widgets/sparkdash.owl` にコピーします。`curl` と `jq` が必要です（`pacman -S curl jq`）。

```sh
cp widgets/tomoasleep/sparkdash/widget.owl ~/.config/omalauncher/widgets/sparkdash.owl
```

タイルをタップして設定画面を開き、Linux から到達できる sparkDash の URL（Tailscale Serve・リバースプロキシ・SSH トンネルなど）を入力します。

### ウィジェット: Bambu Lab

`~/.config/omalauncher/widgets/bambu-lab.owl` にコピーし、`bambu_status.py` を `~/.config/omalauncher/widgets/bambu_status.py` に置きます。`python` と `python-paho-mqtt` が必要です（`pacman -S python python-paho-mqtt`）。

```sh
cp widgets/tomoasleep/bambu-lab/widget.owl ~/.config/omalauncher/widgets/bambu-lab.owl
cp widgets/tomoasleep/bambu-lab/bambu_status.py ~/.config/omalauncher/widgets/bambu_status.py
```

タイルをタップして設定を開き、プリンターの IP アドレス・シリアル番号・LAN アクセスコードを入力します。設定は `~/.config/bambu-tile/printer.json` に保存されます。

### 壁紙: Moonlit Lake

`~/.config/omalauncher/widgets/wallpaper-moonlit-lake.owl` にコピーし、`~/.config/omalauncher/style/style.toml` で指定します。

```sh
cp wallpapers/tomoasleep/moonlit-lake/wallpaper.owl ~/.config/omalauncher/widgets/wallpaper-moonlit-lake.owl
```

```toml
# ホーム画面に使う場合
wallpaper = "wallpaper-moonlit-lake.owl"
# ロック画面に使う場合
lock-wallpaper = "wallpaper-moonlit-lake.owl"
```

## 構成

[omarchy-widgets](https://github.com/SimonSchubert/omarchy-widgets) ストアと同じ配置にしてあります。

- アプリ: `apps/<author>/<name>/app.owl`
- フェイス: `faces/<author>/<name>/face.owl`
- ウィジェット: `widgets/<author>/<name>/widget.owl`
- 壁紙: `wallpapers/<author>/<name>/wallpaper.owl`

## ライセンス

MIT — [LICENSE](LICENSE) を参照してください。
