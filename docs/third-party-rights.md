# RETRO v1.0 第三者権利のファイル別棚卸し

監査対象はドラフトPR #1の `5d35da28a1b82c8ced66029e968789f3fe2babc8` です。RC-03の作者・ライセンス反映は独立静的PASSです。以下は正式配布前に残る権利事項の棚卸しです。後続の承認により、Bluetooth状態SVGを含む全素材を現在の実機検証候補に維持します。3つのTSVは棚卸し時点の判定と利用根拠の記録であり、差し替え候補の分類は今回の変更指示を意味しません。[現行素材の維持方針](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7459595194)[独立再レビュー](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7459400322)

[公開ファイル](third-party-rights-public.tsv)・[原本ZIP内](third-party-rights-source-zip.tsv)・[候補パッケージ内](third-party-rights-package.tsv)のTSVに、対象範囲、パス、SHA-256、出所、適用ライセンス、懸念、判定、対応、確認根拠、関連ソースを記録しました。同一ファイルでも、GitHubで公開されるパス、ZIP内のパス、候補パッケージ内のパスを別行にしています。

| 対象 | 行数 | 独自制作・配布可能と判断 | 第三者ライセンスに従い配布可能 | 配布対象外 | 追加確認が必要 | 差し替え候補 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| GitHub公開の追跡ファイル（レビュー画像87点を含む） | 408 | 291 | 2 | 15 | 96 | 4 |
| v0.3原本ZIPの内包ファイル | 149 | 129 | 0 | 5 | 13 | 2 |
| 候補パッケージの両版共通 | 167 | 147 | 2 | 0 | 16 | 2 |
| 起動画面付き版のみ | 1 | 0 | 0 | 0 | 1 | 0 |

「独自制作・配布可能と判断」は、生成コード・制作記録・原本バイト照合・目視の範囲で、RC-03の作者が権利を有する部分に適用した判定です。「配布対象外」は現行候補に正本として収録しない履歴・比較用パスです。同一SHA-256が採用先にある場合はTSVで参照します。「差し替え候補」は許諾根拠が得られない場合の優先対象です。

## 現行候補の照合方法

上の件数と判定は記載した基準コミットの履歴です。配布前は対象コミットの[固定台帳](release-package-manifest.json)、既存の公開原本ZIP・レビュー画像を各TSVのパス・SHA-256・出所・許諾・帰属に照合します。差分パスと派生物も個別に確認し、根拠が見つからない場合は保留します。既存公開や素材維持の承認がある場合も、電子表示・改変・再配布に必要な根拠を別途記録します。[リリース判定](release-readiness.md)

## 正式配布前に対応するファイル

### 優先度1　Bluetoothの図形商標

- **候補パッケージ**の `glyph/header/bluetooth_active.svg` と `glyph/header/bluetooth_normal.svg`。両SVGは同じ輪郭・同じSHA-256です。
- **GitHub公開**の `theme/RETRO/glyph/header/bluetooth_active.svg`、`theme/RETRO/glyph/header/bluetooth_normal.svg` と、`materials/working/glyph/header/` の同名2点。原本ZIPにも2点あり、`generate_header.py` の `bt` 定義が元の輪郭です。
- タイル合成の `docs/previews/retro-contact-sheet.png` や、`R02-header-normal.png`、`R02-header-offline.png`、`R03-system-selection.png`、`R07-applications.png` など、状態記号が表示される公開レビュー画像に影響します。TSVは過去の比較画像を含め、ヘッダーを継承する確認対象も個別に記録しています。

Bluetooth SIGのガイドは、電子表示でRunic Bを単独使用する場合について、ライセンシーが機能の有効化を示す用途を条件に挙げています。RETROの接続／未接続表示、配布用SVG、公開レビュー画像が許諾範囲に入る根拠は確認できませんでした。棚卸し時の分類は**差し替え候補**です。承認により `bluetooth_active.svg` と `bluetooth_normal.svg` を現行候補に維持し、電子表示・SVG再配布・公開原本ZIP・レビュー画像の利用根拠を正式配布前の確認事項として残します。根拠を確認できない場合は、対象パスと派生画像を基に公開範囲の見直しを提案します。[Bluetooth SIGの商標案内](https://www.bluetooth.com/develop-with-bluetooth/marketing-branding/) · [Runic Bの電子表示条件](https://www.bluetooth.com/wp-content/uploads/2023/08/BTLA_w_Brand_Guide.pdf#page=26)

### 優先度2　機種を想起させる輪郭

以下の**13収録パス**は追加確認です。候補内の共通接頭辞は `catalogue/Folder/grid/640x480/` です。

| 図柄と実装出所 | 候補パッケージのファイル | 確認する要素 |
| --- | --- | --- |
| FC・SFC・GBC・N64。R-REVIEW-014採用図柄 | `Nintendo NES - Famicom.png`、`Nintendo NES-Famicom.png`、`Nintendo SNES - SFC.png`、`Nintendo SNES-SFC.png`、`Nintendo Game Boy Color.png`、`Nintendo 64.png`、`Nintendo N64.png` | 筐体・カセット／スロット・画面とボタンの組合せ |
| GB・GBA・DS・FDS。v0.3原本 | `Nintendo Game Boy.png`、`Nintendo Game Boy Advance.png`、`Nintendo DS.png`、`Nintendo FDS.png`、`Nintendo Famicom Disk System.png` | 携帯機の配置、2画面とヒンジ、FDSのFC図柄流用 |
| MD・PCE。R-REVIEW-014採用図柄 | `Sega Mega Drive - Genesis.png`、`NEC PC Engine.png` | 筐体の中央円・スロットなど、機種を特定しやすい要素 |

生成コードのベクター記述と、改訂側の手描き記録・PNGを照合しました。照合範囲でこれらの公式写真・ロゴ画像の転載は確認できませんでした。機種外観や表示名の権利確認は残ります。原本ZIPには採用前のFC・SFC・GBC・PCE等があり、`materials/working/catalogue_preview.png` とZIP内同ファイルにも複数の旧図柄・名称が掲載されています。R03の個別・比較画像、`R03-R07-icon-*.png`、`R03-sfc-pce-review.png` は各掲載図柄の判断を継承します。[Nintendoの機種史](https://www.nintendo.com/en-gb/Hardware/Nintendo-History/Nintendo-History-625945.html) · [Nintendoの商標案内](https://www.nintendo.com/en-gb/Legal-information/Nintendo-s-Intellectual-Property-Enforcement-Program/IP-Enforcement-and-Legal-Frequently-Asked-Questions/What-are-Trademarks-/What-are-Trademarks-732161.html) · [SEGAの機器資料](https://www.sega.jp/mdmini/manual/pdf/m_jp_mdmini.pdf) · [PC Engineの機器資料](https://dds.konami.com/games/manual/pcemini/pce_manual.pdf) · [採用記録](previews/R-REVIEW-014-final.md)

`docs/previews/icon-redesign/proposal-ps.png` はPS筐体の未採用案として配布対象外です。採用中の `Sony PlayStation.png` は他機種と共用する光学ディスクの線画です。PortMaster採用図柄の工具箱、RetroArchのゲームパッド、PPSSPPの携帯機線画も同様に公式アプリのロゴ画像とは区別しました。表示名は互換識別に限定し、公式の推奨や提携を示す素材への転用時は別に確認します。[PlayStationの商標表示](https://www.playstation.com/en-us/legal/copyright-and-trademark-notice/) · [Catalogueの名前・図柄対応](../materials/catalogue-grid.json)

### 優先度3　互換機種名の文字表記

`640x480/image/bootlogo.bmp`、`image/reboot.png`、`image/shutdown.png` と、公開原本・展開物の同一素材、`R01-boot.png`／`R13-reboot.png`／`R14-shutdown.png`／`R15-charge.png` を追加確認としました。原本の `generate.py` はDejaVu Sansで「RG35XX H」を描画します。照合した画像にANBERNICのロゴ画像はなく、残る確認は互換機種の説明と非公式の帰属の伝わり方です。[ANBERNIC公式製品情報](https://anbernic.com/products/rg35xx-h) · [DejaVuライセンス](https://dejavu-fonts.github.io/License.html)

## 確認根拠と範囲

- **原本・公開画像**。原本ZIP149点のバイトと展開物を照合し、公開レビュー画像87点、原本のCatalogue図柄、SVG、電源系素材、改訂図柄を目視確認しました。図柄の根拠は生成コード、採用対応表、公開プレビューの参照履歴を併用しています。複合画像の小さいヘッダーは判別が難しい場合も継承元から確認対象にしています。比較対象のAndromeda素材438ハッシュと、RETROの候補・公開メディアにバイト完全一致はありませんでした。この照合は改変画像や商標・意匠の類似を判定するものではありません。[素材参照履歴](previews/render-references.json) · [MustardOSのGlyph Gallery](https://muos.dev/themes/glyphs)
- **WIFI／FONT-N／FONT-D**。無線状態は円弧と点の自作図柄で、Wi-Fi認証マークや語の焼き込みは見当たりません。Noto Sans JPとDejaVuのフォントファイルは公開ツリー・候補に同梱されず、画像の文字描画に使われています。画面保護MP4は四角形から生成した96フレーム・無音の映像です。[Noto Sans JPのOFL](https://github.com/google/fonts/blob/main/ofl/notosansjp/OFL.txt) · [OFLの描画出力の扱い](https://openfontlicense.org/ofl-faq/) · [DejaVuライセンス](https://dejavu-fonts.github.io/License.html)
- **LEGAL**。`LICENSE` はMITの原文テンプレートに作者を記入したもの、`LICENSE-ASSETS` はCC BY 4.0の英語原文です。後者は原文末尾にCC0による文面の提供を明記しています。フォント本体、実機や共有Catalogueの原画、依存の実行ファイルは今回の候補に含まれません。[MIT原文](https://spdx.org/licenses/MIT.html) · [CC BY 4.0法的条文](https://creativecommons.org/licenses/by/4.0/legalcode.txt)

公開されているZIP・レビュー画像の現状と候補の収録状態は維持しています。Bluetoothの利用根拠と筐体・名称の未確認事項、現行SDでの実機検証が残るため、正式配布は保留です。

## Issue #12 現行候補の差分調査

基準 `64917d904c60ad7e2deec0406362b3fc67fa2c0c` の単一170件と、#5反映後の171件を照合。追加は `image/wall/default.png`（SHA-256 `3c0332962675164d97316cdb700e0da6574392d773ffed30fd521ded88af69d5`）。既存のR02 メインメニュー専用壁紙から4色マークを抽出した作者素材で、Bluetoothや機種の描写を含まない。既存ファイルのバイト変更は共通・メイン画面の設定2件。各SHA-256、配布時の作者表示・通知は[固定台帳](release-package-manifest.json)を参照。

- パッケージは旧TSVの146件が同一パス・SHA-256。残る25件の差分には承認済みの充電素材、設定、共通壁紙が含まれる。既存v0.3原本ZIPの149件はすべて旧TSVと一致。公開済みレビュー画像123点のうち88点は旧TSVと同一パス・SHA-256。差分35点は存在・ハッシュを確認し、第三者記号や製品外観を含むかの個別判断は保留。
- Bluetoothの接続／未接続SVGはともにSHA-256 `2ccc961b310886b9a9078b78252eb2c270387d934b9674fa26cefaa8cfa8f79b`。原本・展開物・収録物の同一輪郭と、公開比較への派生を追跡する。公式ガイドはライセンシーによる機能有効化を示す電子表示を条件に掲げる。RETROの状態表示、SVGの再配布、原本ZIPとレビュー画像について、条件を満たす根拠は未確認。根拠が得られない場合の候補は、Runic Bに似せない中立的な接続状態図形。正式な差し替えと既存公開範囲の判断は別レビューとする。[Bluetooth SIG公式ガイド](https://www.bluetooth.com/wp-content/uploads/2023/08/BTLA_w_Brand_Guide.pdf#page=26)
- 公開候補52パスと保留のローカル65パスは別系列。保留分はP0台帳の65ハッシュと正本が一致。機種名、機器外形、参照図版、アプリ固有図柄の利用根拠は引き続き確認する。必要になった場合は用途を表す独自図形が候補。互換識別としての名称の扱いは図柄と別に確認する。[Nintendo公式案内](https://www.nintendo.com/au/legal/) · [SEGAの機種資料](https://www.sega.jp/mdmini/manual/pdf/m_jp_mdmini.pdf) · [PlayStationの権利表示](https://www.playstation.com/en-us/legal/copyright-and-trademark-notice/)
- CC BY 4.0はRETRO作者が許諾できる部分に適用し、商標権を許諾しない。独自制作、上流仕様の参照、第三者の図形・名称は別々に扱う。公式資料への掲載や既存の公開・デザイン承認だけでは利用許諾を確認できない。公開済み素材と配布候補の取り扱いは維持し、正式配布は保留する。[CC BY 4.0 第2条](https://creativecommons.org/licenses/by/4.0/legalcode.en)

## Catalogue一本化の権利判定（Issue #12・#14）

C案の45正本・65展開パスは、出所・承認配色・原本と展開物のSHA-256を非公開台帳で照合済みです。既存公開原本ZIP149件、レビュー画像123点、公開候補171件も従来の棚卸しと再照合しました。C案はPC上で184件の非公開候補を構築し、公開候補のCatalogue以外119件とバイト一致を確認しました。

現時点でC案の新規公開可を確定した正本は0点です。制作時の入出力の管理、作者の独自部分の許諾、製品名・機器外観・第三者素材の表示と再配布を別々に扱います。機能を抽象化した図柄は元画像の参照・作者の許諾範囲を先に確認します。製品を特徴付ける外観には、必要に応じて独自の識別図形を別レビューする候補があります。Bluetooth図形は標準の許諾条件に適合する根拠が引き続き未確認です。素材の代替・除外や新規公開は個別の承認後とします。[CC BY 4.0](https://creativecommons.org/licenses/by/4.0/legalcode.en) · [Bluetooth SIG公式ガイド](https://www.bluetooth.com/wp-content/uploads/2023/08/BTLA_w_Brand_Guide.pdf#page=26)

正式配布とIssue #11の公開候補切替は保留です。現行171件の固定台帳、パッケージ入力、CIは引き続き公開レビューの対象です。[#12の承認](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/issues/12#issuecomment-7655381515) · [#14の承認](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/issues/14#issuecomment-7655381020)

## 45正本の個別確認（Issue #12・#14）

原本と実装PNGの目視・SHA-256を照合し、図柄をA 独自汎用11点、B 機器外観参照33点、D 公式図形の近似1点に区分した。互換識別名称Cは42正本のキーに関係するため、図柄の分類と重ねて記録した。独自図柄のうち6点は図柄部分の制作根拠を独立レビューに回し、38点は参照・名称・利用範囲の確認を継続、1点は代替提案とした。個別判定は新規公開・配布の承認を意味しない。

PPSSPPの四つの多角形の配置は公式アプリアイコンと近似しており、採用素材の生成時の参照元と、該当図形そのものの改変・表示・再配布条件を確認する。上流コードのライセンスは画像利用の根拠と別扱い。根拠が得られない場合は独自の機能識別図形を別レビューに回す。Bluetooth Runic Bは引き続き電子表示とSVG再配布の許諾を別々に確認する。[PPSSPP公式配布ページ](https://play.google.com/store/apps/details?id=org.ppsspp.ppsspp) · [Bluetooth SIG公式ガイド](https://www.bluetooth.com/wp-content/uploads/2023/08/BTLA_w_Brand_Guide.pdf#page=26)

既存公開候補171件、原本ZIP149点、レビュー画像123点を台帳と照合。差分35点は単体の電池・Wi-Fi等の図形と、ヘッダーや機種名を含む合成物を分けて記録した。非公開184件の実機検証は権利判定と分離し、公開パッケージの差し替え・正式配布は保留する。[個別分類の承認](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/issues/12#issuecomment-7655608681)
