# RETRO for RG35XX H

MustardOS 2606.0 Andromeda、RG35XX H本体の640×480専用テーマです。標準テーマ機能を使います。RETROは独立して制作した非公式のコミュニティテーマです。ANBERNICなどのメーカー、Bluetooth SIG、MustardOSその他の関係者による公式提供・推奨・提携を示すものではありません。テーマ v1.0.0 は候補段階です。`version.txt` はmuOS互換値 `2606.0` を保持します。公開候補はPCとCIで静的検証済みです。公開候補のCatalogue差分は実機で確認済みです。未確認項目と正式配布の判定はレビュー対象です。

- [現行デザイン仕様](docs/design-and-assets.md) · [カラーガイドライン](docs/color-guidelines.md) · [全15画面の静的プレビュー](docs/previews/README.md)
- [再構築手順とパッケージSHA-256](docs/verification-package.md) · [全収録ファイルの台帳](docs/release-package-manifest.json)
- [素材・コードの出所とライセンス台帳](docs/provenance-and-licenses.md) · [変更履歴](CHANGELOG.md) · [第三者権利のファイル別棚卸し](docs/third-party-rights.md)
- [現行SDの実機検証項目](docs/device-validation.md) · [リリース準備の対応結果](docs/release-readiness.md)

公開候補は単一の `RETRO.muxthm`（184件・Catalogue 45正本／65展開パス）です。承認済みの起動BMPと独立した充電BMPを収録します。旧ローカル検証版181／182件・Catalogue 65パスは別の保全物です。共有ブート領域への書き込みには個別承認が必要です。

現時点の候補ビルドはローカルでの検証用です。Bluetoothを含む現行素材は検証候補として維持します。第三者の商標・意匠などの権利は独自素材のライセンス許諾に含まれません。正式配布は独立レビューとユーザーの最終承認を待ちます。第三者権利はIssue #12で調査を終了し、未確認の範囲を権利台帳に記録しています。認証情報、端末固有の機密設定、個人情報、ROM、BIOS、セーブデータ、実機ログ・バックアップはローカルで管理します。

## ライセンスとクレジット

作者は **enikumaah**、制作支援は **ChatGPT / OpenAI Codex** です。作者が権利を有する独自コード・設定は [MIT](LICENSE)、独自画像・動画・文書は [CC BY 4.0](LICENSE-ASSETS) です。第三者素材と上流由来コードには元の条件が優先されます。パッケージに原文・[通知](NOTICE.md)・クレジットを同梱します。

`theme/RETRO/` が実装、`materials/source/` と `materials/working/` が受領時のv0.3の記録です。現在の素材対応は `materials/catalogue-grid.json` に記載しています。[作業ドラフトPR #1](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1)
