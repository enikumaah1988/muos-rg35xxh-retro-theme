# RETROテーマ

RG35XX HのAndromeda 2606.0向けテーマです。現時点はソース照合と静的検証を行う試作段階です。

開発対象は RG35XX H、OSの基準は Andromeda 2606.0 です。

## 素材と試作

- `materials/source/` は受領時のZIPとSHA-256記録です。原本ZIPは149ファイルを含みます。
- `materials/working/` は展開した素材と再生成スクリプトです。READMEの見出しをv0.3に修正しました。
- `theme/RETRO/` はAndromedaの参照先に合わせた実装用ツリーです。
- `python3 tools/package-theme.py` で `dist/RETRO.muxthm` が生成されます。

実機のMONO保全・復元確認が終わるまでインストール・テーマ適用は禁止です。今回のパッケージにはブートロゴと共有Catalogue素材を収録していません。Andromedaはテーマ切替だけでも既定ブートロゴを共有領域へ書く場合があります。

[デザイン・配置・検証項目](docs/design-and-assets.md)

GitHubではPublicで管理します。認証情報・個人データ・実機バックアップは登録対象外です。
