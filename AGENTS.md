# Pocket Sweeper AI作業ガイド

> **適用条件:** このガイドに記すIssue中心・main一本化運用は、Issue #7に正本切替成立記録と進捗更新再開日時の両方が記録された時点から適用します。それまでは現行WBSを進捗正本とし、Issue #7のfreezeを維持します。この文書がbranch上に置かれただけでは適用を開始しません。

## 正本

適用開始後の正本は次のとおりです。

- プロジェクト概要・主要方針: `PROJECT.md`
- 進捗管理: GitHub Issuesのみ
- 詳細仕様: `docs/*.md`
- AI作業・Git運用ルール: `AGENTS.md`
- WBS: 移行前の固定履歴
- 旧WBS IDの移行対応: [`reports/wbs-github-issues-mapping.csv`](reports/wbs-github-issues-mapping.csv)（履歴・対応記録）
- 登録時の操作証跡: [`reports/wbs-github-issues-migration-ledger.csv`](reports/wbs-github-issues-migration-ledger.csv)

WBS、一覧、移行対応表、登録台帳を進捗正本として使わず、GitHub Issuesとの恒常的な二重更新をしません。IssueやWBSの不足から仕様を推測して補完しません。

## 標準作業依頼と旧WBS ID

標準依頼は `Issue #NNを実施してください。` とします。旧WBS IDが指定された場合は移行対応表から移行先Issueとchecklist識別子を確認します。複数Issueに分割されている場合は作業範囲を確認し、推測で対象を選びません。旧WBSを直接更新しません。

## 作業開始時

1. `git status --short --branch`、local branch、HEAD、未コミット変更、他worktreeを確認する。
2. `git fetch`を行いremote-tracking refを更新する。失敗時は古いrefを最新扱いしない。
3. GitHub APIまたは`git ls-remote`でGitHub上の既定branch `main`の実SHAを取得し、local HEAD・remote-tracking refと区別する。
4. 共有checkoutと既存未コミット変更を保全する。必要に応じて一時branch・隔離worktreeを使う。
5. 対象Issue本文、全コメント、判断・承認記録を読む。
6. Open/Closed状態と登録時点の記録を区別する。
7. 親Issue/Sub-issue、正式なblocked-by・blocking、関連IssueをGitHubから取得する。
8. 参照仕様、関連実装、テスト、Makefile、関連Workflowを確認する。
9. 作業範囲、対象外、受入条件、必要な証跡を整理する。
10. 必須依存の現在状態と着手可能な準備作業を確認する。
11. Codex/Humanの担当区分とGitHub assigneeを別々に確認する。
12. Human確認が必要か、対象ROM/commit SHA、実施環境、実施者、結果、未解決事項の記録方法を確認する。

必須依存が未完了なら、独断で依存作業の受入実装を開始しません。準備作業と依存Issue自身の完了・受入は区別して記録します。

## 仕様と作業範囲

- 詳細仕様の正本は`docs/*.md`です。仕様を推測で補完しません。
- 仕様書間の矛盾や未確定事項は記録して報告し、必要な判断をIssueに残します。
- Issueの都合で無関係な仕様を変更しません。
- 担当が明確でない作業は担当を推測せず確認します。
- 対象Issueの範囲・対象外・受入条件に沿って作業します。未承認の仕様追加や範囲拡大をしません。
- 無関係な実装、生成物、テスト、文書を変更しません。
- 既存の未コミット変更を保全し、上書き・破棄しません。

## Codex・Human・親Issueの担当

- Codex: 設計、実装、文書更新、自動テスト、機械検証。
- Human: GUI、実機・エミュレータ、聴感、画像、操作感、仕様・品質判断。
- 親Issue: 配下作業に加え、親固有の受入判断を管理する。

Human担当作業には具体的な実施手順を示します。GUI、実機、エミュレータ、音声、画像、操作感の確認をAIだけで完了扱いしません。本人結果が提供されるまで完了にしません。実施者、環境、対象commit/ROM SHA、結果、未解決事項を記録します。assigneeはGitHubアカウントの割当であり、Codex/Human区分の代用ではありません。

## Issue進捗・完了

進捗はIssue checklist、作業結果コメント、commit・検証記録、Open/Closed、正式なSub-issue・依存関係、必要に応じて既存labelで管理します。未着手、作業中、レビュー待ち、Human確認待ち、仕様判断待ちはコメント等で区別します。

Issueの完了判断には、範囲達成、受入条件、必要な自動検証、必要なHuman結果、GitHubへの変更反映、証跡、必要なユーザーレビュー・承認を確認します。Issueは原則としてユーザー承認後にCloseします。親IssueはSub-issueがClosedというだけでCloseしません。mainへの反映は正式ROMリリース承認ではありません。

## main一本化とworkの扱い

適用開始後は`main`を唯一の恒常的な開発基準とします。`main`は既定branch、通常開発・Codex作業の基準、実装・仕様・テスト・開発文書の更新先、自動検証とビルドの起点、Web開発版および正式ROM候補の作成元です。

- 通常のIssue作業は最新のGitHub `main`から始めます。
- Issue単位の変更は必要な検証成功後に通常commit/pushまたは適切なレビュー経由で`main`へ反映します。
- branch protection/rulesetがPRやreviewを必須とする場合は、その規則に従います。
- 一時branch・隔離worktreeは調査、実装、検証に使用できます。main一本化は一時branchの禁止を意味しません。
- `work`は旧開発branchとして通常運用から廃止予定です。work固有成果をmainへ統合・検証し、Issue #8監査とユーザー承認を得る前に削除・停止しません。
- 通常開発と正式ROMリリースは別の承認過程です。main pushからRelease/tag作成を自動で行いません。

## Web開発版と正式ROMリリース

Web版は開発版・動作確認環境で、GitHub Pagesの https://ak-sekine.github.io/pocket-sweeper/ にmainの検証成功済みソースから公開しています。固定ROMを同梱し、ゲームロジックをWeb向けに重複実装しません。配信commit SHA、build日時、ROM識別子とROM SHA-256を追跡できる設計とします。失敗時に不完全な成果物や古いWorkflow実行による公開巻戻りを許しません。通常のユーザー確認（操作・表示・音・プレイ感）は公開中のGitHub Pages Web開発版を第一選択とし、Webで再現・評価できない項目、エミュレータ差異の切り分け、既存仕様や正式ROM受入で特定環境が明示必須の場合に限り、理由と必要項目を示してSameBoy・実機等を使います。URLと公開commit SHA・ROM SHA-256の対応、未確認事項を記録します。

正式リリース対象はGame Boy ROMで、GitHub Releasesを配布先の基本案とします。対象機能・対象commit SHA・必要な自動/Human検証・ROM生成物とSHA-256・version/tag・release notesを確定し、ユーザーの明示的公開承認後に公開します。正式ROM release作業は承認済みのRelease専用手順/Issueに従います。

## 固定履歴WBS・関連ツール

`wbs/tasks/*.md`、`wbs/schema.md`、`reports/wbs.md`は旧WBSとして現在のpathで固定保持し、通常の進捗更新対象にしません。通常のIssue進捗ではWBS一覧再生成やvalidator実行を行いません。`tools/validate_wbs.py`、`tools/generate_wbs_markdown.py`と既存testは履歴監査・保存状態の整合性・一覧再現性確認用に残します。既存標準test・CIに含まれるWBS検証は無断で削除・除外しません。変更が必要なら依存関係・影響・代替検証を示して別途承認を得ます。

## 安全なGit運用

- 未コミット変更を保全し、無断で上書き・破棄しない。
- 共有checkoutを無断で変更しない。branch、HEAD、remote-tracking ref、GitHub上の実SHAを区別する。
- `fetch`後に最新SHAを確認し、fast-forwardを優先する。non-fast-forwardなら停止して差分を調べる。
- force push、rebase、amend、その他の履歴書換えをしない。
- `git reset --hard`、`git clean -fd`、破棄目的のcheckoutを実行しない。
- Gitコマンドは1つずつ実行する。変更ファイルを明示してstageし、`git add .`と`git add -A`を使わない。
- 変更に対応する既存testと必要な標準検証を成功させてから、意図したbranchへ通常commitする。push前に対象branch、最新ref、workflow起動条件、公開影響を確認する。
- RGBDS、SameBoy、BGB、hUGETracker等を実行できない場合は、実行したと報告しない。

### GitHub通信障害

- `github.com`のGit通信と`api.github.com`のREST通信を区別し、一方の成功から他方を推測しない。
- 正規のnetwork許可フローを使う。proxy設定変更や制限迂回をしない。
- 正規の再試行で復旧しない場合は、許可された既存の認証済みGitHub API連携等を検討する。権限、履歴保全、検証条件を維持する。
- 操作、接続先、エラー、代替経路を記録し、秘密情報を出力しない。
- APIでrefを更新した場合も、GitHub実SHA、local HEAD、remote-tracking refを個別に確認して報告する。

## Python

`.venv`を優先し、利用できなければ`python3`を使います。WBS YAML履歴監査には既存validatorとPyYAMLを使用できます。
