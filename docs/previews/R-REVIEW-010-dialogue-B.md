# R-REVIEW-010 ダイアログB案

対象は RG35XX H / Andromeda 2606.0 / 640×480 です。[承認コメント](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7458137569)

## 設定

`scheme/global.ini` の `[dialogue]` を更新しました。表のキーには `DIALOGUE_` が付きます。

| キー | 値 |
| --- | --- |
| BACKGROUND / BACKGROUND_ALPHA | `202020` / 255 |
| BORDER / BORDER_ALPHA | `555555` / 255 |
| TITLE / CONTENT | `E8E8E8` / `E8E8E8` |
| OPTION | `151515` |
| SELECTION / SELECTION_ALPHA | `729186` / 255 |
| RADIUS_MAIN / RADIUS_SELECTED | 10 / 6 |
| DIM_ALPHA | 128 |

標準描画では選択行に `OPTION` の文字色と `SELECTION` の背景色を使用し、非選択行は `CONTENT` の文字色と透明な背景を使います。枠色はタイトル下・説明下・操作ガイド前の区切りにも適用されます。画面別スキームの上書きは収録されていません。[テーマキー](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/display/theme.c#L619-L638) · [パネルと区切り](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/dialogue.c#L64-L164) · [選択更新](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/dialogue.c#L752-L767)

## 新旧の比較

各行の左が従来の設定、右がB案です。背景には公開済みプレビューを使用し、日本語のタイトルと説明は上流テキストに対応する確認用の訳です。

| 標準ダイアログ | 比較する状態 |
| --- | --- |
| [再起動の確認](R11-reboot-comparison.png) | キャンセルの初期選択、確認へ移動 |
| [電源オフの確認](R11-shutdown-comparison.png) | キャンセルの初期選択、確認へ移動 |
| [一般確認・端末機能変更の警告](R11-general-confirm-comparison.png) | キャンセルの初期選択、理解しましたへ移動。日本語説明は3行 |
| [複数候補・プロファイル適用](R11-profile-choice-comparison.png) | 横並びのキャンセル、統合、置換。選べる候補は1つ |
| [単一操作・プロキシ設定保存の通知](R11-single-action-comparison.png) | Aの確認ガイドと本文。選択行のない標準の通知 |

[640×480のR11個別プレビュー](R11-dialogue.png)は再起動確認を開いた直後の状態です。標準の中央配置と画面幅60%（384px）、左右16pxの内側余白、1pxの枠、縦並びの選択行と横並びの選択例をソースから再現しました。行高・字間・折り返し・横方向の配分は Noto Sans JP 18px を使うPC上の近似です。LVGLによる実機の字形と描画は未確認です。[横並びの実装](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/dialogue.c#L283-L306) · [単一操作の実装](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/dialogue.c#L455-L560)

## 静的検証

- 再起動と電源オフは同じ確認パネルを使用し、初期選択はキャンセルです。既存の方向入力で選択を移動し、Aで「確認」を選んだ場合にのみ処理が進みます。BまたはAで「キャンセル」を選ぶと閉じます。確認を省略する既存の `trust_power` の分岐も維持します。[標準の初期選択](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/dialogue.c#L214-L224) · [電源操作とキャンセル](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/module/muxlaunch.c#L130-L239)
- 全選択状態で新旧のパネル・選択行の寸法が一致し、見本の長文と選択ラベルは指定の幅に収まりました。設定色のコントラスト比は、選択行が旧2.81:1から新5.31:1、非選択の文字とパネル背景が13.30:1です。
- `muxarc` のメニュー、HUDの角丸、吹き出しに共通設定が波及します。メニューの背景alphaには標準の78%係数が適用されます。ビデオ・ゲームの読み込みパネルも共通設定を参照します。照合した公式タグでは `muxlaunch` の電源確認と初回ツアー確認を確認しました。独立したレイアウト選択ダイアログと `muxadjustscreen` は同タグのソースで特定できず、波及は未確認です。[muxarcのメニュー初期化](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/module/muxarc.c#L5038-L5080) · [muxlaunchの確認初期化](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/module/muxlaunch.c#L541-L551)
- 通常版164項目・起動画面付き版165項目を再構築し、ZIP整合性、全パス一致、展開後の差分を確認しました。内容差分は両版とも `scheme/global.ini` の `[dialogue]` に限定されています。[パッケージ前後のSHA-256・座標・コントラスト](dialogue-static-results.json)

010は独立静的再レビュー待ちです。実機では表示、文字の折り返し、方向入力とキャンセルを確認します。
