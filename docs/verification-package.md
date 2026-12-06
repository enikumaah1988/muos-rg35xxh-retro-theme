# RETRO v1.0候補の検証パッケージ

RG35XX H / Andromeda 2606.0 / 640×480専用のローカル検証用です。収録される `version.txt` はOS互換値 `2606.0` です。テーマの変更履歴は[CHANGELOG](../CHANGELOG.md)を参照してください。

## 再構築

Gitの収録バイトを保持したクリーンなチェックアウトのルートから実行します。Windowsで新しく取得する場合は `git clone -c core.autocrlf=false` を指定します。素材の再生成は不要です。ビルドはPython標準ライブラリ、監査は加えて `git` と `ffprobe` を使用します。以下の監査コマンドは2種類をそれぞれ2回ビルドし、バイト一致、固定台帳、入力のSHA-256、収録設定とメディア形式を照合します。ビルド対象の出力先はGit管理外に置きます。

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
| `RETRO.muxthm` | 164 | `d01c28af11213d0d9627576c07195ffb988418a9a139422f38217f1cddf15bd6` |
| `RETRO-with-boot.muxthm` | 165 | `5c25563c32d59437343f1e2f53b2b2822df3428781ae160ed24680c75180f622` |

両版にテーマ入力112件とRETRO専用Catalogue画像52件を収録します。起動画面付き版のみ `640x480/image/bootlogo.bmp` を追加します。BMPは640×480、24bit、非圧縮BI_RGB、画素オフセット54。動画はH.264、yuv420p、640×480、30fps、96フレーム、3.2秒、無音です。全パス・バイト数・SHA-256・出所・有効設定は[固定台帳](release-package-manifest.json)を参照してください。

クリーンなレビュー基準HEAD `686adc5ae38336909735db657ff4daa8e818ec6d` から再構築しました。直前の手元の試作に対して5つのINIと3つの識別テキストの改行・末尾空行が違い、設定値と表示内容は同じです。各レビュー文書にある当時の試作ハッシュは履歴です。現行候補の検証にはこの台帳のハッシュを使用します。

通常版の適用でもAndromedaの標準処理が既定の起動BMPを共有領域へコピーする場合があります。専用充電画像がない場合は起動BMPを充電BMPへコピーします。両版で適用前・直後・再起動後のハッシュを採り、MONOへ切り戻せることを予備SDで確認します。[実機検証項目](device-validation.md)
