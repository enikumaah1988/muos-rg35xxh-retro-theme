# R-REVIEW-011 メインメニューの中央配置と88pxアイコン

対象は RG35XX H / Andromeda 2606.0 / 640×480 のメインメニューです。[承認コメント](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7458501905)

## 設定と配置

変更は `640x480/scheme/muxlaunch.ini` のみです。

| セクション・キー | 設定値 |
| --- | --- |
| grid: COLUMN_COUNT / ROW_COUNT | 4 / 2 |
| grid: COLUMN_WIDTH / ROW_HEIGHT | 152 / 174px |
| grid: LOCATION_X / LOCATION_Y | 16 / 66px |
| grid: CELL_WIDTH / CELL_HEIGHT | 132 / 160px |
| grid: CELL_IMAGE_PADDING_TOP / CELL_TEXT_PADDING_BOTTOM | 1 / 3px |
| glyph: GRID | 88px |

グリッドはリスト用コンテンツの子ではなく、画面を親とします。画面を基準に608×348pxのグリッドを `(16,66)` に置き、各トラック内でセルを中央に揃えます。外側のセルは x=26〜614、y=73〜407（右端・下端を含まない）に収まります。44pxのヘッダー・フッターから各29px、標準コンテンツの2pxの境界余白を含めても各27px離れています。隣接セル間は横20px、縦14pxです。選択枠の3px、配色、8図柄と文字サイズの継承を維持しました。[グリッドの親](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/common.c#L712-L735) · [グリッド配置](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/common.c#L2200-L2247)

初期候補の高さ150pxを160pxに調整しました。20pxの確認用フォントで2行分の行高60pxを取ると、150pxでは88pxの画像領域とラベル領域が重なります。160pxでは画像領域の下端とラベル領域の上端に2px残ります。ラベル幅は従来と同じ122pxで、標準の折り返しを使用します。[画像の上中央配置とラベルの下中央配置](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/common.c#L2459-L2517)

標準のスキーム読み込み順で解像度別の `muxlaunch.ini` が `GRID=88` を設定します。有効値が88になる条件は端末の `glyph_size_grid=-2`（テーマ値使用）です。端末でネイティブ・自動・固定pxなどを指定した場合や、設定レイヤーに上書きがある場合は、その指定が優先されます。既存の100×100 SVGは88×88の描画領域に等比縮小され、PC上で測定した不透明・半透明画素の外接矩形は全8点で86×86pxでした。従来の約60pxは比較元の静的プレビューでの寸法です。[スキームの順序](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/display/theme.c#L1228-L1249) · [端末設定とSVGサイズ指定](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/glyph.c#L33-L58) · [SVGの縦横比](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/display/svg.c#L73-L104)

## プレビューと静的検証

- [640×480の新旧比較](R02-main-menu-comparison.png) · [全8選択状態の一覧](R02-main-menu-all-focus.png) · [非選択](R02-main-menu-unfocused.png) · [長い日本語ラベルの折り返し例](R02-main-menu-long-label.png)
- 原寸の選択状態は[ゲーム](R02-main-menu.png)、[コレクション](R02-focus-collection.png)、[プレイ履歴](R02-focus-history.png)、[アプリ](R02-focus-apps.png)、[端末情報](R02-focus-info.png)、[設定](R02-focus-config.png)、[再起動](R02-focus-reboot.png)、[電源オフ](R02-main-menu-alternate-focus.png)です。

全8選択状態で、非選択表示との画素差分が対象セルに収まり、選択枠・画像・文字が隣接セルと干渉しないことを確認しました。ヘッダー・フッターは比較元とピクセル一致です。新旧比較の文字は従来と同じNoto Sans JP 18pxを使い、長文例は20pxで測定しました。長文例のラベルは2行に折り返され、画像領域と重なりませんでした。3行以上や端末で拡大した文字の収まり、実機のSVG描画・折り返しは予備SDで確認が必要です。

通常版164項目と起動画面付き版165項目を再構築し、ZIP整合性と収録パスの一致を検証しました。展開後の差分は両版とも `640x480/scheme/muxlaunch.ini` の1ファイルです。R03・R07のスキーム、素材、個別プレビューに差分はありません。[パッケージ前後のSHA-256と座標](main-menu-static-results.json)

011は独立静的再レビュー待ちです。
