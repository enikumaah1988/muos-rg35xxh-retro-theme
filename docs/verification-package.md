# RETRO v1.0.0の配布パッケージ

RG35XX H / Andromeda 2606.0 / 640×480専用です。この手順とSHA-256は、[v1.0.0タグ](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/releases/tag/v1.0.0)を入力とする配布物に適用します。収録される `version.txt` はOS互換値 `2606.0` です。テーマの変更履歴は[CHANGELOG](../CHANGELOG.md)を参照してください。

## 再構築

クリーンなチェックアウトから実行します。Git属性で設定・文書・コードの改行をLFに固定し、ライセンス原文、配布素材、原本、既存のCatalogue台帳、過去の検証記録はGitの収録バイトを維持します。Windowsの同一ツール環境で `core.autocrlf=true` と `false` の両設定を検証しています。素材の再生成は不要です。ビルドはPython標準ライブラリ、監査は加えて `git` と `ffprobe` を使用します。以下の監査コマンドは単一候補を2回ビルドし、バイト一致、固定台帳、入力のSHA-256、収録設定とメディア形式を照合します。ビルド対象の出力先はGit管理外に置きます。

```text
python tools/audit-release-package.py --output ../retro-verification
```

ビルドだけを行う場合は次のコマンドを使えます。

```text
python tools/package-theme.py --output ../retro-verification/RETRO.muxthm
```

監査環境はPython 3.13.3、zlib 1.3.1、ffprobe 9.1です。Git 2.49.0.windows.1を使用しました。別OS、別Python／zlib、別圧縮器とのバイト互換は未検証です。台帳の更新が必要になった場合は `--record` で別ファイルへ出力し、差分の理由を確認してから反映します。

## CIでの監査

[RETRO package audit](../.github/workflows/package-audit.yml) はPRの作成・更新などで、Draftを含め公開入力をWindowsの1ジョブで監査します。手動実行は、ワークフローが既定ブランチに配置された後にActions画面の **Run workflow** から対象ブランチを選択します。Draft PRの段階ではPRイベントにより起動します。CIはユーザー承認済みで、[初回PR実行](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/actions/runs/48955474505)は合格です。手動起動は未検証です。

依存は公式Python 3.13.3のWindows x64埋め込み版（zlib 1.3.1）とGyanのffprobe 9.1 full buildです。取得URL、SHA-256、checkout Actionの固定SHAはワークフローに記載しています。ランナーは `windows-2025` を指定します。イメージ更新を固定できないため、実際のイメージ・OS・Git・Python・zlib・ffprobe・監査対象コミットをログに記録します。

ローカルと同じ監査スクリプトで単一候補を反復ビルドし、固定台帳、ZIP・収録パスとSHA-256、有効INI、素材、機密情報パターンの検査を行います。不一致はジョブを失敗させ、台帳の更新・成果物の公開・自動リリースは行いません。

## 構成とSHA-256

| 配布物 | 件数 | SHA-256 |
| --- | ---: | --- |
| `RETRO.muxthm` | 184 | `c934570ecc2a574a6f11f7b9267e334402129df896c06559b4f82830d74a9008` |

テーマ入力114件、Catalogue画像65件、ライセンス原文2件・通知1件、独立した起動・充電BMP各1件です。収録ロールは `640x480/image/bootlogo.bmp` と `640x480/image/charge.bmp`。両方とも640×480、24bit、非圧縮BI_RGBです。起動はv0.3原本、充電はIssue #6 B案を可逆gzipで保管し、ビルド時にBMPとして展開・ハッシュ照合します。固定台帳の充電ファイルのSHA-256は展開済みの収録BMPに対する値です。

旧ローカル検証版181／182件・Catalogue 65パスは別の非公開台帳で照合します。184件版は実機差分確認済みで、日常利用版として[適用・照合済み](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/issues/11#issuecomment-7658847529)です。171件で確認したCatalogue以外の119件はバイト一致し、既存結果を引き継ぎます。[固定台帳](release-package-manifest.json) · [リリース判定](release-readiness.md)

再開承認後、適用前に共有先 `/mnt/boot/bootlogo.bmp` と `/mnt/boot/bat/battery_charge.bmp` を個別に退避し、復元経路を確認します。共有ブートの書き込みを個別承認後に限り、適用・再適用・復元後の両BMPを個別照合します。[Issue #11の実機検証](device-validation.md#単一パッケージの総合回帰issue-11)

## 配布ファイルの照合

[v1.0.0のRelease](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/releases/tag/v1.0.0)に `RETRO.muxthm` と `SHA256SUMS` を添付します。同じフォルダーに保存し、Linux等では `sha256sum -c SHA256SUMS`、PowerShellでは `Get-FileHash -Algorithm SHA256 RETRO.muxthm` で上表の値と照合します。

## 旧候補の記録

以前のフッター比較では、当時の直前候補との差分は `muxplore.ini` と `muxhistory.ini` の2件でした。

第1回の実機検証候補 `c98ee814541ab816ef1628d747ab560ec2a7cff2` は、通常版 `207581c0e4569ac09e53773624b1a5008f91a56f4ce92695b93e365e4f26ce93`、起動画面付き版 `b1573ee0e427565ab73071a9752f2725cfa583aa2289d5df4717c4f0c7521f43` です。C案の前の比較値として保持します。

直前の171件候補のSHA-256は `0fc62faacdcd2c3d4fb713f7c847750e95f1e1af31dfae21f07394ed1a442edc`。184件ではCatalogueの52パスを置換し、13パスを追加しました。
