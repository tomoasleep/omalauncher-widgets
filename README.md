# omalauncher-widgets

Omalauncher 用に自作した OWL のアプリ・ウィジェット・壁紙をまとめたリポジトリです。

## 収録しているもの

| 種類 | 名前 | ファイル | 説明 |
| --- | --- | --- | --- |
| アプリ | folder manager | `apps/tomoasleep/folder-manager/app.owl` | ホーム画面の simple-folder ウィジェットを一覧して、追加・名前の変更・削除・ベースからの更新ができるアプリ |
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
- 壁紙: `wallpapers/<author>/<name>/wallpaper.owl`

## ライセンス

MIT — [LICENSE](LICENSE) を参照してください。
