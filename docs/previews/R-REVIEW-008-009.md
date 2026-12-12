# R-REVIEW-008・009 アート配置と代替画像B案

[承認済み方針](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7457461505) · 基準HEAD `843862a0cf25224600f4dd75c86632c84af66b28`

## 標準設定と通常PNGの配置

| 項目 | 試験用推奨値 |
| --- | --- |
| Box Art表示 `boxart` | `0`（Behind、コンテンツ領域内）。コンテンツ高さ388pxで上限をかけ、ヘッダー・フッターを避ける |
| Alignment `boxartalign` | `8`（右中央） |
| Scale `boxartscale` | `35`（画面全幅基準の224px上限） |
| Padding `boxartpadding` | `0` |
| Placeholder `boxartplaceholder` | `1` |
| ゲーム一覧 `gridmodecontent` | リストを試験する場合は `0` |

上記は**任意の端末共通設定**で、テーマから設定ファイルを追加・上書きしません。以前の棚卸しで `boxart=2`、`boxartalign=8`、`boxartplaceholder=1`、`boxarthide=1` が確認されましたが、現時点の値は未確認です。今後の承認済み予備SDで試すときは、カスタマイズ画面で各項目の元値を記録し、試験後にその値へ戻してください。端末全体の維持・復元はPersonal Config側で扱います。

| ダミー画像 | 元の寸法 | x, y, 幅, 高さ | 中心 |
| --- | --- | --- | --- |
| 縦長 | 135×300 | 466, 46, 174, 388 | 553, 240 |
| 正方形 | 240×240 | 416, 128, 224, 224 | 528, 240 |
| 横長 | 320×160 | 416, 184, 224, 112 | 528, 240 |

縦横比を整数丸めの範囲で保持し、左384pxと干渉しません。垂直中心はy=240です。水平方向は画面全体に対する右寄せなので、右40%の中心x=512へは揃いません。今回の例では右に16〜41pxずれます。背景パネルは追加していません。標準処理の座標をプレビューし、理想位置へ補正した画像は使用していません。

## 代替画像と切替

`640x480/image/none_box.png` は、v0.3の `glyph/muxlaunch/explore.svg` から背景矩形だけを除いた `#729186` のゲームパッド線画です。透過した256×128のキャンバスの中央に描画しています。文字はありません。標準処理では解像度別パスを先に、テーマ直下の `image/none_box.png` を次に探索します。置換には `boxartplaceholder=1` が必要です。

公式実装は代替画像の設定時に、直前の整列、ズーム、サイズモード、パディングを明示的に初期化しません。標準の初期右上状態を継承する場合と、直前の右中央を継承する場合を静的に分けました。プレビューの画像あり→なし→ありは、通常PNGへの復帰で同じ矩形に戻るモデルです。初回表示・状態継承・キャッシュ・共有Catalogueの特殊viewport（機種別やdefaultのINI）・SVGデコードは実機検証へ残します。テーマの代替画像はR04/R05/R06専用ではなく、RETRO内で同じ標準フォールバックを呼ぶ画面にも使用され得ます。

[標準配置・余白・PNG/SVG経路](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/module/muxshare.c#L1239-L1368) · [初期の整列](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/common/ui/common.c#L794-L805) · [代替探索と切替](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/module/muxshare.c#L1177-L1205) · [PNGフィット](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/common/ui/image.c#L1055-L1065)

## 静的検証

[R04 縦長と画像なし](R04-art-B-comparison.png) · [R05 正方形と画像なし](R05-art-B-comparison.png) · [R06 横長と画像なし](R06-art-B-comparison.png) · [初回・画像あり→なし→あり](R04-art-B-transitions.png)

640×480のプレビューで左側一覧、選択状態C案、ヘッダー、フッターの画素を保持しました。通常画像の座標、素材SHA-256と代替画像の仮定を[座標記録](art-b-layout-results.json)に残しています。`python tools/check-art-layout.py` の静的座標テストと、両パッケージの既存Catalogue探索・改訂ハッシュのテストはPASSです。

通常版164件・起動画面付き版165件とも、前版からのパッケージ差分は `640x480/image/none_box.png` 1点の追加です。既存ファイルのバイト列は一致し、設定INI・共有Catalogue・実機には変更を加えていません。[パッケージ差分とSHA-256](art-b-package-verification.json)
