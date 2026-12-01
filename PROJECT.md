# プロジェクト概要

- **プロジェクト名:** Pocket Sweeper
- **日本語表記:** ポケットスイーパー
- **概要:** 初代ゲームボーイで動作する、シンプルなマインスイーパー。
- **目的:** RGBDSによるゲームボーイ開発の基礎を習得し、将来のゲームボーイRPG開発へ流用できる共通処理を整備する。

## プロジェクト全体の主要方針

- 初代ゲームボーイ向けのシンプルなマインスイーパーをRGBDSで開発する。
- 詳細なゲーム、システム、サウンド、楽曲定義JSON、画像・描画の仕様は分野別仕様書で管理する。
- 固定パズルモード等の未確定仕様は、受入条件と判断記録をGitHub Issueで管理する。

## 正本（正式切替成立後）

- プロジェクト概要・主要方針: `PROJECT.md`
- 進捗管理: GitHub Issuesのみ
- 詳細仕様: `docs/*.md`
- AI作業ルール: `AGENTS.md`
- 移行前WBS: `wbs/tasks/*.md`、`wbs/schema.md`、`reports/wbs.md`にpathを維持した読み取り専用履歴
- 旧WBS ID移行対応表: [`reports/wbs-github-issues-mapping.csv`](reports/wbs-github-issues-mapping.csv)（履歴・照合用途）
- Issue登録台帳: [`reports/wbs-github-issues-migration-ledger.csv`](reports/wbs-github-issues-migration-ledger.csv)（登録実施証跡）

**移行状態:** この文書はIssue #7 Phase A候補です。2026-12-01の候補作成時点では正式切替はまだ成立しておらず、WBSが進捗正本のままです。候補を有効化するのは、ユーザーの明示承認後、Issue #7に切替成立記録と進捗更新再開日時を確定した後です。

正式切替後、WBS、移行対応表、登録台帳、旧WBS一覧を進捗正本として使わず、GitHub Issuesとの恒常的な二重更新を行いません。

## ブランチ運用（切替成立後）

- `work`: 通常開発とCodex作業の基準。実装・仕様・テスト・開発文書の更新先、公開候補の作成元。
- `main`: GitHub既定branch。レビュー・検証・承認済み変更を反映する公開・release用branch。
- 通常開発をmainに直接反映せず、mainへの反映には必要なレビュー・承認を得る。main固有変更は履歴を書き換えず安全にworkへ取り込む。
- default branchとworkの文書が揃うまでは、新規作業時にGitHub上のbranch SHAを確認し、承認済みwork文書を基準にする。main更新は公開影響を確認し、別途承認を得て行う。

## 作業依頼

標準依頼は `Issue #NNを実施してください。` とする。旧WBS IDによる依頼では移行対応表からIssueとchecklistを調べる。複数の移行先がある場合は範囲を確認し、推測で選ばない。

## プロジェクト識別子・履歴

- プロジェクト番号: `001`
- 旧WBS ID形式: `WBS-001-NNNNN`
- 完了済み642 IDは移行前の履歴として参照する。
- 未完了131 IDは移行対応表からIssueへ追跡する。

## 詳細仕様書

- [ゲーム仕様](docs/game-spec.md)
- [システム設計](docs/system-design.md)
- [サウンド仕様](docs/sound-spec.md)
- [楽曲定義JSON仕様](docs/json-format.md)
- [画像・描画仕様](docs/graphics-spec.md)

Issue #7の運用文書候補はゲーム仕様や公開状況を変更せず、Issue #46のゲーム全体README最終版作業を完了扱いにしません。
