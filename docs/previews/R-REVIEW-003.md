# R-REVIEW-003 ヘッダーB案の静的検証

[修正指示](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7455915105) · [更新前HEAD](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/commit/474b8c981b46c0d91c7546519ddcab4c9a657ea2)

| 設定 | メイン | サブメニュー |
| --- | --- | --- |
| ヘッダー | 44px、高さ・透明度を維持 | 同じ |
| 時計 | 左揃え、左112px | 左揃え、左20px |
| ステータス | 右揃え、右パディング20px | 同じ |
| 4色マーク | 左20px、14px角、間隔6px、y=15〜28 | 表示しない |

時計とヘッダーはAndromeda標準の設定で実装しました。壁紙は既存マークの位置と寸法のみを変更。色と表示順、電池サイズ、グリッド、電源画面素材を維持しました。

公式タグ `2606.0_Andromeda`（`876f00d5`）の [theme.c](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/common/display/theme.c#L1228) で解像度別スキームとglobal／default／画面別／alternate／端末overrideの順序を、[common.c](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/common/ui/common.c#L817) で時計と右側ステータスのパディング適用、透明ヘッダーの描画を照合しました。[壁紙を背面に配置する処理](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/module/muxshare.c#L104)も確認しています。

## 検証結果

- **静的PASS**。時計は `12:34`、`9:05`、`23:59`、`11:59 PM`、`23:59:59` を確認。Noto Sans JP 20pxで最長の時計右端はx=196、4色マーク最右端はx=93で、時計の開始位置x=112と重なりません。
- **静的PASS**。BLE・Wi-Fi・電池の通常・低残量・充電・オフラインを画像化。R02〜R11の個別画像はヘッダー（y=0〜43）より下のピクセルが変更前と同一。メインの4×2、アイコンの状態色と起動・再起動・終了の素材は既存のままです。
- **実機未検証**。LVGLの文字・グリフの寸法、実際の右端座標、タイトルやタグが有効な場合の表示と、端末overrideによる上書き。公開画像はタイトル非表示の標準設定を前提とします。再レビュー後に予備SDで確認します。

[メイン全画面](R02-main-menu.png) · [設定画面](R08-settings.png) · [状態・時刻表記の比較](R02-header-states.png) · [通常](R02-header-normal.png) · [低残量](R02-header-low.png) · [充電](R02-header-charge.png) · [オフライン](R02-header-offline.png)
