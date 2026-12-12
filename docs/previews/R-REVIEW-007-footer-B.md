# R-REVIEW-007 フッター配色B案

RG35XX H / Andromeda 2606.0 / 640×480。対象は左右・上下の操作記号、ボタン記号、操作説明の配色です。[承認コメント](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7457918743)

## 設定と標準描画

`scheme/global.ini` の `[navigation]` に、`LR, UD, A, B, C, X, Y, Z, MENU` 共通で以下を設定しました。スキームの背景 `151515`、背景のalpha 0、高さ44px、配置と余白、図柄、操作は既存設定を維持します。

| 項目 | 標準値 | B案 |
| --- | --- | --- |
| `NAV_*_GLYPH` | `F7E318` | `B39B66` |
| `NAV_*_GLYPH_RECOLOUR_ALPHA` | 255 | 255 |
| `NAV_*_TEXT` | `FFFFFF` | `E8E8E8` |
| `NAV_*_GLYPH_ALPHA` / `NAV_*_TEXT_ALPHA` | 255 | 標準値を継承 |

標準のパーサーが記号の再着色と説明文字の色を別々に読み込みます。通常フッターのボタン配置切替は A↔B、X↔Y の画像を交換し、説明と配色は論理操作側の設定を使います。STARTは専用画像を使用し、配色はMENUと共用します。ヘルプのスクロールはUD、画像切替と閉じるはA・Bの設定を参照し、ツアーのスキップは配置切替時もX画像を使用します。収録済みの画面別スキームに `[navigation]` の上書きはありません。端末側で追加した別スキームや実行時上書きがある場合は、その設定が優先されます。[標準パーサー](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/display/theme.c#L640-L687) · [フッターと配置切替](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/common.c#L995-L1024) · [ヘルプ](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/common.c#L1143-L1164) · [独立した再着色とテキスト描画](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/common.c#L1676-L1741)

## 比較プレビュー

- [R02〜R09のフッター新旧比較](R02-R09-footer-comparison.png)
- [ヘルプ、配置切替、履歴が空の場合、全キーの色確認](R07-footer-help-and-layout.png)
- [全画面一覧と640×480の個別画像](README.md)

比較の左右は、パッケージの既存SVGを同じ寸法と位置で描画し、対応する標準値とB案の色を適用したものです。ガイドは各モジュールの標準割当から選んだ表示例です。R03は機種フォルダー、R04はゲーム項目を想定し、Yの表示を区別しています。R05は通常コレクション、R06は項目あり、R07はオプションを表示できる状態、R08は詳細設定を許可した一般設定行の例です。項目の種類、空一覧、キオスク設定などで表示する操作が変わります。日本語ラベル、描画位置、文字やSVGのラスタライズはPC上での再現です。全キー色確認の行は配色色見本です。

## 静的検証

- 基準HEADのPNGと照合したうえで、8画面の y=0〜435 が更新前とピクセル一致することを確認しました。フッターの見本を従来の共通ダミー表記から、標準割当の表示例へ更新しました。
- 9キーの設定と既存10点のSVG、標準描画のSTART共有、A/B・X/Y切替、ヘルプ側の割当を照合しました。記号・文字の表示alphaと表示条件に変更はありません。
- 通常版（164項目）と起動画面付き版（165項目）を再構築し、ZIP整合性と収録パスの一致を確認しました。展開後の内容差分はどちらも `scheme/global.ini` のみです。[前後のパッケージSHA-256](footer-package-results.json)

007は独立静的再レビュー待ちです。実機の字間・描画、ヘルプ表示、配置切替時の表示は実機検証で確認します。
