# RETRO for RG35XX H

MustardOS 2606.0 Andromeda、RG35XX H本体の640×480専用テーマです。標準テーマ機能を使います。RETROは独立して制作した非公式のコミュニティテーマです。ANBERNICなどのメーカー、Bluetooth SIG、MustardOSその他の関係者による公式提供・推奨・提携を示すものではありません。テーマ v1.0.0 は候補段階です。`version.txt` はmuOS互換値 `2606.0` を保持します。公開候補はPCとCIで静的検証済みです。現行公開ビルドの実機検証と正式配布の判定は保留しています。

- [現行デザイン仕様](docs/design-and-assets.md) · [カラーガイドライン](docs/color-guidelines.md) · [全15画面の静的プレビュー](docs/previews/README.md)
- [再構築手順とパッケージSHA-256](docs/verification-package.md) · [全収録ファイルの台帳](docs/release-package-manifest.json)
- [素材・コードの出所とライセンス台帳](docs/provenance-and-licenses.md) · [変更履歴](CHANGELOG.md) · [第三者権利のファイル別棚卸し](docs/third-party-rights.md)
- [現行SDの実機検証項目](docs/device-validation.md) · [リリース準備の対応結果](docs/release-readiness.md)

通常版は168件、起動画面付き版は169件です。両版にRETRO専用のCatalogue画像52パスがあり、起動画面付き版だけに照合済みv0.3の起動BMPを収録します。通常版の適用でも、Andromedaは既定の起動BMPを共有ブート領域へ書き込み、充電BMPへ流用する場合があります。ローカル検証版は181／182件・Catalogue 65展開パスです。公開パッケージへの追加素材の取り込みは権利確認後に判断します。

現時点の候補ビルドはローカルでの検証用です。Bluetoothを含む現行素材は検証候補として維持します。第三者の商標・意匠などの権利は独自素材のライセンス許諾に含まれません。正式配布には実機検証と、公開済みの原本ZIP・レビュー画像を含む第三者権利の未確認事項の確認が必要です。認証情報、端末固有の機密設定、個人情報、ROM、BIOS、セーブデータ、実機ログ・バックアップはローカルで管理します。

## ライセンスとクレジット

作者は **enikumaah**、制作支援は **ChatGPT / OpenAI Codex** です。作者が権利を有する独自コード・設定は [MIT](LICENSE)、独自画像・動画・文書は [CC BY 4.0](LICENSE-ASSETS) です。第三者素材と上流由来コードには元の条件が優先されます。両パッケージに原文・[通知](NOTICE.md)・クレジットを同梱します。

`theme/RETRO/` が実装、`materials/source/` と `materials/working/` が受領時のv0.3の記録です。現在の素材対応は `materials/catalogue-grid.json` に記載しています。[作業ドラフトPR #1](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1)
