# RETROの全画面レビュー

対象はRG35XX H / Andromeda 2606.0 / 640×480です。全15画面一覧と下のR01〜R15が現行の静的レビュー入口です。比較資料には各対応時点の画面を残しています。実機の記録は現行SDの保全・復元検証後に別途取得します。

![全画面一覧](retro-contact-sheet.png)

[選択状態の比較](R02-selection-states.png) · [ヘッダー状態の比較](R02-header-states.png) · [スクリーンセーバーGIF](R12-screensaver.gif) · [設定・素材の参照履歴](render-references.json) · [レビュー台帳](review-log.md)

| ID | 画面 |
| --- | --- |
| R01 | [起動画面](R01-boot.png) |
| R02 | [メインメニュー](R02-main-menu.png) |
| R03 | [ゲーム機種選択](R03-system-selection.png) |
| R04 | [ゲーム一覧](R04-game-list.png) |
| R05 | [コレクション](R05-collection.png) |
| R06 | [履歴](R06-history.png) |
| R07 | [アプリ](R07-applications.png) |
| R08 | [設定](R08-settings.png) |
| R09 | [情報](R09-information.png) |
| R10 | [ゲーム詳細情報](R10-game-details.png) · [紹介文・欠損・通常ヘルプ](R-REVIEW-012-help.md) |
| R11 | [ダイアログ](R11-dialogue.png) |
| R12 | [スクリーンセーバー](R12-screensaver.png) |
| R13 | [再起動](R13-reboot.png) |
| R14 | [終了](R14-shutdown.png) |
| R15 | [充電](R15-charge.png) |

## 素材と実装との差

制作済みv0.3素材、採用済みの改訂素材、公開用に作成した架空データを使っています。出所が確定していない標準フォールバックは記号グリフに置換しています。R01とR15は専用充電素材がない場合の流用経路として同じv0.3起動BMPを表示します。R12のGIFは元の3.2秒MP4を12fpsで確認用に変換したものです。

両テーマのゲーム名・アートは共通のダミーデータです。公式Noto Sans JPは文字描画だけに使いました。TTFは同梱していません。LVGLとの差、メニュー情報・文字の省略、フッター操作、動作・起動・動画の実機検証状況は[共通のプレビュー手順](https://github.com/enikumaah1988/muos-rg35xxh-personal-config/tree/implementation-preparation/docs/preview-guide.md)を参照してください。

## 再生成

[公開プレビューの生成手順](https://github.com/enikumaah1988/muos-rg35xxh-personal-config/tree/implementation-preparation/docs/github-review-workflow.md)の公開入力を使用します。画像と動画の差し替えはレビュー入力だけに適用し、実装済みパッケージの構成やデザインは変更していません。

## ライセンス確認

MustardOSはGPLv3を掲示し、公式資料は画像フォールバックを説明しています。実機収録の各画像・改変素材まで個別に適用できる根拠は揃っていません。Font SoftwareのOFL条件と、そのフォントで描画したPNGの条件を区別しています。公開画像87点の判定とBluetooth・機種図柄の確認対象は[第三者権利のファイル別棚卸し](../third-party-rights.md)を参照してください。[MustardOS利用条件](https://muos.dev/docs/tou) · [公式テーマリポジトリ](https://github.com/MustardOS/theme) · [OFL FAQ](https://openfontlicense.org/ofl-faq/)

[R-REVIEW-003 B案の静的検証](R-REVIEW-003.md)

[R-REVIEW-004・005 素材対応・静的検証](R-REVIEW-004-005.md)

[R-REVIEW-006・013・014 選択表示・長い機種名・図柄案](R-REVIEW-006-013-014.md)

[R-REVIEW-014 第2図柄案と実寸比較](R-REVIEW-014-redesign.md)

[R-REVIEW-014 承認済み素材の採用とSFC・PCE再レビュー](R-REVIEW-014-adoption.md)

[R-REVIEW-014 SFC・PCE最終採用と検証](R-REVIEW-014-final.md)

[R-REVIEW-006 リストC案の5画面比較](R-REVIEW-006-list-C.md)

[R-REVIEW-008・009 アート配置と代替画像B案](R-REVIEW-008-009.md)

[R-REVIEW-008 余白B案・新旧比較と推奨設定](R-REVIEW-008-padding-B.md)

[R-REVIEW-007 フッター配色B案・比較と静的検証](R-REVIEW-007-footer-B.md)

[R-REVIEW-010 ダイアログB案・選択状態比較と静的検証](R-REVIEW-010-dialogue-B.md)

[R-REVIEW-011 メインメニュー中央配置・88px・全8選択状態](R-REVIEW-011-main-menu.md)

[現行設定とパッケージの固定台帳](../release-package-manifest.json) · [リリース準備と実機検証の入口](../release-readiness.md)
