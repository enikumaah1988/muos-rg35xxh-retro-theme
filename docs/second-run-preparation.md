# 第2回実機検証の準備とフッター比較

## MONOの共有BMP

| パス | 復元直後 SHA-256 | 再起動後 SHA-256 | 全RGB画素 |
| --- | --- | --- | --- |
| `/mnt/boot/bootlogo.bmp` | `a5afb9111a6756c03db79155bfadf8729d8e1d56b98940319993b757ba89da35` | 同左 | 640×480、一致 |
| `/mnt/boot/bat/battery_charge.bmp` | `a5afb9111a6756c03db79155bfadf8729d8e1d56b98940319993b757ba89da35` | 同左 | 640×480、一致 |

復元直後はブートロゴ更新フラグがあり、再起動後は標準処理によって消費されていた。両BMPの更新時刻は復元直後から変わったが、同じバイト列が再生成されており、Andromeda既定BMP（SHA-256 `2126c8e23898ca27d0c7ce17454aedd69f6a8aafd5ae515f29394fd9b5b34bff`）には置き換わっていない。再起動後のテーマ選択名は `MONO`。前回の `MONO Fixed 640 Test` からの変更経緯は確認中。操作側から更新フラグの削除・テーマ切替は行っていない。終了画像・停止中の充電画像の見え方と、終了後のBMPは追加確認待ち。

## R04・R06 比較

第1回に取得した履歴の640×480原寸から、記号の開始位置 x=20/115/210/365/580 とラベルの開始位置を測定した。ここで使用した画像は公開済みのダミー画面を背景にして、その座標に長い5つの日本語ラベルを組み直した640×480の静的プレビュー。実機でのR04は未採取のため、標準コード上の履歴と同等の5項目が出る条件を使用した。本文ラベルと文字サイズは全案共通。プレビューではNoto Sans JP 20pxで実測文字幅を再現した。薄色文字の端と画像の加飾に数pxの差が出得るため、幅は実機再検証の判断材料とする。

| 案 | 間隔 | 記号 | 文字の右端（排他的） | 右余白 | R04 | R06 |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| 現行相当 | 5 | 33px | x=683 | −43px | [PNG](previews/footer-phase2/R04-footer-baseline.png) | [PNG](previews/footer-phase2/R06-footer-baseline.png) |
| A | 2 | 33px | x=656 | −16px | ローカルのみ | [PNG](previews/footer-phase2/R06-footer-A.png) |
| B | 5 | 28px | x=658 | −18px | ローカルのみ | [PNG](previews/footer-phase2/R06-footer-B.png) |
| C | 2 | 28px | x=631 | +9px | [PNG](previews/footer-phase2/R04-footer-C.png) | [PNG](previews/footer-phase2/R06-footer-C.png) |
| Cで端末が33pxに上書き | 2 | 33px | x=656 | −16px | [PNG](previews/footer-phase2/R04-footer-C-device-33.png) | [PNG](previews/footer-phase2/R06-footer-C-device-33.png) |

標準の `[navigation] SPACING` は記号の左と説明文の右に入る。記号のサイズは `[glyph] FOOTER`。実機の `settings/theme/glyph_size_footer=-2` はテーマ準拠で、明示的なpx値、Auto（高さ44pxから33px）、Nativeを選ぶとテーマ側の28pxの効果が変わる。C案を次の候補とする。A案単独では長い5項目が収まらない。試算は静止状態を評価し、標準スクロールの発動と待機後の全文表示は実機で別途確認する。次回はテーマ準拠と端末上書きを分けて確認する。候補値は現行テーマやパッケージに適用していない。

## 次回検証時の扱い

- Catalogueの未記録PNG 2件は補足台帳とローカルバックアップを維持する。生成元は未確定のまま残し、その点だけで第2回検証を停止しない。
- R11は `trust_power` の元ファイルを値・属性・SHA-256付きで退避し、一時的に0で確認・初期選択・キャンセルを試験する。終了後に元の1へ戻し、ハッシュと属性を照合する。今回は端末設定を変更していない。

R04のA・B画像は自動審査で素材確認を理由に公開登録が止まったためローカル保全とした。比較値は上の表および公開済みのR06で確認できる。両画面とも、公開済みのダミーPNGを入力に [生成スクリプト](../tools/compare-footer-review.py) で再生成できる。
