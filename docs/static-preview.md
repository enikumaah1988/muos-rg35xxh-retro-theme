# RETRO v0.3の静的プレビュー

RG35XX Hの640×480向けに、起動画面付きパッケージからR01〜R15を生成しました。[共通レンダラーと手順](https://github.com/enikumaah1988/muos-rg35xxh-personal-config/blob/implementation-preparation/docs/preview-guide.md)の `--retro` を使用します。

以下はv0.3由来の確認済み素材と公開用ダミーデータを使った静的プレビューです。標準日本語フォントは描画に使用し、フォント本体は収録していません。

- [R01 起動](previews/R01-boot.png)。専用充電素材がないR15もこの画像を参照します。
- [R02 メイン・選択あり](previews/R02-main-menu.png) · [選択なしの比較用状態](previews/R02-main-menu-unfocused.png)
- [R04 短いタイトル・仮画像あり](previews/R04-game-list.png) · [長いタイトル・仮画像なし](previews/R04-game-list-alternate-focus.png)
- [R12 スクリーンセーバーGIF](previews/R12-screensaver.gif)
- [R13 再起動](previews/R13-reboot.png) · [R14 終了](previews/R14-shutdown.png)

メインの4×2、配色、左384px・7行の一覧、壁紙と4色マークを反映しています。左寄せ時計と4色マークが近接する可能性、長い日本語の省略、右側アート配置はレビュー対象です。壁紙・設定・デザインは変更していません。GIFは3.2秒のMP4から12fpsへ変換した確認用です。実機の描画、動画性能と操作復帰、通常版と起動画面付き版のブート領域への書き込みは実機検証待ちです。

標準フォールバックなど個別の再配布条件を確定できていない画像を含む全量セットと、MONOとの比較画像はローカルに保管しています。
