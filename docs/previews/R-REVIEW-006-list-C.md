# R-REVIEW-006 リスト選択状態C案

[承認済み指示](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7457134726) · 基準HEAD `ce765acbe211af4130f97d541cc6caf394621336`

| 状態 | 設定 |
| --- | --- |
| 選択 | `LIST_FOCUS_BORDER_WIDTH=2`、`LIST_FOCUS_BORDER_SIDE=15`、`LIST_FOCUS_INDICATOR=729186`、`LIST_FOCUS_INDICATOR_ALPHA=255` |
| 選択背景と文字 | `LIST_FOCUS_BACKGROUND=729186`、`LIST_FOCUS_BACKGROUND_ALPHA=26`、`LIST_FOCUS_GRADIENT_DIRECTION=0`、`LIST_FOCUS_TEXT=E8E8E8`、`LIST_FOCUS_TEXT_ALPHA=255` |
| 非選択 | `LIST_DEFAULT_RADIUS=6`、`LIST_DEFAULT_BACKGROUND=151515`、背景alpha 255、グラデーションなし。全辺2pxを確保し `LIST_DEFAULT_INDICATOR_ALPHA=0` で枠を透明化 |

[設定の読み込み](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/common/display/theme.c#L774-L815) · [リストの描画](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/common/display/theme.c#L1753-L1811) · [LVGLの全辺指定](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/vendor/lvgl/src/misc/lv_style.h#L108-L118)

左右8pxは行自体を左右から均等に狭める案です。[共通レイアウト](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/common/ui/common.c#L727-L747)ではコンテンツ側の余白と配置が連動し、横幅やゲーム一覧のアート境界を固定したまま、行だけに対称余白を付ける指定は確認できませんでした。今回は行幅を維持し、通常・選択の枠幅を2pxで揃え、標準の文字・値の余白を使用しました。値のある例は[公式の50%カラム](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/common/base/options.h#L58-L59)に基づきます。

## 新旧比較

各比較は640×480の同条件画像を旧・新および選択位置2例で並べた静的レンダリングです。R04/R05/R06に長い日本語タイトル、R08に値あり・無効のダミー項目を含みます。値と無効行は共通スタイルの確認用で、R08にその設定項目を実装したわけではありません。数値を持つ端末設定、Catalogue、フッターには触れていません。

- [R04 ゲーム一覧](R04-list-C-comparison.png)
- [R05 コレクション](R05-list-C-comparison.png)
- [R06 履歴](R06-list-C-comparison.png)
- [R08 設定](R08-list-C-comparison.png)
- [R09 情報](R09-list-C-comparison.png)

## 静的検証

- 通常版163件・起動画面付き版164件でZIP整合性、Catalogue探索と採用画像SHA-256を確認しました。直前パッケージからの差分は画面別INI 5点のみです。共通INI、画像、グリッド3px枠、その他の画面設定は同一バイト列です。R03とR04は `muxplore.ini` を共有しますが、追加はリスト側の設定だけです。[パッケージハッシュと差分](list-c-package-verification.json)
- R04/R05/R06は左384px・7行、R08/R09は現行の行数・文字サイズを維持しました。試験画像で通常と選択の文字Xを揃え、選択枠と隣接行の非干渉を確認しました。ヘッダー・フッターと右側アートを以前の素材から保持しました。[描画範囲・設定参照](list-c-render-results.json)
- LVGL実機での文字送り、無効状態、値や長い文字列のクリップ、端末側overrideは未検証です。006のリストC案は静的PASS・再レビュー待ち、グリッドは既存の独立静的PASSを維持します。
