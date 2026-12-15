# RETRO カラーガイドライン

対象はRG35XX H／muOS Andromeda 2606.0／640×480。ここを公開候補の画面配色・素材の色管理の正本とする。Catalogueの46正本・66展開パスを公開候補の基準とする。受領原本と編集用マスクは別途保全する。

## 画面配色

- 基本背景 #151515、文字 #E8E8E8。緑 #729186 は選択、金 #B39B66 はガイド記号・注意、赤 #9C6969 は警告など、青 #76839C は情報・通信の識別に用いる。
- 通常のリストグリフは #A6A8AE。R05 コレクションは #B39B66。R04 ゲームタイトル一覧・R05 コレクション・R06 プレイ履歴の選択背景は #252D29・不透明、緑枠を維持。画面固有の値を共通値より優先する。
- ゲームアート、箱絵、テーマ選択のプレビューは元の色を尊重する。R03 ゲーム機種選択とR04 ゲームタイトル一覧で共有するD-20 C案のフッターは #151515・Alpha 204。R02 メインメニューとR07 アプリ選択のグリフ影は通常・選択とも無効とする。
- Wi-Fi未接続は既存グレー #666666 と感嘆符を使用する。接続済みの記号・色と、Bluetooth・電池の素材は既存仕様を維持する。

## 素材と参照

配置・寸法は[デザイン仕様](design-and-assets.md)、公開素材の割当と生成元は[素材台帳](../materials/catalogue-grid.json)、パッケージの収録パスとSHA-256は[固定台帳](release-package-manifest.json)を参照する。受領原本、編集用正本、展開PNG、比較証跡を分ける。変更時は外周の透過、縮小時の識別性、選択状態のコントラストを確認する。公開範囲は承認された実装用素材に限る。権利調査の記録と正式配布の判断は[第三者権利台帳](third-party-rights.md)を参照する。

## アイデンティティカラー
同じHEXを使用する組では、下表の図柄上の特徴で区別する。HEXは承認済みの固定値とし、色と図柄の読み取りは100px・88pxの両方で確認する。

| 正本 | HEX | 識別の手掛かり | 共通化対象 |
| --- | --- | --- | --- |
| FC | `#96636D` | 十字キーと角形パッド | NES・FDS |
| SFC | `#A6A8AE` | 丸みのあるパッド | SNES |
| N64 | `#858C98` | 3グリップ | — |
| GB | `#B1AFA5` | 縦型本体 | GBC |
| GBA | `#8D7CA8` | 横型本体と突き出した両端 | — |
| NDS | `#A2ADB5` | 二画面 | — |
| Virtual Boy | `#BA6565` | ゴーグルと支持脚 | — |
| Master System | `#AB6963` | 段差のある据置筐体 | — |
| Mega Drive | `#858C98` | 円形カートリッジ部 | Genesis・Mega CD・32X |
| Game Gear | `#656E80` | 横型本体と端の操作部 | — |
| Saturn | `#B1AFA5` | 丸いパッドと6ボタン | — |
| Dreamcast | `#BC895E` | VMU窓付きパッド | — |
| PlayStation | `#A6A8AE` | グリップと左右の操作部 | — |
| PSP | `#858C98` | ワイド画面の携帯機 | — |
| PC Engine | `#BEB4A0` | 小型筐体と前面ポート | CD-ROM²・SuperGrafx |
| PC-98 | `#B3A58C` | CRTとキーボード | — |
| Neo Geo | `#B39B66` | アーケードスティック | Neo Geo CD |
| Neo Geo Pocket | `#659C9C` | 縦型画面と下部ボタン | Color |
| Atari 2600 | `#966E58` | 1本レバー | — |
| Atari 5200 | `#858C98` | レバーとテンキー | — |
| Atari 7800 | `#858C98` | 角形パッドと2ボタン | — |
| Atari Jaguar | `#BA6565` | 曲面パッドとボタン群 | — |
| Atari Lynx | `#858C98` | 横型本体と左右の操作部 | — |
| WonderSwan | `#7B9DB5` | 横型本体と多方向キー | Color |
| MSX | `#B3A58C` | 横長キーボード | — |
| X68000 | `#858C98` | モニターと本体タワー | — |
| DOS | `#729186` | コマンドプロンプト | — |
| Arcade | `#B39B66` | アーケード筐体 | — |

### アプリとフォールバック

| 正本 | HEX | 識別の手掛かり | 共通化対象 |
| --- | --- | --- | --- |
| Archive Manager | `#9C6969` | 保管箱 | — |
| Mustard Terminal | `#729186` | プロンプト | — |
| Task Toolkit | `#76839C` | チェックリスト | — |
| PortMaster | `#B39B66` | 工具箱 | — |
| PPSSPP | `#7B9DB5` | 方向ボタンの配置 | — |
| RetroArch | `#A6A8AE` | 中心コアと4方向ノード | — |
| [GDriveSync](https://github.com/enikumaah1988/muos-rg35xxh-addons/blob/f524c4264537ad2183c8e1702ee74bbb0669de1c/cloud-sync/mvp/glyph/gdrivesync-color.svg) | `#76839C` | クラウドと双方向矢印（Addons原画を84%に縮小、RETRO用角丸タイル） | — |
| Scrappy | `#B39B66` | 画像と虫眼鏡 | — |
| ScummVM | `#929B6C` | 画面とマウスポインター | — |
| Default | `#888888` | 中立色の3点 | — |

## Catalogue画像の仕様

100×100 RGBAを88px相当で表示する。外周は透過、角丸半径17px、線幅5px相当。タイルの内側は基本背景86%と固有色14%の合成とする。

## 追加機種（D-22）と左右端補修
下表の配色・図柄・正規化結果を承認済み。

| 正本 | Catalogueキー | HEX | 配色の根拠 |
| --- | --- | --- | --- |
| Commodore 64 | `Commodore C64` | `#B3A58C` | 初期型のベージュ筐体 |
| Pokémon Mini | `Nintendo Pokemon Mini` | `#729186` | チコリータグリーン |
| Atari 800 | `Atari 800` | `#BEB4A0` | クリーム系筐体 |
| ColecoVision | `ColecoVision` | `#858C98` | 黒・シルバー系筐体 |
| Commodore Amiga | `Commodore Amiga` | `#B1AFA5` | Amiga 500の筐体色 |
| GCE Vectrex | `GCE Vectrex` | `#858C98` | 黒い縦型モニター筐体 |
| Game & Watch | `Handheld Electronic - Game and Watch` | `#B39B66` | ゴールド系筐体 |
| ZX Spectrum | `Sinclair ZX Spectrum` | `#656E80` | 黒い筐体とキーボード。虹の斜線は単色の形状として保持 |

Folderの `ScummVM` はアプリ用ScummVM、`VeMUlator` は親機種Dreamcast、`Sega Pico` はMega Driveの正本を共有する。`NEC PC-FX` は独立した機種として扱い、専用図柄の制作を保留する間は汎用表示を維持する。

[素材台帳](../materials/catalogue-grid.json)は46正本・66展開パス。

## D-19 左右端の補修

SFC・PSP・Game Gear・Saturnの左右端を高解像度原本から復元した補修を採用。既存の色、タイル、中央図柄を維持する。
