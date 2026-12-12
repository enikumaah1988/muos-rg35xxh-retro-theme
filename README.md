# RETRO for RG35XX H

MustardOS 2606.0 Andromeda、RG35XX H本体の640×480専用テーマです。標準テーマ機能を使います。RETROは独立して制作した非公式のコミュニティテーマです。ANBERNICなどのメーカー、Bluetooth SIG、MustardOSその他の関係者による公式提供・推奨・提携を示すものではありません。初回正式版は [v1.0.0](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/releases/tag/v1.0.0) です。`version.txt` はmuOS互換値 `2606.0` を保持します。[実機の日常利用版の記録](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/issues/11#issuecomment-7658847529)を参照してください。

- [現行デザイン仕様](docs/design-and-assets.md) · [カラーガイドライン](docs/color-guidelines.md) · [全15画面の静的プレビュー](docs/previews/README.md)
- [再構築手順とパッケージSHA-256](docs/verification-package.md) · [全収録ファイルの台帳](docs/release-package-manifest.json)
- [素材・コードの出所とライセンス台帳](docs/provenance-and-licenses.md) · [変更履歴](CHANGELOG.md) · [第三者権利のファイル別棚卸し](docs/third-party-rights.md)
- [現行SDの実機検証項目](docs/device-validation.md) · [リリース準備の対応結果](docs/release-readiness.md)

配布パッケージは単一の `RETRO.muxthm`（184件・Catalogue 45正本／65展開パス）です。承認済みの起動BMPと独立した充電BMPを収録します。旧ローカル検証版181／182件・Catalogue 65パスは別の保全物です。共有ブート領域への書き込みには個別承認が必要です。

配布対象はリリースに添付する `RETRO.muxthm` と照合用 `SHA256SUMS` です。第三者の商標・意匠などの権利は独自素材のライセンス許諾に含まれません。[初回リリースの承認](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7658890752)を記録しています。第三者権利はIssue #12で調査を終了し、未確認の範囲を権利台帳に記録しています。認証情報、端末固有の機密設定、個人情報、ROM、BIOS、セーブデータ、実機ログ・バックアップはローカルで管理します。

## インストール方法 / Installation

日本語と英語の手順は、v1.0.0のリリースノートをご覧ください。 [インストール方法](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/releases/tag/v1.0.0#インストール方法--installation)

For instructions in Japanese and English, see the v1.0.0 release notes. [Installation](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/releases/tag/v1.0.0#インストール方法--installation)

## ライセンスとクレジット

作者は **enikumaah**、制作支援は **ChatGPT / OpenAI Codex** です。作者が権利を有する独自コード・設定は [MIT](LICENSE)、独自画像・動画・文書は [CC BY 4.0](LICENSE-ASSETS) です。第三者素材と上流由来コードには元の条件が優先されます。パッケージに原文・[通知](NOTICE.md)・クレジットを同梱します。

`theme/RETRO/` が実装、`materials/source/` と `materials/working/` が受領時のv0.3の記録です。現在の素材対応は `materials/catalogue-grid.json` に記載しています。[リリース実装PR #1](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1)
