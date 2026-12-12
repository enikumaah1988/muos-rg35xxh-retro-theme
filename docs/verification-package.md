# RETRO v1.0候補の検証パッケージ

RG35XX H / Andromeda 2606.0 / 640×480専用のローカル検証用です。収録される `version.txt` はOS互換値 `2606.0` です。テーマの変更履歴は[CHANGELOG](../CHANGELOG.md)を参照してください。

## 再構築

既存の公開パッケージ入力バイトを再現するため、クリーンなチェックアウトは `git -c core.autocrlf=true clone …` で作成します。このプロファイルで両版を監査しました。改行管理の見直しは別途レビューします。素材の再生成は不要です。ビルドはPython標準ライブラリ、監査は加えて `git` と `ffprobe` を使用します。以下の監査コマンドは2種類をそれぞれ2回ビルドし、バイト一致、固定台帳、入力のSHA-256、収録設定とメディア形式を照合します。ビルド対象の出力先はGit管理外に置きます。

```text
python tools/audit-release-package.py --output ../retro-verification
```

ビルドだけを行う場合は次のコマンドを使えます。

```text
python tools/package-theme.py --output ../retro-verification/RETRO.muxthm
python tools/package-theme.py --bootlogo materials/working/bootlogo.bmp --output ../retro-verification/RETRO-with-boot.muxthm
```

監査環境はPython 3.13.3、zlib 1.3.1、ffprobe 9.1です。チェックアウト時のINIの改行変換やZIP圧縮器の差はバイト比較に影響します。候補を再現する際はGitの収録バイトを維持し、監査環境を揃えます。台帳の更新が必要になった場合は `--record` で別ファイルへ出力し、差分の理由を確認してから反映します。

## 構成とSHA-256

| 候補 | 件数 | SHA-256 |
| --- | ---: | --- |
| `RETRO.muxthm` | 168 | `115d210d29a5710b5cbcc0ab86336849c7aeccb32d923cd7c4d7cc3036452c6f` |
| `RETRO-with-boot.muxthm` | 169 | `10d94bcb171eb13e7355653c15465704aed3aaf47847375b164eae5738db7bce` |

両版にテーマ入力113件（作者表記を含む `credits.txt` を含む）、RETRO専用Catalogue画像52件、原文2件と通知1件（`LICENSE`、`LICENSE-ASSETS`、`NOTICE.md`）を収録します。起動画面付き版のみ `640x480/image/bootlogo.bmp` を追加します。BMPは640×480、24bit、非圧縮BI_RGB、画素オフセット54。動画はH.264、yuv420p、640×480、30fps、96フレーム、3.2秒、無音です。全パス・バイト数・SHA-256・出所・有効設定は[固定台帳](release-package-manifest.json)を参照してください。

現行候補はフッターC案を含みます。前回候補との差分は `muxplore.ini` と `muxhistory.ini` のみです。適用前に[最新のSHA-256台帳](release-package-manifest.json)で照合してください。

通常版の適用でもAndromedaの標準処理が既定の起動BMPを共有領域へコピーする場合があります。専用充電画像がない場合は起動BMPを充電BMPへコピーします。両版で適用前・直後・再起動後のハッシュを採り、現行SD1・SD2でMONOへの切り戻しを確認します。現行の切り戻し基準は利用者が選択した `MONO` です。[実機検証項目](device-validation.md)

## 旧候補の記録

第1回の実機検証候補 `c98ee814541ab816ef1628d747ab560ec2a7cff2` は、通常版 `207581c0e4569ac09e53773624b1a5008f91a56f4ce92695b93e365e4f26ce93`、起動画面付き版 `b1573ee0e427565ab73071a9752f2725cfa583aa2289d5df4717c4f0c7521f43` です。C案の前の比較値として保持します。
