# R-REVIEW-014 承認済みの採用とSFC・PCEの再レビュー

このページは5点採用時点の記録です。[SFC・PCE最終採用と検証](R-REVIEW-014-final.md)を参照してください。

[承認済み方針](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7456830602)

| 状態 | 対象 |
| --- | --- |
| RETROのビルドに採用 | FC、GBC、MD、N64、PortMaster |
| 現行を維持 | GB、GBA、PS、RetroArch、PPSSPP、Terminal |
| 再レビュー待ち | SFC、PCE。パッケージには現行画像を収録 |

400×400で線と輪郭を描画し、Lanczosで100×100まで縮小しました。既存アクセント色、透過角丸、主要線5px相当を維持しています。SFCは筐体とカセット部、PCEは筐体と横長スロットの占有面積を拡大しました。

[100／60pxの比較と採用状況](R03-R07-icon-adoption.png) · [R03の実寸比較](R03-adopted-icon-grid-comparison.png) · [R07の実寸比較](R07-adopted-icon-grid-comparison.png) · [SFC・PCEの現行・前案・再レビュー案](R03-sfc-pce-review.png)

## 静的検証

- v0.3の原本44点を保全し、ビルダーは原本のハッシュに加えて [改訂5点のハッシュ](../../materials/catalogue-grid.json) を検証します。同じ原本エントリを共有する別名にも同じ改訂を使います。
- 試作パッケージの差分は承認済み別名を含む7パスでした。SFC・PCE、現行維持6点、元の探索キー、既決画面設定に変更がないことをパッケージ差分で確認しました。
- 通常版163件・起動画面付き版164件でZIP整合性と既存Catalogue探索モデルを確認しました。アプリ固有画像が先に解決される試験を維持しています。[パッケージハッシュと変更パス](icon-adoption-verification.json)
- 出力素材44点のうち異なるハッシュは27種類、残存する同一図柄グループは9組です。別名による複製はこの数に含めません。[残存重複一覧](remaining-icon-duplicates.json)

比較はPC上の静的画像です。実機表示は未検証で、R-REVIEW-014は再レビュー待ちです。
