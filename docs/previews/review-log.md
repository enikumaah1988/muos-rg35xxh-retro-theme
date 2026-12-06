# RETROレビュー台帳

| 回 | 比較元HEAD | 変更 | 状態 |
| --- | --- | --- | --- |
| 1 | `b8ade4b51091b2bcd34da795f381bff855154d77` | GitHubから全15画面と参照情報を閲覧できるようにした | 初回の公開用静的検証 |
| 2 | `686adc5ae38336909735db657ff4daa8e818ec6d` | [v1.0候補の独立総合レビュー](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7458925626) · [RC-01〜05対応](../release-readiness.md) | 条件付き静的PASS・実機と第三者権利の確認待ち |
| 3 | `d7cedbbe973a547805ce650c78980aaff521d971` | [RC-03の作者・ライセンス承認](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7459211110) · [原文・通知と候補再構築](../verification-package.md) | [独立静的PASS](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7459400322)・正式配布保留 |
| 4 | `5d35da28a1b82c8ced66029e968789f3fe2babc8` | [第三者権利のファイル別棚卸し](../third-party-rights.md) · 候補・公開ZIP・画像を照合 | Bluetooth・機種外観等の追加確認、予備SDの実機検証待ち |
| 5 | `68e3b4dcf613efd2492290ae948e440280197c9d` | [現行素材の維持方針](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7459595194) · [NOTICE同梱版の監査](../verification-package.md) · [予備SDの開始条件](../device-validation.md) | 全素材維持・権利の追加確認と実機検証待ち |
| 6 | `c98ee814541ab816ef1628d747ab560ec2a7cff2` | [現行SD1・SD2を使用する検証手順](../device-validation.md)を追加。既存ローカルバックアップと基準パッケージの静的整合を確認 | 現行との読み取り照合・対象の保全を進行。復元可能性の未確認範囲があり実機適用は保留 |

| 指摘ID | 対象 | 確認事項 | 状態 |
| --- | --- | --- | --- |
| R-REVIEW-001 | R02〜R11 | 代替アイコンを使用する箇所はレイアウトを確認し、元素材の形状は実機または許可済み資料で確認する | 未確認 |
| R-REVIEW-002 | R01 / R12〜R15 | 起動・電源表示、動画ループと復帰、共有ブート領域の挙動を予備SDで確認する | 実機待ち |
| R-REVIEW-003 | R02 | B案を [`9983fe2db516`](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/commit/9983fe2db5168a2b5e414b2144baf1df746aca72) で実装。[静的検証](R-REVIEW-003.md)で時刻5形式・状態4種を確認 | 独立静的PASS・実機待ち |
| R-REVIEW-004 | R03 | 機種アイコンを [`e2d7d72e6a22`](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/commit/e2d7d72e6a2267e8f797f0acb3feb46abd7db74a) で実装。[静的検証と残課題](R-REVIEW-004-005.md) | 独立静的PASS・実機待ち |
| R-REVIEW-005 | R07 | アプリアイコンを [`e2d7d72e6a22`](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/commit/e2d7d72e6a2267e8f797f0acb3feb46abd7db74a) で実装。[静的検証と残課題](R-REVIEW-004-005.md) | 独立静的PASS・実機待ち |
| R-REVIEW-006 | グリッドR02・R03・R07、リストR04・R05・R06・R08・R09 | [グリッドC案](R-REVIEW-006-013-014.md)の独立判定を維持。リストC案を [`cb7990f7bdcb`](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/commit/cb7990f7bdcb958a505eaf5d40ce8624b6b9e611) で5画面に適用。[比較・パッケージ差分](R-REVIEW-006-list-C.md) | グリッド・リストとも独立静的PASS・実機待ち |
| R-REVIEW-013 | R03 | 選択中の長い名称を下段表示。略称はテーマ単体で指定不可。[対応 `8ff3abcc5ee4`](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/commit/8ff3abcc5ee449ff675b82b38ace66c49ee28528) · [比較と検証](R-REVIEW-006-013-014.md) · [任意略称はPersonal Config #1](https://github.com/enikumaah1988/muos-rg35xxh-personal-config/blob/implementation-preparation/docs/friendly-folder-abbreviations.md) | 条件付き独立静的PASS・実機待ち |
| R-REVIEW-014 | R03・R07 | SFC・PCEを加え承認済み7点を採用。両パッケージの差分はSFCの2キーとPCEの計3パス。[対応 `b4a1cdbf6f12`](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/commit/b4a1cdbf6f1287094f1069f0588771731140ac46) · [プレビューと静的検証](R-REVIEW-014-final.md) | 最終実装の独立静的PASS・実機待ち |
| R-REVIEW-007 | R02〜R09・ヘルプ等 | [フッター配色B案の設定・比較・パッケージ差分](R-REVIEW-007-footer-B.md) | [独立静的PASS](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7458079043)・実機待ち |
| R-REVIEW-008 | R04・R05・R06 | [余白B案の比較・推奨設定・静的検証](R-REVIEW-008-padding-B.md)で右16pxと最大幅224pxを確認。高さ上限に達する画像は上下余白0px | [独立静的PASS](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7457887223)・実機待ち |
| R-REVIEW-009 | R04・R05・R06 | 透過ゲームパッドと切替時の位置継承を検証。[対応 `f31efc176e6a`](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/commit/f31efc176e6a3d1a7ebcfb27109b855749a5bd31) · [比較・静的検証](R-REVIEW-008-009.md) | [独立静的PASS](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7457721620)・実機待ち |
| R-REVIEW-010 | R11・標準ダイアログ | [ダイアログB案の選択状態・設定・パッケージ差分](R-REVIEW-010-dialogue-B.md) | [独立静的PASS](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7458272722)・実機待ち |
| R-REVIEW-011 | R02 | [メインメニュー中央配置・88pxの設定・全8選択状態・パッケージ差分](R-REVIEW-011-main-menu.md) | [独立静的PASS](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7458639752)・実機待ち |
| R-REVIEW-012 | R10・通常ヘルプ | [標準情報ポップアップ・全状態・パッケージ差分](R-REVIEW-012-help.md) | [独立静的PASS](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7458890052)・実機待ち |

レビュー時にPRの最新HEADを記録し、前回のレビュー済みSHAとの差分を比較します。新規指摘は未使用の R-REVIEW-番号 を付けます。指摘ID、結果、対応コミット、再レビュー結果をPRコメント・Issue・この台帳のいずれかに残し、相互リンクします。

[残る9つの図柄重複グループ](remaining-icon-duplicates.json)は将来候補です。
