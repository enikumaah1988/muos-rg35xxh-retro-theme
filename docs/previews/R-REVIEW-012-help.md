# R-REVIEW-012 ゲーム詳細・通常ヘルプ

対象は RG35XX H / Andromeda 2606.0 / 640×480 です。ゲーム一覧・コレクション・履歴から開く標準情報ポップアップと、通常ヘルプを同じテーマ設定で描画します。[承認コメント](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7458714148)

## 設定と描画

`scheme/global.ini` の `[help]` に以下を追加しました。画像と文章はポップアップ内の別々の表示状態です。中央の576×432px、2pxの枠、左右16pxの内側余白、暗転alpha 155、R-REVIEW-007の操作ガイド色と標準入力を維持します。画像領域は高さ312pxで、静止画は最大516×312pxに等比拡縮されます。

| キー | 値 |
| --- | --- |
| HELP_BACKGROUND / HELP_BACKGROUND_ALPHA | `202020` / 255 |
| HELP_BORDER / HELP_BORDER_ALPHA | `555555` / 255 |
| HELP_TITLE / HELP_CONTENT | `E8E8E8` / `E8E8E8` |
| HELP_RADIUS | 10 |

`[image_list] IMAGE_PREVIEW_RECOLOUR_ALPHA=0` も指定しました。RETROの基準パッケージではこのキーが未指定で、組み込み既定の255がプレビュー画像を着色するためです。MustardOS同梱テーマと同じ0を使い、画像本来の色を表示します。ボックスアートが参照する設定キーは別です。[テーマキーと既定値](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/display/theme.c#L610-L616) · [ポップアップと画像の描画](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/common.c#L1055-L1259) · [拡縮](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/module/muxshare.c#L1212-L1237)

## 640×480の静的プレビュー

| 状態 | 素材と表示 |
| --- | --- |
| [スクリーンショット](R10-game-details.png) | 画像と紹介文があると画像を先に表示。架空ゲーム「星めぐり」用の自作画像 |
| [日本語紹介文](R10-description.png) | Aで文章に切り替え。発売日・発売元・ジャンルの架空例を本文に記載 |
| [長文の先頭](R10-long-description-top.png) · [1ページ移動後](R10-long-description-scrolled.png) | 上下ガイドを表示。静的な表示領域高310px、行ピッチ35px、8行分の280pxを移動 |
| [画像なし](R10-missing-image.png) | 紹介文を直接表示。画像への切替なし |
| [紹介文ファイルなし](R10-missing-description.png) | 画像を先に表示。切り替えると標準の `no_info`（情報が見つかりません）を表示 |
| [画像・紹介文ファイルともになし](R10-missing-both.png) | `no_info` を直接表示。切替なし |
| 空の紹介文ファイル | 画像は[スクリーンショット例](R10-game-details.png)と同じ表示。標準実装では画像側のAガイドが残り、入力しても切り替わらない |
| [ボタン配置切替](R10-swapped-buttons.png) | A/Bの記号が入れ替わり、論理上のプレビュー切替・閉じる操作に対応 |
| [通常ヘルプ](R10-standard-help.png) | 標準のゲーム一覧ヘルプを日本語の参考訳で表示。メディア切替なし |

通常ヘルプとゲームの説明に、Noto Sans JPによる折り返しの近似を使用しました。見本のゲーム・メーカー情報はすべて架空で、実機や外部サービスから取得していません。スクロール中のプレビューは、上部タイトルと下部ガイドを固定し、本文だけを切り出しています。実機の文字計測、禁則処理、スクロールの見え方は未確認です。[標準のスクロール・初期位置](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/nav.c#L177-L235) · [行・ページ移動](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/common.c#L2519-L2544)

## 検証結果と責務

- ゲーム一覧・コレクション・履歴の各モジュールが同じ `show_content_information` を呼びます。紹介文は標準の `info/catalogue/<Catalogue名>/text/<拡張子なしの名前>.txt` から読み込みます。標準のメディア探索は動画候補を静止画より先に探します。選ばれたMP4は通常時に再生対象となり、動きを減らす設定ではプレビュー候補から外れます。このとき静止画を再探索する分岐はありません。再生性能・開始／停止・操作復帰は実機待ちです。[共通表示・切替](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/module/muxshare.c#L243-L276) · [メディア探索](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/content/catalogue.c#L236-L251) · [動画と動きを減らす設定](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/module/muxshare.c#L1552-L1609)
- 画像優先、切替可否、欠損と空ファイルの違い、ボタン配置切替、長文の本文領域を静的に照合しました。通常版164項目と起動画面付き版165項目を再構築し、ZIP整合性・収録パスの一致を確認しました。両版の内容差分は `scheme/global.ini` の1ファイルです。[座標・全状態・パッケージSHA-256](help-static-results.json)
- RETROは描画とテーマ配色を担当します。Scrappyによる取得・出力はToolkit、端末側への配置や日本語化はPersonal Configで扱う後工程として記録します。

012は独立静的再レビュー待ちです。
