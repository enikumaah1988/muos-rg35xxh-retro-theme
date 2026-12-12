# R-REVIEW-004・005 機種・アプリアイコン

[承認済みの実装方針](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7456159685)

[原本44点・SHA-256・参照キーの対応表](../../materials/catalogue-grid.json)をビルド時に検証し、RETRO内の `catalogue/Folder/grid/640x480/` と `catalogue/Application/grid/640x480/` に52ファイルを収録します。原本PNGは制作済みv0.3と全点一致。8件は公式Catalogue表記と原本名の両方を収録しています。原本をツリーに重複登録せず、共有Catalogueには書き込みません。

| 種別 | 照合結果 |
| --- | --- |
| Folder | Andromeda db2a3bd0の `/opt/muos/share/info/manifest/core.json` のCatalogue名と照合。例として `Nintendo SNES-SFC` は `Nintendo SNES - SFC` も登録。原本名は同名フォルダー用候補です。個々の端末における割当は未確認です。 |
| Application | 公式のPortMaster、RetroArch、PPSSPPのランチャー `ICON` と、内蔵Archive Manager、Task Toolkit、Mustard Terminalのキーを照合。`app` はICON未指定時、`default` はCatalogue既定値です。専用原本のない `logo_2048`、`scummvm`、`vtree` 等には個別画像を追加せず、標準フォールバックに任せます。 |

## 探索順と競合

公式タグ `2606.0_Andromeda`（`876f00d5`）の [構成](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/common/config/config.c#L450-L461) · [Catalogue探索](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/common/content/catalogue.c#L115-L216) · [キーとフォーカス](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/common/ui/grid.c#L48-L180) · [アプリ固有画像](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/common/ui/glyph.c#L255-L311) · [拡張子順](https://github.com/MustardOS/frontend/blob/2606.0_Andromeda/common/base/image_ext.c#L4) を参照。

- Folderは拡張子を除いたフォルダー名を先に、割当Catalogue名を別名として探索します。Applicationは実際のglyph/ICON値を使います。
- アプリフォルダー内の固有画像を先に探索します。同じ探索内では拡張子が外側で、解像度別がその拡張子の共通画像に先行します。従って固有SVGが解像度別PNGより先になる場合があります。
- Catalogueは各拡張子内でテーマの個別名・別名、共有の個別名・別名、テーマdefault、共有defaultの順です。各グループで640×480を共通より先に確認します。共有の個別PNGはテーマdefault PNGに、共有SVGはテーマPNGに先行し得ます。
- 今回は `_focused` を追加せず、フォーカス専用画像が見つからないケースでは通常画像を流用し既存の緑枠で選択を示します。既存のアプリ／共有側のフォーカス専用画像は標準処理に従います。

## 静的検証

`python tools/check-catalogue-grid.py <package>` を通常版163件・起動画面付き版164件で実行し、ZIP整合性、拡張子・解像度・個別名・別名・既定画像・アプリ固有画像と焦点状態の順序を確認しました。プレビューには同じ解決モデルが選んだ試作パッケージ内の画像を使用しています。[プレビュー別の解決結果](catalogue-resolution-results.json)

- R03 [通常](R03-system-selection.png) · [選択なし](R03-system-selection-unfocused.png) · [未知の機種を選択](R03-system-selection-alternate-focus.png)
- R07 [通常](R07-applications.png) · [選択なし](R07-applications-unfocused.png) · [未知のアプリを選択](R07-applications-alternate-focus.png) · [アプリ固有画像優先の試験](R07-applications-own-image.png)

フォルダー名は検証用の例、右端の未知項目はダミー、OWNはアプリフォルダー内に画像がある場合の試験用合成バッジです。実機データや実アプリの画像ではありません。4×2と既存緑枠を維持し、R03/R07のヘッダーはR-REVIEW-003版と同一です。実機での割当、共有素材との競合、インストール後の挙動は未検証です。
