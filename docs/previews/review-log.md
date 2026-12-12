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

### Issue #2・#3 の比較試験

- D-27／#2。既存の斜線は中心を通る45°線だが、表示サイズでは長い対角線が外側へ伸び、非対称な電波弧に対して強く見える。候補では端点を `(5,5)–(37,37)` から `(6,7)–(36,35)` へ変更した。中心 `(21,21)`、42pxキャンバス、線幅3.5、色、弧と点は維持し、マスクも同じ線へ合わせた。R02 メインメニューの未接続表示で候補を一時試験し復元。接続済み／無効の切り替えは未確認。[実機の等倍・4倍比較](d27-wifi-slash-review.png)
- D-20／#3。GBA・PCE・SFCで100×100 RGBA正本、Catalogue展開、実機をSHA-256照合。各素材の完全透明160、半透明232画素。可視黒RGBは0。88pxへ縮小して #151515 に合成すると背景より暗い画素はGBA・PCE・SFC順に0・1・2で、実機右下の影と量・分布が異なる。R03 ゲーム機種選択では `muxplore.ini` の `LIST_DEFAULT_SHADOW_ALPHA=0` だけで、PCE・SFC非選択の右下サンプルが暗色49→0画素。選択したGBA・PCEと中央部の図柄は比較範囲で一致した。`LIST_FOCUS_SHADOW_ALPHA` は試験中も維持。[実機計測図](d20-r03-shadow-measurements.png)
- D-20の標準影は `common/runtime/init.c` から通常・選択の描画設定を登録する。R03 ゲーム機種選択とR04 ゲームタイトル一覧は `muxplore.ini` を共有し、同じ試験でR04の操作ガイドにも差が出る。箱絵本体は維持。R03単独の標準設定は確認できず、共用設定での採用は保留。4列×2段の設定、緑枠、承認済みPNGは維持し、実機の機種数により2段目は今回未確認。
- 両Issueともレビュー待ち。退避した元ファイルを復元し、RETRO専用領域181件と起動・充電BMPを照合した。公開図はWi-Fiのみの切り出しと数値集計。生の実機画像は作業領域に保全した。

### Issue #2・#3 独立レビュー後の追加比較

- D-27／#2。斜線の端点 `(6,7)–(36,35)`、中心、線幅3.5、42pxキャンバス、状態色を維持。マスクに依存せず、同じ透過間隔を電波弧のパス分割で作り、左上の交差に残る短い断片を除いた。R02 メインメニューの未接続表示を等倍・4倍で比較した。無効・接続済み切替は未検証。正式採用は保留。[実機比較](d27-wifi-slash-review-2.png)
- D-20／#3。R04 ゲームタイトル一覧の同一PCEタイトルで試験前後を照合。箱絵内140×140と選択行の比較領域は画素一致し、フッターの説明付近124×21では870画素が変化した。設定はR03とR04で共有し、画像素材は変えていない。
- 自作の暗色・明色・複雑背景に同一フッターを合成した。暗色では影なしでも判読でき、明色・複雑背景では薄い文字と記号が埋もれる。共用INIの `[footer] FOOTER_BACKGROUND=151515`、`FOOTER_BACKGROUND_ALPHA=204` を別候補とする。配置・寸法・文字色はそのままで、44pxのフッター帯でR03とR04の両方の見え方が変わる。帯は静的比較のみで、実機の合成順・視認性は未確認。[同一背景の静的比較](d20-r04-footer-controlled.png)
- 両試験を復元後、RETRO専用領域181件と両BMPのハッシュを照合した。公開画像はWi-Fi単体と自作の合成図のみ。

### D-27 Issue #2 B-2 比較

斜線に代え、電波弧の右下に丸囲みなしの感嘆符を配置した。42×42 SVG、線幅3.5、通常グレー、ヘッダー上の配置を維持し、交差部はパスを短くして透過のままとした。感嘆符の外形高さは約19px。旧Bの寸法を照合できていないため倍率は未確認。R02 メインメニューの未接続表示で、斜線候補とB-2を等倍・4倍で比較し、Bluetooth・電池領域の画素一致を確認した。無効・接続済みへの切替は未実施。試験後に従来素材を復元し、RETROの配置ハッシュと両BMPを再照合した。正式採用は比較レビュー待ち。[実機比較](d27-wifi-b2-device.png)

### Issue #2・#3 正式反映とC案試験

- D-27／#2。承認済みB-2を正式SVGとパッケージへ反映した。実機の通常版181ファイルをSHA-256照合し、両ブートBMPの一致を確認した。接続済み・Bluetooth・電池素材は維持。Wi-Fi無効・接続済みの切替は最終回帰に残す。公開ブランチ側は既存の公開済み入力にB-2だけを反映して別途監査した。[承認時の実機比較](d27-wifi-b2-device.png)
- D-20／#3。muxplore.iniで通常グリフ影を0、フッター背景を #151515、Alphaを204とし、R03 ゲーム機種選択とR04 ゲームタイトル一覧を撮影した。先頭ボタンは両画面・比較前後とも左端16・上端446・24×24px。R03の非選択PCE右下の暗色画素は49→0。R04の同じ箱絵範囲170×155は画素一致。フッター帯の右端サンプルはRGB(1,1,1)から(18,18,18)に変わった。実機で確認した背景範囲で説明と記号を判読できた。別の明色背景での実機試験は未実施。C案のINIは復元済み。正式採用はレビュー待ち。[実機フッター比較](d20-footer-c-device.png)

### D-20 C案正式採用（Issue #3）

実機比較のユーザー承認により、R03 ゲーム機種選択とR04 ゲームタイトル一覧で共有する `muxplore.ini` の `LIST_DEFAULT_SHADOW_ALPHA=0`、`FOOTER_BACKGROUND=151515`、`FOOTER_BACKGROUND_ALPHA=204` を正式採用した。通常版181件・起動画面付き版182件を再構築し、パッケージ再現性と両版のCatalogue監査に合格。実機の通常版全181ファイルをSHA-256照合し、両ブートBMPとRETRO選択を維持した。別の明色背景での実機確認とR03の2段目は最終回帰に残す。正式反映レビューまでIssueはOpen。[承認済み実機比較](d20-footer-c-device.png)

### Issue #4　ゲーム内背景・フッターの経路照合

- D-30。既存 `image/wall/muxretro.png` 候補は640×480、全画素が不透明 #151515。実機のRETROとMONOを読み取り比較し、ゲーム内専用INI、同名壁紙、SDL用の `image/background.png` は両テーマで見つからなかった。MONOの不透明表示はユーザー観測で、比較時のランタイムと描画差は未特定。
- 照合ソース `876f00d5499a2f6a5e76e52c2b711b478980feb2` のPicklesは共通壁紙を空画像で初期化し、ポーズ初期化から専用壁紙のロードを呼ばない。画面背景のAlphaを0、全画面の黒い減光レイヤーをAlpha200に設定する。SDLの一般背景はゲーム映像より背面で、不透明な映像なら描画も省略される。上位・サブメニューの全面に試験PNGを挿入する標準経路は確認できなかった。[自作色による静的な合成比較](d30-pickles-composition.png)
- D-23。Picklesは上位・サブメニューで共通フッター描画を呼ぶ。上位は通常A/B、情報系サブメニューはBのみ、設定系は行の操作種別によりAまたはLRが先頭となる。比較基準は通常画面のA左端X16・上端Y446・外径24px。ゲーム内の実測値・間隔・判読性は未確認。
- 作業開始時はRETROのメインメニューで、実行中のゲームは無く、Picklesの通常終了経路に永続メモリ保存がある。ゲーム起動、端末設定変更、候補PNG配置は実施していない。次の実機確認では、ユーザーが意図して起動する同一タイトル・同一ランタイムで、RETROの上位メニュー、情報（Bのみ）、設定（AまたはLR）の原寸PNGを取得する。MONOは同条件の既存画像またはユーザー取得画像があれば読み取り比較する。端末のテーマ適用・終了操作は利用者の判断に委ね、試験PNGの挿入は対応経路を確認するまで保留。

### Issue #10　P0採用とGit管理候補

公開P0統合コミット `04d32226f37add4b5e61e1a02efb42a8c00fc82e` はユーザー承認済み。独立レビューは差分・文書・報告に基づき、独立ビルド再実行と実機検証は未実施。

Git設定候補は対象パスだけをLF化し、原本・履歴証跡・バイナリを保護する。既存の追跡済み素材への公開判断は第三者権利台帳で続ける。公開168／169件、ローカル181／182件を区別する。保留Catalogue65パスと選択グリフ4キーは継続。Windowsの同一ツールでGitの自動改行設定が異なる2つのクリーンチェックアウトを監査する。実機・他OS・別圧縮器は未検証。今回のGit管理候補の正式採用は次のレビュー待ち。

### Issue #4　ゲーム内背景・フッターのPC照合

- **D-30**。過去に読み出したMONOとRETROでは明示された共通背景Alphaが255で、実機のテーマ探索では専用壁紙が確認できなかった。Picklesの初期化は壁紙を空画像にし、LVGL画面を透明、全画面減光を黒・Alpha200に固定する。一般背景はゲーム映像の下で、不透明なゲーム映像時は描画を省略する。この範囲で標準テーマによる全面不透明化の経路は見つからず、MONOで不透明となったユーザー観測の経路は未特定。[静的合成図](d30-pickles-composition.png) · [Pickles初期化](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/retro/ui/ui_pause.c#L1048)
- **D-23**。公開RETROの共通値を使う場合、左揃えコンテナ12px＋グリフ左余白2pxで先頭描画枠はX14、44pxフッターの垂直中央に28px枠を置くと上端Y444。通常画面のA実描画（X16、Y446、24×24）は参考値。Bのみの情報画面、LRを先頭にする設定行ではSVGの輪郭・幅・ラベルが異なる。グリフ右余白6px、ラベル右余白2pxに次グリフの左余白2pxが続き、複数記号の間隔はフォント・言語と項目順に依存する。[フッター描画](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/common.c#L1676)
- 再開後は同一タイトル・ランタイムで上位、情報（B）、設定（A／LR）を640×480で取得し、各先頭・後続記号の外接矩形、ラベルとの間隔、背景との視認性を測る。既存ゲームの起動・終了は利用者が通常利用で行う。今回の値は静的予測で、実測・設定変更なし。

### Issue #5　ヘッダーの現行と統一候補

[既存B案](R-REVIEW-003.md)のR02 メインメニューは壁紙の4色マークと時計X112、他画面はマークなし・時計X20。ヘッダー44pxと右余白20pxは共通。意図された差で、ほかに実機固有差があるか未確認。統一候補はR02の壁紙からマークだけを除き、画面別の時計左余白をX20へ揃える。状態グリフ・配色・他画面には波及させない。既存の壁紙と画面別設定で実装できる構成。下地・状態記号を自作の簡易図形に固定し、各640×480で比較した。実装・採用は未実施。[比較PNG](issue-05-header-static.png)

### Issue #6　起動と電源OFF充電の配置判定

保全済みMONO時およびRETRO時の共有BMP二種（4現物）はすべてSHA-256 `2126c8e23898ca27d0c7ce17454aedd69f6a8aafd5ae515f29394fd9b5b34bff`。比較した共有BMPは同じだが、MONOの別時点の表示・上書き経路はこの結果だけで確定できない。承認済みRETRO起動原本は `6a5d1f20097c9ca248272152fec0d589d45ce251091a23aed7986ff279e0d22d`。既存R15充電プレビューは起動原本と全画素一致し、独立した充電原本は確認できない。

標準処理は解像度別→共通位置で起動と充電のロールを探索し、起動がなければ内蔵既定、充電がなければ更新後の起動BMPをコピーする。通常版は両方なし、起動付き版は起動のみ。通常版の標準適用も既存BMPを維持する保証はない。統合案の条件は、独立承認済みの640×480・24bitの起動と充電素材を `image/bootlogo.bmp`・`image/charge.bmp` として別々に収録し、`/mnt/boot/bootlogo.bmp` と `/mnt/boot/bat/battery_charge.bmp` を個別退避して適用・再適用・復元を照合すること。現行2版を維持し、パッケージ変更・実機操作は未実施。[既存適用経路](../first-run-follow-up.md) · [パッケージ仕様](../verification-package.md)

### Issue #7　A-2 充電中の11段階候補

80×42の外形と充電ゴールドのランタイム着色を維持。バー端を段階ごとに5.6 SVG単位ずつ伸ばし、中央の稲妻周囲を `fill-rule=evenodd` のパスで実透過にした。外部参照、マスク、切り抜き素材を追加していない。通常残量SVGには変更なし。11点のSHAは全て異なり、resvgの46×24代表キャンバスで隣接差は30〜48アルファ画素。100%のバー内部に完全透明の画素を確認した。既存のSVG形状監査を11点すべてが通過し、上流PlutoSVGにはevenoddパーサーがある。実機側の同一レンダラーでの最終判読性は未確認。

Andromedaの選択は報告値を10%刻みに切り捨て、95%以上は100。25／50／75%の報告値では20／50／70を選ぶ。候補は比較領域のみ。収録パッケージに混入していない既存公開版のPC監査は合格。[静的比較PNG](issue-07-battery-static.png) · [SVG候補](issue-07/) · [残量選択のソース](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/platform/battery.c#L227)

### Issue #8　標準ソフトウェアキーボードの配色候補

共通 `init_osk` は検索・コレクション名・ネットワーク入力等でLVGLのボタン行列を作り、`apply_osk_theme` が `theme.osk` を通常／選択状態へ適用する。公開RETROの共通INIに `[keyboard]` がなく、上流既定の背景 #100808、キー #282525、選択 #F7E318 を継承する。共通INIに標準 `OSK_*` キーを指定すれば配色を変えられる。操作ガイド・配列・寸法・アルファは候補で変更しない。端末ターミナルも同じ配色適用関数を呼ぶため、全画面への適用前に影響確認が必要。アプリ独自のキーボードや実際に観測された入力画面は未特定。

候補はRETRO背景 #151515、キー #202020、選択 #729186、文字 #E8E8E8／#151515。塗りつぶし色の静的コントラストは通常約13.30:1、選択約5.31:1。静的図では同じ自作の代表配列とダミーテキストを使用。パッケージと実機には未反映。[比較PNG](issue-08-keyboard-static.png) · [INI候補](issue-08/keyboard-candidate.ini) · [描画ソース](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/osk.c#L240)

### Issue #5 C案　共通ヘッダー

R02 メインメニューの既存マーク部分だけを透過PNGへ分離した。通常の共通壁紙対応画面では、候補を `image/wall/default.png`、共通の `[date] PADDING_LEFT=112` として使う。R02の専用壁紙・右ステータス設定は維持する。44px高さ・右余白20px、24時間／AM・PMの比較条件を固定した。静的Noto Sans JP 20pxで候補時計の右端は211px以内で、右表示のモデルX470以降と分離する。中央の長い日本語タイトルを同じ行に置くモデルではX50–590を占有し、両側と競合した。

上流は解像度別／画面別／言語別・動的壁紙を優先し、タイトルと時計は独立したラベル、タグ・並び替え表示は時計を右へ押す。壁紙やモジュール固有描画が共通マークを隠す画面、タイトル・タグの併用画面、壁紙ロードを呼ばないゲーム内メニューは一律適用を保留する。アートを隠す回避・端末設定変更は行わない。[静的比較](issue-05/header-c-comparison.png) · [候補の設定とマーク](issue-05/) · [画像探索](https://github.com/MustardOS/frontend/blob/876f00d5499a2f6a5e76e52c2b711b478980feb2/common/ui/image.c#L451)

### Issue #6 C案　単一パッケージ／充電画面B案

独立した充電B案は背景 #151515、既存4色、充電金 #B39B66 のバッテリー・稲妻、#E8E8E8 のCHARGING。固定画像に残量は描かない。PNGからRGB BMPへ変換し、既存監査のBMP検査で両素材が640×480、24bit BI_RGB、画素オフセット54と一致した。起動BMPは承認原本と全バイト一致。充電BMPのSHA-256は `71e9c54a3f83bd2e82d67116e8a333c4afc020a1c4097a8f6056e22e43f6e93d`。

既存監査済み起動付き版に `640x480/image/charge.bmp` だけを加え、既存と同じ順序・ZIP_DEFLATEDでPC上の候補を2回構築。170件のパス・CRC・全収録バイトと反復一致を確認し、169既存ファイルは不変。候補SHA-256は `68394e06cc5982adf4df9243eec2679b85d3e667caec08807d21c5a5274371bf`。試験ZIPは非公開。現行パッカー・CIは2版を監査するため、採用時は両素材の必須化・ロール別形式と出所・単一出力と固定台帳・導入復元文書を同期する。素材または形式不正時は失敗させ、起動と充電の取り違えを検出する。今回の公式ビルドは既存2版を維持した。

標準処理では解像度別・共通の起動／充電素材を探索し、充電素材がない場合に起動を流用する。承認後も実機への書き込みは個別承認と両共有BMPの個別退避・再適用後照合・復元が前提。MONOは変更対象外。[静的比較](issue-06/boot-charge-comparison.png) · [独立充電PNG](issue-06/charge-source.png) · [標準適用の既存記録](../first-run-follow-up.md)

### Issue #7 Cサイズ　A-2の連続バーと透過

比較済みA-2の稲妻を基準に115%（高さ16→18.4 SVG単位）とした。旧公開版の稲妻とは形状寸法が異なるため、倍率の基準を明記する。80×42外形、充電色の着色経路、通常残量素材は維持。バー端は各段5.6単位ずつ伸び、バー上下を稲妻周囲の実透過より外に残して連続させた。resvgの46×24静的描画で全隣接段階に35〜56アルファ画素差、全11点の実透過、全SHAの一意性、既存SVG形状監査を確認。標準PlutoSVGでの実機の明瞭さは未確認。[静的比較](issue-07/battery-c-comparison.png) · [11点](issue-07/)

### Issue #8 B案　共通キーボードのRETRO配色

候補は `[keyboard]` の8色キーだけ。共通INIとの合成で既存14セクションの値が一致することを確認した。通常ラベル13.30:1、選択5.31:1は静的配色の計算。共通OSKの検索・ネットワークなどで使用可能だが、同じ設定を参照するターミナルの見え方、アプリ独自のキーボード、実機のフォーカス・操作は未確認。候補INIを既存パッケージに同梱していない。[配色比較](issue-08/keyboard-b-comparison.png) · [候補INI](issue-08/keyboard-b.ini)

### Issue #5〜#8 一括レビュー後の反映

- #5はC案を基本方針とする。まず共通壁紙で表示が完結し、中央タイトル・タグとの競合がないことを確認した画面に限定して、画面別壁紙と時計X112を対にする。R02は維持し、既存の個別・動的壁紙を上書きしない。中央タイトルやタグが選択で変化する画面、ゲーム内など壁紙を描かない画面は保留し、現行表示を維持する。ヘッダー全面への設定変更は今回行わず、適用画面を再レビューする。
- #6〜#8は承認済み公開可能差分をパッケージへ統合。単一170件、SHA-256 `cc6d36fc075ae33acb9ad5cee28a8cdf800b98a254683015f5e1470c0d46cdc1`。旧起動付き版から充電BMP1件を追加し、充電中SVG11件・共通INI1件のみを更新。実機での起動・充電、描画と操作の残件はIssue #11。端末未操作。
