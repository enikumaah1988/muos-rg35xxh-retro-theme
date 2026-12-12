# RETRO v1.0 リリース準備対応結果

## v1.0.0のリリース判定

初回正式版 `v1.0.0` は実機の日常利用版と同じ184件。承認済みSHA-256、タグ、配布物の確認は[検証手順](verification-package.md)を参照する。互換値 `version.txt=2606.0` を維持する。[リリース承認](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7658890752)

| 判定 | 完了条件 | 現在 |
| --- | --- | --- |
| 静的監査・CI | 配布するコミットで単一版を反復構築し、収録内容・SHA-256・監査結果を記録する。 | P0/Git管理は静的合格。[初回PR実行](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/actions/runs/48955474505)をレビューしCIは採用済み。最終配布コミットで再確認。 |
| 実機回帰 | 同じ候補ハッシュで主要画面・遷移・保全・復元を確認し、単一版の起動・充電画像を個別に判定する。 | 184件のCatalogue差分は実機確認済み。171件の結果を同一バイトの範囲に引き継ぐ。[実機検証手順](device-validation.md) |
| 権利・帰属 | 配布候補と既存公開の原本ZIP・レビュー画像の出所・許諾範囲・帰属を照合する。 | Issue #12の調査は終了。Bluetooth図形、機種外観・名称などの残存事項を記録済み。今回の配布範囲は承認済み。未確認事項の記録を維持。[第三者権利](third-party-rights.md) · [出所](provenance-and-licenses.md) |
| ユーザー承認 | 上の判定、対象コミット、配布ZIPとSHA-256、残る制約を提示し、配布範囲とタグを承認する。 | [v1.0.0配布承認](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7658890752)。 |

配布対象は承認されたZIP・照合用SHA-256・変更履歴・導入復元手順に限る。初回配布は単一184件・Catalogue 45正本／65展開パス。旧ローカル検証版181／182件・65パスは対応する非公開台帳で照合し、バックアップや試験素材は保全先に残す。[再現・導入条件](verification-package.md)

### 保守バックログ

- Catalogue統合の独立レビューは技術面PASS。選択グリフ4キーは保留。
- #4は個別Issueの指示に従う。#5は例外条件の再レビュー待ち。#6〜#8のPC統合後の実機残件は[Issue #11](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/issues/11)で、既存のWi-Fi状態切替・明色背景・R03の2段目と合わせて確認する。
- 既定ブランチの手動CIは[Issue #13](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/issues/13)に実行URLと結果を記録する。

### 将来のmuOS対応

対象はRG35XX Hの内蔵640×480とAndromeda 2606.0。muOS更新時はテーマキー、描画、Catalogue、起動・充電の変更を照合し、静的監査と対象ビルドでの実機回帰・復元の確認後に互換値と対応範囲の変更を承認する。別機種・別解像度・別OS版は確認済みの範囲だけを追加する。

## 旧リリース準備レビューの記録

[独立総合レビュー](https://github.com/enikumaah1988/muos-rg35xxh-retro-theme/pull/1#issuecomment-7458925626)の基準HEADは `686adc5ae38336909735db657ff4daa8e818ec6d` です。デザインを凍結したまま、文書・監査と配布時のライセンス・クレジットを整備しています。

| ID | 改善結果 | 次の条件 |
| --- | --- | --- |
| RC-01 | [README](../README.md)、[現行デザイン](design-and-assets.md)、[検証パッケージ仕様](verification-package.md)、[CHANGELOG](../CHANGELOG.md)を現行構成に整合 | 静的仕様と実機で観測した差を追記 |
| RC-02 | [現行SD向け実機検証](device-validation.md)に全15画面・14指摘・両版のブート差分・MONO復元を整理。Personal Configの共通手順から参照 | 現行SD1・SD2の最新状態と保全・復元の検証後にのみ実施。接続と読み取り専用の照合を行い、未保全範囲があるため適用保留 |
| RC-03 | [出所・ライセンス台帳](provenance-and-licenses.md)に基づき、enikumaah・MIT／CC BY 4.0の承認済み表記、英語原文と通知を両候補へ同梱 | [ファイル別棚卸し](third-party-rights.md)でBluetoothの状態SVG2点と機種外観などを個別化。全素材の維持を承認済み。電子表示・再配布・公開資料の利用根拠は未確認のまま、正式配布は保留 |
| RC-04 | ライセンス追補後に2種を再構築し、全収録パス・入力バイト・SHA-256、設定、メディア形式、再現性を確認。[固定台帳](release-package-manifest.json)と[監査手順](verification-package.md)を追加 | 候補2種はローカルで保全。実機検証と配布条件の確定後に正式版を判断 |
| RC-05 | [全画面レビュー](previews/README.md)、[レビュー台帳](previews/review-log.md)、ドラフトPR本文を現行の入口に整理。012の独立PASSを反映 | 001は未確認、002は実機待ち、013は条件付き静的PASS・実機待ち。9つの重複図柄グループは将来の改善候補 |

監査結果は静的PASSです。監査では実行形式、アーカイブ内パス・重複、既知の認証文字列パターン、不要種別を確認しました。この結果は素材の権利承認や実機の観測を代替しません。当時のレビューでは正式リリースを保留していました。
