# RETRO v1.0候補の検証パッケージ

RG35XX H / Andromeda 2606.0 / 640×480専用です。この手順とSHA-256は、公開ブランチを入力とする候補に適用します。収録される `version.txt` はOS互換値 `2606.0` です。テーマの変更履歴は[CHANGELOG](../CHANGELOG.md)を参照してください。

## 再構築

クリーンなチェックアウトから実行します。Git属性で設定・文書・コードの改行をLFに固定し、ライセンス原文、配布素材、原本、既存のCatalogue台帳、過去の検証記録はGitの収録バイトを維持します。Windowsの同一ツール環境で `core.autocrlf=true` と `false` の両設定を検証しています。素材の再生成は不要です。ビルドはPython標準ライブラリ、監査は加えて `git` と `ffprobe` を使用します。以下の監査コマンドは2種類をそれぞれ2回ビルドし、バイト一致、固定台帳、入力のSHA-256、収録設定とメディア形式を照合します。ビルド対象の出力先はGit管理外に置きます。

```text
python tools/audit-release-package.py --output ../retro-verification
```

ビルドだけを行う場合は次のコマンドを使えます。

```text
python tools/package-theme.py --output ../retro-verification/RETRO.muxthm
python tools/package-theme.py --bootlogo materials/working/bootlogo.bmp --output ../retro-verification/RETRO-with-boot.muxthm
```

監査環境はPython 3.13.3、zlib 1.3.1、ffprobe 9.1です。Git 2.49.0.windows.1を使用しました。別OS、別Python／zlib、別圧縮器とのバイト互換は未検証です。台帳の更新が必要になった場合は `--record` で別ファイルへ出力し、差分の理由を確認してから反映します。

## CIでの監査

[RETRO package audit](../.github/workflows/package-audit.yml) はPRの作成・更新などで、Draftを含め公開入力をWindowsの1ジョブで監査します。手動実行は、ワークフローが既定ブランチに配置された後にActions画面の **Run workflow** から対象ブランチを選択します。Draft PRの段階ではPRイベントにより起動します。CIはユーザー承認済みで、[初回PR実行](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/actions/runs/48955474505)は合格です。手動起動は未検証です。

依存は公式Python 3.13.3のWindows x64埋め込み版（zlib 1.3.1）とGyanのffprobe 9.1 full buildです。取得URL、SHA-256、checkout Actionの固定SHAはワークフローに記載しています。ランナーは `windows-2025` を指定します。イメージ更新を固定できないため、実際のイメージ・OS・Git・Python・zlib・ffprobe・監査対象コミットをログに記録します。

ローカルと同じ監査スクリプトで両版を反復ビルドし、固定台帳、ZIP・収録パスとSHA-256、有効INI、素材、機密情報パターンの検査を行います。不一致はジョブを失敗させ、台帳の更新・成果物の公開・自動リリースは行いません。

## 構成とSHA-256

| 候補 | 件数 | SHA-256 |
| --- | ---: | --- |
| `RETRO.muxthm` | 168 | `c234e00e2e76edf5c78028f8525d0455ca8cf1049ce00d9c176fc36fd464d149` |
| `RETRO-with-boot.muxthm` | 169 | `95cff3e7354d8354ed6c1b6fc08414540e6329d789d32ed129355a86bfaf27d8` |

両版にテーマ入力113件（作者表記を含む `credits.txt` を含む）、RETRO専用Catalogue画像52件、原文2件と通知1件（`LICENSE`、`LICENSE-ASSETS`、`NOTICE.md`）を収録します。起動画面付き版のみ `640x480/image/bootlogo.bmp` を追加します。BMPは640×480、24bit、非圧縮BI_RGB、画素オフセット54。動画はH.264、yuv420p、640×480、30fps、96フレーム、3.2秒、無音です。全パス・バイト数・SHA-256・出所・有効設定は[固定台帳](release-package-manifest.json)を参照してください。

ローカル検証版は通常181件・起動付き182件、Catalogue 65展開パスです。対応する非公開台帳で照合します。配布範囲は[リリース判定](release-readiness.md)に従います。

現行候補は承認済みP0設定とフッターC案を含みます。P0承認版から収録パス・INI有効値・バイナリは同じで、15件のテキスト収録ハッシュが改行の差で変わります。現行公開ビルドでの実機検証は未実施です。

通常版の適用でもAndromedaの標準処理が既定の起動BMPを共有領域へコピーする場合があります。専用充電画像がない場合は起動BMPを充電BMPへコピーします。実機作業の再開承認後、端末・SD・配置先を識別し、現行テーマ・設定・起動／充電BMPを退避して復元経路を確認します。対象版のZIPと配置ファイルを照合し、適用前後・再起動後・復元後に保護対象のハッシュを記録します。共有ブートへの書き込みは個別承認を要し、予期しない変更があれば復元手順に従います。[実機検証項目](device-validation.md)

## 旧候補の記録

以前のフッター比較では、当時の直前候補との差分は `muxplore.ini` と `muxhistory.ini` の2件でした。

第1回の実機検証候補 `c98ee814541ab816ef1628d747ab560ec2a7cff2` は、通常版 `207581c0e4569ac09e53773624b1a5008f91a56f4ce92695b93e365e4f26ce93`、起動画面付き版 `b1573ee0e427565ab73071a9752f2725cfa583aa2289d5df4717c4f0c7521f43` です。C案の前の比較値として保持します。
