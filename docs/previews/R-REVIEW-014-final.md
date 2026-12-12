# R-REVIEW-014 SFC・PCE最終採用

[承認済みの最終採用指示](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7457008324) · 基準HEAD `b57502c2784c36e4ac71670dc02d2b8fee539cc0`

SFC・PCEは承認済みの比較画像と同じバイト列を `materials/revisions/r-review-014/` に収録しました。採用はFC、GBC、MD、N64、PortMaster、SFC、PCEの7点です。原本44点と、GB、GBA、PS、RetroArch、PPSSPP、Terminalの現行採用品は保全しています。

## パッケージ差分と探索

通常版163件・起動画面付き版164件を再構築し、両方のZIP整合性と探索テストを確認しました。直前の各パッケージと同名ファイルを比較した差分は次の3パスです。

- `catalogue/Folder/grid/640x480/Nintendo SNES - SFC.png`
- `catalogue/Folder/grid/640x480/Nintendo SNES-SFC.png`
- `catalogue/Folder/grid/640x480/NEC PC Engine.png`

SFCの正式名・別名を同じ採用ハッシュへ解決し、PCEの登録済みキーも検証しました。既存のアプリ固有画像優先、通常画像へのフォールバック、拡張子と解像度の優先順は既存テストで確認し、採用7点の全キーと画像SHA-256の照合を追加しました。直前版との比較で通常版160件・起動画面付き版161件が同一バイト列です。

[素材台帳](../../materials/catalogue-grid.json) · [パッケージハッシュ・差分](icon-adoption-verification.json) · [探索テスト](../../tools/check-catalogue-grid.py)

## プレビューと残課題

[R03実寸比較](R03-adopted-icon-grid-comparison.png) · [R07実寸比較](R07-adopted-icon-grid-comparison.png) · [全画面一覧](retro-contact-sheet.png) · [選択例](R02-selection-states.png)

個別プレビューは再構築したパッケージで解決したPNGを使用し、画面名、既決ヘッダー、選択位置を維持しました。アプリ固有画像優先の試験例は前回と同じです。素材単位で異なる出力ハッシュは27種類、同一出力ハッシュのグループは9組です。別名が同じ原本を参照する複製は集計から除き、残存グループは将来改善候補として記録しました。[残存重複一覧](remaining-icon-duplicates.json)

R-REVIEW-014は最終実装の静的再レビュー待ちです。実機表示、実機の割当と共有素材との競合は未検証です。リスト系UIは次工程です。
