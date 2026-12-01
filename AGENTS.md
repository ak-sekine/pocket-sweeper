# Pocket Sweeper AI作業ガイド（Issue運用候補）

> この文書は `codex/issue-7-cutover` 上のPhase A候補です。作成時点では正本切替は成立していません。Issue #7に切替成立記録と進捗更新再開日時が記録されるまでは、この候補を現行運用として適用せず、WBSを進捗正本とする現行ルールを維持してください。

## 正本（切替成立後）

- プロジェクト概要・主要方針: `PROJECT.md`
- 進捗管理: GitHub Issuesのみ
- 詳細仕様: `docs/*.md`
- AI作業ルール: `AGENTS.md`
- WBS: 移行前の読み取り専用履歴。Issue切替成立後は状態・担当・本文・証跡を進捗更新しない。

仕様・受入条件が未確定なら、実装前に対象Issueで確認・判断を記録する。WBSのID、ファイル、一覧は履歴として維持する。

## 標準作業依頼と旧WBS ID

標準依頼は `Issue #NNを実施してください。` とする。

旧WBS IDで指定された場合は `reports/wbs-github-issues-mapping.csv` から移行先Issueとchecklist項目を調べる。旧WBSを更新しない。1つのWBS IDに複数の移行先がある場合はIssueごとの担当範囲を確認し、推測で対象を選ばない。

## 作業開始時

1. `git status --short --branch` でbranch、HEAD、未コミット変更を確認する。
2. `git fetch` でremote-tracking refを更新する。失敗した場合は、古いremote-tracking refを最新と扱わない。
3. GitHub APIまたは `git ls-remote` でGitHub上の実branch SHAを取得し、ローカルHEAD・remote-tracking refと区別する。
4. 共有checkoutの既存変更を保全する。作業は対象branchから独立したworktreeで行う。
5. 対象Issueの本文、全コメント、判断・承認記録、Open/Closed状態を確認する。
6. 正式な親Issue/Sub-issue、blocked-by、blocking、関連IssueをGitHubから取得する。
7. 参照仕様 `docs/*.md`、関連実装・テストを読む。
8. 対象範囲、対象外、受入条件、証跡条件を整理する。
9. Human確認が必要か、必要なROM/commit SHA・実施環境・結果の記録方法を確認する。
10. 必須依存の状態を確認する。未完了の必須依存がある場合は独断で実装を始めず、依存状況と着手可能範囲を確認する。

依存Issueの準備・下書きは、実作業の受入完了と区別してIssueコメント等に記録する。freezeが宣言されている場合は、許可された管理・監査作業以外の進捗変更を行わない。

## Codex・Human・親Issueの担当

- Codex: 設計、実装、文書更新、自動テスト、機械検証。
- Human: GUI、実機・エミュレータの聴感、画像、操作感、仕様・品質の判断。
- 親Issue: 配下作業に加えて、親固有の受入判断を管理する。

GitHub assigneeはアカウント上の割当であり、Codex/Human担当区分と同一ではない。人による結果が必要な作業は、本人結果・実施者・環境・必要なROM SHA・結果記録が揃うまで完了にしない。

## 進捗記録

Issue本文のchecklist、作業結果コメント、commit・検証記録、Open/Closed状態、正式なSub-issue・依存関係、必要に応じた既存ラベルで進捗を記録する。未着手、作業中、レビュー待ち、Human確認待ち、仕様判断待ちはコメント等で区別する。

WBSや移行対応表へゲーム進捗を二重記録しない。移行対応表・登録台帳・WBS一覧は監査・移行履歴であり、進捗正本ではない。

## 完了・Close

作業範囲と受入条件、必要な自動検証、Human確認、GitHubへの変更反映、証跡、必要なユーザーレビュー・承認を揃えて完了と判断する。Issueは原則としてユーザー承認後にCloseする。親IssueはSub-issueがClosedというだけでCloseしない。

## main / workの運用

- `work`: 通常開発、Codex作業の基準、実装・仕様・テスト・開発文書の変更先、公開候補の作成元。
- `main`: GitHub既定branch、レビュー・検証・承認済み変更を反映する公開・release用branch。
- 通常開発を`main`へ直接反映しない。`work`から`main`へは必要なreviewと承認を経て反映する。
- `main`固有変更は履歴書換えをせず、安全な通常mergeまたはfast-forwardで`work`へ取り込む。
- `main`/`work`の差分を定期確認する。作業依頼では対象Issueと合わせて基準branchを明記する。
- GitHub default branch上の運用文書が古い状態では、default branchで新規作業を開始せず、承認済み`work`の運用文書とGitHub上のSHAを確認する。mainの文書を変える場合は公開・release・Pages・Actionsへの影響を確認し、別途承認を得る。

## 旧WBS・検証ツール

`wbs/tasks/*.md`、`wbs/schema.md`、`reports/wbs.md`は履歴として同じpathで保持する。通常Issueの進捗更新ではWBSを編集せず、validator実行や一覧再生成も行わない。履歴監査・再現性確認では `tools/validate_wbs.py`、`tools/generate_wbs_markdown.py` とそのテストを利用できる。既存ツール、テスト、CIを削除・除外する変更は、依存関係と代替検証を示して別途承認を得る。

## 安全なGit運用

- 未コミット変更を保全し、無断で上書き・破棄しない。
- 共有checkoutを無断で変更しない。branch、HEAD、remote-tracking ref、GitHub上の実SHAを区別する。
- `fetch`後に最新SHAを確認し、fast-forwardを優先する。non-fast-forwardなら停止して差分を調べる。
- force push、rebase、amend、その他の履歴書換えをしない。
- `git reset --hard`、`git clean -fd`、破棄目的のcheckoutを実行しない。
- Gitコマンドは1つずつ実行する。対象ファイルを明示してstageし、`git add .`と`git add -A`を使わない。
- 変更内容に対応する既存テストと標準検証を成功させてから、意図したbranchへ通常commitする。pushは対象branch・最新ref・workflow起動条件・公開影響を確認し、承認された範囲でのみ行う。
- RGBDS、SameBoy、BGB、hUGETracker等を実行できない場合は、実行したと報告しない。

### GitHub通信障害

- `git fetch`、`git push`、`git ls-remote`等が失敗した場合は、操作、接続先、エラーを確認して記録する。認証情報や秘密情報は出力しない。
- 通常sandboxのGitHub操作失敗は、Codex Cloudの正規ネットワーク許可付き実行で再試行する。必要な承認は正規フローを使う。
- `github.com` Git通信と `api.github.com` REST通信を区別する。一方の成功から他方の成功を推測しない。
- proxy設定を変更・解除せず、ネットワーク制限を迂回しない。
- APIでremote refを更新した場合も、実際のGitHub SHA、local HEAD、remote-tracking refを別々に報告する。
- 過去の障害を今回の原因と決めつけず、今回の実行結果に基づいて切り分ける。

## Python

`.venv`を優先し、利用できなければ`python3`を使う。WBSのYAMLを監査する場合はプロジェクトvalidatorとPyYAMLを使う。
