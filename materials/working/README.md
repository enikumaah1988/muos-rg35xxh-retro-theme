# RETRO 素材パック v0.3
対象: RG35XX H / MustardOS 2606.0 Andromeda / 640×480。
これはインストール用テーマではなくCodexへの素材引き渡し用。
MONOを変更せず、標準テーマ機能のみで新規RETROを作成する。

## 素材
- bootlogo.bmp: 24bit RGB BMP、640×480
- reboot.png / shutdown.png: 640×480、状態文字付き
- screensaver.mp4: H.264、640×480、30fps、3.2秒、無音。順次フェード。ループはプレイヤー側で設定。
- screensaver_preview.gif: 確認専用。screensaver.png: 静止画代替。
- glyph/muxlaunch/*.svg: 公式Glyph Galleryの8ファイル名に準拠した100×100素材。通常状態の原画。選択状態は標準グリッドの枠で表示し、独立した色変更が非対応なら要求しない。
- image/wall/muxlaunch.png: 4色マーク付き背景。ヘッダーが背景を覆う場合は標準schemeの透明度で調整可能か確認する。
- generate.py: 再生成用（Python/Pillow/FFmpeg/DejaVu Sansが必要、フォントは同梱しない）。

## デザイン
背景 #151515、スクリーンセーバー背景 #080808。緑 #729186、黄 #B39B66、赤 #9C6969、青 #76839C。起動系タイル52px、間隔22px。メニュー横4列×縦2行、日本語ラベルはOSで描画。電池はGlyph Only。通常緑、充電黄、低残量赤。独自電池glyphを利用し、%重ね表示なし。

## Codexへの実装依頼
実機の2606.0と既存テーマの構成を確認し、新規RETROを標準テーマとして実装。公式仕様では [grid] COLUMN_COUNT / ROW_COUNT、glyph/muxlaunch、壁紙PNG、動画MP4、電池の状態別色が利用可能。既存MONOおよび共通overrideを上書きしない。再起動・終了画像の実際の参照先、動画スクリーンセーバーの参照先・ループ、SVGの色保持とグリッド表示を実機の実装に照合する。未対応の場合は標準機能で代替し報告する。フロントエンド・カーネル改造は禁止。日本語ラベル、全8機能、選択枠、時刻、電池、Wi-Fiの表示と操作性を実機で確認する。充電専用画面やサブメニュー専用素材は今回対象外。

参考: https://muos.dev/themes/structure ; https://muos.dev/themes/images ; https://muos.dev/themes/glyphs ; https://muos.dev/themes/scheme ; https://muos.dev/release/current/2606_0

## v0.2 追加ヘッダー素材
公式 Glyph Gallery のファイル名に準拠した26 SVG（通常電池11、充電電池11、Wi-Fi 2、Bluetooth 2）。白単色・透過背景で標準の再着色を利用する。充電時は稲妻部分の空間を確保するため残量バー中央に隙間を設けた。generate_header.py で再生成できる。

設定断片 header_scheme.ini を既存schemeへマージする（全体の置換は禁止）。Glyph Only を選択する。Wi-Fi/Bluetooth の非接続色は #666666、接続色は #76839C とした。サイズ・表示順・実際の残量段階・再着色は実機で確認。充電専用画面は追加しない。MONOへの変更は禁止。

## v0.3 サブメニューと共通素材（この節が以前の対象外記述に優先）
- catalogue_candidates/Folder/grid: 機種別35種＋default。公式Catalogue名に合わせた候補。実機のcore.json・ROMフォルダ名と照合すること。
- catalogue_candidates/Application/grid: アプリ7種＋default。実機スクリプトのICON値と照合すること。
- glyph/muxconfig, muxinfo, muxconnect, muxoption: 公式Galleryで確認できた設定・情報・接続・ゲーム詳細の43種。未作成の深い階層は標準glyphにフォールバックする。
- glyph/footer: 公式名10種。標準操作割当を変更しない。
- catalogue_candidates/box_default.png: 画像未取得時の代替候補。
- design_only/dialogue: 4種の原画。任意のダイアログアイコン差し替え用の標準フックは未確認。直接配置しない。実装は標準ダイアログのscheme配色のみ。
- catalogue_preview.png: 実際のPNG素材の一覧。
- 日本語フォント: 現行muOSの日本語用標準フォントを維持する。独自フォントバイナリは同梱しない。文字サイズで調整し、欠字を実機確認。

### 安全な実装条件
共有CatalogueはMONOにも影響しうる。候補素材は自動インストールしない。既存画像の上書き禁止。RETRO専用の切替機構が標準で使えるか確認し、無理なら既存共有画像を維持し、ユーザーの判断を仰ぐ。メタデータ取得は別タスク。
グリッドは横4列×縦2行、ゲームのあるフォルダはリストを維持する。アプリのグリッド対応は実機で確認し、非対応なら標準リスト。設定・情報はリスト。ゲーム一覧は左約370px、7件を目標、右に既存box art。設定値は既存テーマと公式仕様を照合し、全画面共通のグリッド化はしない。
参照: https://muos.dev/themes/assets ; https://muos.dev/installation/catalogue ; https://muos.dev/themes/fonts ; https://muos.dev/themes/glyphs ; https://muos.dev/themes/scheme
