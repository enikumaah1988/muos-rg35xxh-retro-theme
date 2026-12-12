# R-REVIEW-014 図柄再設計 第2比較

[承認済み方針](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7456677551) · 基準HEAD `799c3c05bd4b16a810d0b8bfa49e82be68bc6989`

| 対象 | 比較方針 |
| --- | --- |
| FC / MD / N64 / PortMaster | 前案を基に、100pxで主要線を5pxへ戻し、スロット・円形盤面・前面端子・バッグの開口を強調 |
| SFC / GBC / PS / PCE | 丸い筐体とカセット部、丸い携帯筐体とボタン、円形蓋と前面、横長スロットと右側ボタンのシルエットへ再設計 |
| GB / GBA / RetroArch / PPSSPP / Terminal | 現行画素と一致する素材を比較に使用 |

[100×100と60×60の並列比較](R03-R07-icon-redesign.png) · [R03の4×2実寸比較](R03-icon-grid-comparison.png) · [R07の4×2実寸比較](R07-icon-grid-comparison.png)

R03/R07は同じ名称、4×2座標、選択状態、ヘッダー・フッターを使用しています。GBC/N64は個別の100px／60px比較に含め、R03の比較例は既存の機種セットを使っています。GB/GBC、SFC/MD/PCEを隣接する比較例で確認できます。8案は `icon-redesign/` に保管しています。配色は各現行アイコンから採り、角丸と余白を揃えました。商標ロゴや第三者配布画像は使用していません。機器を想起させる形状の最終採否・配布可否は図柄レビューで判断します。

静的照合では13対象中8点を新しい候補として分離し、現行維持の5点は原画の画素と一致しました。実寸比較でヘッダーと下部（名称パネル・フッター）の画素が現行と一致しました。Catalogueのビルド入力・44原本・共有領域は変更せず、[同一ハッシュ10組](icon-duplicate-groups.json)は現行パッケージに残ります。正式採用前の比較案で、実機未検証です。

006はグリッド静的PASS、013は標準の選択中名称表示について条件付き静的PASSです。リスト側は別工程です。略称は [Personal Configの任意設定](https://github.com/enikumaah1988/muos-rg35xxh-personal-config/blob/implementation-preparation/docs/friendly-folder-abbreviations.md) として管理し、RETRO単体は下段名称パネルを維持します。
