# RETRO v0.3 デザインと素材配置

RG35XX Hの640×480に合わせたレトロミニマル。基準はAndromeda 2606.0。背景は#151515、アクセントは#729186、#B39B66、#9C6969、#76839C。フォントはmuOSの標準日本語フォントを優先する。

起動・再起動・終了は52pxの角丸正方形4色と控えめな機種名。再起動は「Restarting」、終了は「Good night.」。スクリーンセーバーは4色が順に点灯する3.2秒の無音動画。動画の実機ループは未検証。

メインは左から ゲーム・お気に入り・履歴・アプリ、次の段に 情報・設定・再起動・終了。標準の遷移と操作を維持する。ヘッダーは時刻、電池、Wi-Fi、Bluetooth。電池は通常緑、低残量赤、充電黄。Glyph Onlyは実機で選ぶ項目。4色マークは添付のメイン壁紙を利用する。

Explorerの機種は4×2、ゲーム・お気に入り・履歴は左60%／右40%と7件を目標にする。アプリは4×2、設定・情報・詳細は標準レイアウト。Explorerのゲーム表示をリストにするには標準のコンテンツグリッド設定を無効にする。右側のボックスアート位置、表示件数、日本語ラベルは実機で確認する。画像・紹介文等はMONOと共用するCatalogueが管理する。充電専用画面の新規実装は対象外。

| 素材（materials/working 相対） | 実装先（theme/RETRO 相対） |
|---|---|
| glyph/muxlaunch の8 SVG | image/grid/muxlaunch と glyph/muxlaunch に同名で配置 |
| glyph/header、footer、muxconfig、muxinfo、muxconnect、muxoption | 同じ glyph 配下の画面別パス |
| image/wall/muxlaunch.png | 同じパス |
| reboot.png、shutdown.png、screensaver.mp4、screensaver.png | image/ 配下。静止画の使用は選択したセーバー方式による |
| header_scheme.ini | scheme/global.ini にステータス用3セクションを統合 |
| bootlogo.bmp | 将来の候補は image/bootlogo.bmp。共有ブート領域と復元確認まで素材側に保管 |
| catalogue_candidates、design_only、GIFと素材プレビュー | 素材として保管。ダイアログの実装は標準配色 |

再生成スクリプト3本は受領版を保持。再生成は既存成果物を上書きし得るため、別の作業コピーで実施する。依存は素材READMEを参照。試作では既存メディアを同一バイトで配置し、独自の図柄は追加していない。

静的確認元は公式Andromedaの [テーマ設定](https://github.com/MustardOS/frontend/blob/876f00d5/common/display/theme.c)、[画像解決](https://github.com/MustardOS/frontend/blob/876f00d5/module/muxshare.c#L1832)、[梱包形式](https://muos.dev/themes/zipping)。
