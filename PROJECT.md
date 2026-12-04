# プロジェクト概要

- **プロジェクト名:** Pocket Sweeper
- **日本語表記:** ポケットスイーパー
- **概要:** 初代ゲームボーイで動作する、シンプルなマインスイーパー。
- **目的:** RGBDSによるゲームボーイ開発の基礎を習得し、将来のゲームボーイRPG開発へ流用できる共通処理を整備する。

## プロジェクト全体の主要方針

- 初代ゲームボーイ向けのゲームをRGBDSで開発する。
- 詳細なゲーム、システム、サウンド、楽曲定義JSON、画像・描画の仕様は`docs/*.md`で管理する。
- 固定パズルモード等の未確定仕様はGitHub Issueで判断・記録する。
- Web版は開発版・動作確認環境とし、正式リリース版はGame Boy ROMとする。
- GitHub Releasesを正式ROMの配布先の基本案とし、公開にはユーザーの明示承認を必要とする。

## 正本（Issue #7成立後に適用）

- プロジェクト概要・主要方針: `PROJECT.md`
- AI作業・Git運用ルール: `AGENTS.md`
- 進捗管理: GitHub Issuesのみ
- 詳細仕様: `docs/*.md`
- 旧WBS: `wbs/tasks/*.md`、`wbs/schema.md`、`reports/wbs.md`にpathを維持した固定履歴
- 旧WBS ID移行対応表: [`reports/wbs-github-issues-mapping.csv`](reports/wbs-github-issues-mapping.csv)（履歴・参照用）
- Issue登録台帳: [`reports/wbs-github-issues-migration-ledger.csv`](reports/wbs-github-issues-migration-ledger.csv)（登録実施証跡）

本書に定める運用は、Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から適用します。それまではWBSを進捗正本とし、freezeを維持します。切替前はWBS、対応表、台帳を更新しません。成立後はGitHub Issuesのみを進捗正本とし、WBS、対応表、台帳、WBS一覧を進捗表として使わず、恒常的な二重更新をしません。

## ブランチ運用（Issue #7成立後）

- `main`はGitHub既定branchかつ唯一の恒常的な開発基準です。通常開発、Codex作業、実装・仕様・テスト・開発文書、自動検証・buildの起点とします。
- 通常開発は検証成功後に通常commit/pushまたは必要なreview経由で`main`へ反映します。branch protection/rulesetがPRやreviewを要求する場合はその規則に従います。
- 一時branch・隔離worktreeは調査、実装、検証に利用できます。
- `work`は旧開発branchとして通常運用を終了する方針です。履歴・未統合成果の監査とユーザー承認が済む前に削除しません。
- mainへの通常pushは正式ROMリリース承認を意味しません。

## Web開発版と正式ROM版

GitHub PagesのWeb版は開発版・動作確認環境とし、mainの検証に成功した同一ソースから生成し、固定ROMを同梱します。現在の確認URLは https://ak-sekine.github.io/pocket-sweeper/ です。ゲームロジックをWeb用に重複実装せず、公開元commit SHAとROM SHA-256を追跡します。通常のユーザー確認はAGENTS.md「Web開発版と正式ROMリリース」の方針に従います。これは正式ROMリリースの認定ではありません。

正式リリース版はGame Boy ROMです。対象機能とcommit SHA、必要な自動検証とHuman確認、ROM生成物とSHA-256、version/tag、release notesを固定し、ユーザーが明示的に承認した後にGitHub Releasesへ公開します。リリース手順は承認済みのRelease専用作業に従います。現在、正式ROMリリース済みとは扱いません。

## 標準作業依頼

標準依頼は `Issue #NNを実施してください。` です。旧WBS IDによる依頼では移行対応表から移行先Issueとchecklistを調べます。移行先が複数ある場合は対象範囲を確認し、推測で選びません。

## プロジェクト識別子・履歴

- プロジェクト番号: `001`
- 旧WBS ID形式: `WBS-001-NNNNN`
- 完了済み642 IDは旧WBSの完了履歴として参照します。
- 未完了131 IDは移行対応表から対応するIssue・checklistへ追跡します。
- 固定パズル等の未確定仕様は対象Issueで判断し、`docs/*.md`に決定した仕様を記録します。

## 詳細仕様書

- [ゲーム仕様](docs/game-spec.md)
- [システム設計](docs/system-design.md)
- [サウンド仕様](docs/sound-spec.md)
- [楽曲定義JSON仕様](docs/json-format.md)
- [画像・描画仕様](docs/graphics-spec.md)

本運用方針はゲーム仕様や公開実績を変更しません。Web公開・正式ROM配布の状態は実際の公開後に記録し、Issue #46のゲーム全体README最終版作業は別の受入作業として扱います。
