# 素材・コードの出所とライセンス台帳

候補ビルドの収録物とGitHub上の開発・レビュー資料を確認しました。配置やバイト一致は[全収録ファイルの台帳](release-package-manifest.json)で追跡します。著作者・許諾範囲・正式なクレジットが未確定のため、以下の候補を正式配布物として承認する段階は保留です。

| 対象 | 出所と照合 | 配布判断・クレジット |
| --- | --- | --- |
| v0.3原本ZIPと `materials/working/` | ユーザー提供のChatGPT制作素材。ZIP149件を確認。Gitに収録された展開物の差分は履歴READMEの編集。Windowsの改行変換を有効にしたチェックアウトではPython3本とINI断片にも改行差が生じる。画像・動画のバイトは原本と一致 | 原本ZIP・候補素材・再生成コードの著作者表記と許諾範囲を確認 |
| 起動・電源PNG、画面保護動画、メイン・ヘッダー・各画面のSVG | v0.3と一致する収録パスは起動BMP込み142件。公式Glyph Galleryのファイル名は標準との対応情報 | 原画の権利者・クレジット確定待ち。公式バイナリの再配布扱いとは区別 |
| メイン壁紙・代替ゲームパッド | R-REVIEW-003のv0.3壁紙派生1件、R-REVIEW-009の透過ゲームパッド1件 | 派生元と変更の表記を確定 |
| Catalogueと改訂図柄 | [対応表](../materials/catalogue-grid.json)のv0.3原本44点と採用改訂7点。別名込み52パス、うち改訂の収録は10パス | 参照名・図柄の権利を確認。機種外観や製品名の商標・意匠に対し許諾があるものと扱わない |
| スキーム・識別テキスト、Python、Markdown | RETROの統合設定・ビルド・検証・レビュー資料。上流ソースは挙動を照合するために参照 | 独自コードと設定の許諾を決定。パッケージの `credits.txt` は現在 `RETRO / RG35XX H`。著作者と必要な派生元を承認後に追記 |
| 公開用プレビュー・GIF・提案画像 | 採用素材、公開用の代替記号とダミーデータ、既存動画の確認用GIF。試作・未採用図柄は履歴 | レビュー資料として扱う。ロゴ、実機由来の素材、実機フォントを新たに同梱しない |
| 第三者の依存 | 原本生成はPillow、CairoSVG、FFmpeg/libx264、DejaVu Sans。公開用プレビューの日本語はNoto Sans JP。RC監査はPython、Git、ffprobe | 実行ファイル・ライブラリ・フォントバイナリは候補に収録しない。依存物を別途同梱する場合はその配布条件を個別確認 |

出所未確認の素材、公式テーマ／共有Catalogue由来の実体、実機のフォント、ROM・BIOS・セーブ・個人データは正式配布対象外です。現時点のフル候補はローカル検証物として保管します。Publicリポジトリとして閲覧できることと、第三者への一般的な再配布許諾は区別します。上流のライセンス表記だけで、各画像のライセンスを推定しません。[MustardOS利用条件](https://muos.dev/docs/tou) · [Glyph Gallery](https://muos.dev/themes/glyphs) · [公式テーマリポジトリ](https://github.com/MustardOS/theme) · [GitHubのライセンス説明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)

GitHubの原本・レビュー資料についても出所と許諾の範囲を上記の区分で確認します。Noto Sans JPは出力画像の描画に使い、DejaVuは素材の字形を描くための依存です。フォントソフトウェアの同梱条件や、FFmpegバイナリ配布時の条件は今回の候補とは別途評価します。[OFL FAQ](https://openfontlicense.org/ofl-faq/) · [DejaVuの条件](https://dejavu-fonts.github.io/License.html) · [FFmpegの配布条件](https://www.ffmpeg.org/legal.html)

## 作者承認に向けた候補

| 範囲 | 候補と選択理由 |
| --- | --- |
| 独自のPython・設定 | **MIT**は著作権・許諾表示を残す簡潔な条件。**Apache-2.0**は特許許諾を明文化でき、変更表示やNOTICEの条件も考慮する。上流由来のコードがある場合は元の条件を優先 |
| 独自の画像・動画・説明文 | **CC BY 4.0**は出所・ライセンス・変更の表示を条件に再利用を許可する。第三者のロゴ・名称・商標の権利は別途判断 |

ライセンス対象の所有者と許諾範囲、帰属表記を確認してから、採用条件の原文を `LICENSE` 等に追加します。この工程ではライセンスの採用や第三者素材の再配布を確定していません。[MIT原文](https://opensource.org/license/mit) · [Apache-2.0原文](https://www.apache.org/licenses/LICENSE-2.0) · [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
