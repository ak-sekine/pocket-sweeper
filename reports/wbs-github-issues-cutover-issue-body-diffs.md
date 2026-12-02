# Phase A Issue本文変更案 v1（2026-12-01履歴、Issue #9〜#46）

対象は前回Phase Aの38 Issue案です。これは旧work開発/main公開方針に基づく履歴で、当時のv2、最新のv3は後続節にそれぞれ記録します。本文の仮ID、checklist、受入条件、assignee、label、Human条件、旧WBS SHA固定リンク、migration tracking IDは変更しない案でした。以下は当時のunified diffで、本文の他部分はbyte-for-byte保持する提案です。末尾ASCII空白は`␠`記号で可視化しました。各変更前後SHA-256は生のIssue body byte列のhashです。v1を現在の推奨案や有効運用として扱わないでください。

## Issue #9 — 初回開封3×3安全領域を実装・検証する

本文SHA-256 before: `a00309381f6f1dea0f149bc492a217fb98ae23b437b097b0ae365a3681dc9176`
候補SHA-256 after: `cdd6918436126d1b7d9188fb3db4126b595b3936cf562c00bba403edf4ae5c94`

```diff
--- issue-9-before
+++ issue-9-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-GAME-BOARD-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -24,7 +25,7 @@
␠
 **仮ID:** `MIG-GAME-BOARD-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01027`, `WBS-001-01029`, `WBS-001-01031`, `WBS-001-01032`, `WBS-001-01033`, `WBS-001-01034`, `WBS-001-01035`, `WBS-001-01036`, `WBS-001-01037`, `WBS-001-01038`, `WBS-001-01039`, `WBS-001-01040`, `WBS-001-01041`, `WBS-001-01042`<br>
```

## Issue #10 — 入力リピート・SELECTの役割・未確定UI表示を整理する

本文SHA-256 before: `9fdb38f93a28c5ef112ba1c631345934489db563dfeffdca59af395585628130`
候補SHA-256 after: `4cf773407485bcfa00953422440600451c1227af5ae600d2b34287a0c0b7806b`

```diff
--- issue-10-before
+++ issue-10-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-UI-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -14,7 +15,7 @@
␠
 **仮ID:** `MIG-UI-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codex（仕様判断項目あり）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01054`, `WBS-001-01073`, `WBS-001-01104`, `WBS-001-01140`<br>
```

## Issue #11 — 固定パズルモードを完了する

本文SHA-256 before: `89eeb943f435c9306ad4d5e5670ad11baecc67fb6bed0db50141fffe5b10a8ca`
候補SHA-256 after: `898501b480fe48db77d77d049888b6923cb545ed387c0fbe7c5c800a3742b48b`

```diff
--- issue-11-before
+++ issue-11-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-PUZZLE-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-PUZZLE-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01141`<br>
```

## Issue #12 — ゲームサウンドを完成する

本文SHA-256 before: `f72cb558042098c85aad5ccddcd2cbb6b9d75226c00371c2cbe62c2fba348e8e`
候補SHA-256 after: `22d69f6ad9ec785f9853af4ee6ecfa0cb6d613ca05b941272a4e66d68a079e59`

```diff
--- issue-12-before
+++ issue-12-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-SOUND-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-SOUND-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01205`<br>
```

## Issue #13 — PD曲のGame Boy自動編曲方式を段階的に検証する

本文SHA-256 before: `6ac8511c7c8d3ba9a7eaab84f92de321bc6aedd72a02c32214f51c76b6ccceb4`
候補SHA-256 after: `fe3aba8112bf0fb11d9fc8b8f483d8353729c30e291e33c9ecde4a2a4b458665`

```diff
--- issue-13-before
+++ issue-13-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-MUSIC-RESEARCH-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-MUSIC-RESEARCH-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01684`<br>
```

## Issue #14 — ゲームの最終検証・公開準備を完了する

本文SHA-256 before: `79bc44560fb1d38e3277e570d83c702cd00be4c5eb6d2e8cd952d5b4fb707662`
候補SHA-256 after: `9cb9545cf674e12807b35003e7be69ea804a2bb188ebe445f49538d511c51af9`

```diff
--- issue-14-before
+++ issue-14-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-RELEASE-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-RELEASE-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01659`<br>
```

## Issue #15 — 固定パズルモード全体の受入検証を管理する

本文SHA-256 before: `9063343002b7955381dba11e0f025465c5ebcbd5cea2e75f96046c3c8319f241`
候補SHA-256 after: `d4a647ff06069d72e69ba885b2e0aa4bfe11d8e102cda07418dc38db1a882af5`

```diff
--- issue-15-before
+++ issue-15-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-PUZZLE-VERIFY-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-PUZZLE-VERIFY-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01197`<br>
```

## Issue #16 — 初版BGMの制作・統合を完了する

本文SHA-256 before: `76db7a9b8bb995647074081f949b60ea8a7801c40757fce275f5600e9ebcacbe`
候補SHA-256 after: `4bbf69170fb6b8bc16e3b2effe13db9dbc02fc96c0d17581de9f09091e61424a`

```diff
--- issue-16-before
+++ issue-16-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-BGM-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-BGM-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01441`<br>
```

## Issue #17 — NormalizedScoreからArrangementPlanを説明可能に検証する

本文SHA-256 before: `6b78231261a97703c595ba6b718c911f4d46aac4a89dfe9ca5b56951474ad548`
候補SHA-256 after: `cfb8bbf8ebe344854b5669c0a1a49816cc4019c0786b180050915126967b52f5`

```diff
--- issue-17-before
+++ issue-17-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-MUSIC-ARRANGEMENT-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-MUSIC-ARRANGEMENT-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01734`<br>
```

## Issue #18 — full-song ROMのsong data配置を解決する

本文SHA-256 before: `27a0d801a1c221cb2945619553bf0b46173a914f2451031018caf9af87446287`
候補SHA-256 after: `7c7a72e704f888202c280f82a6098ad24ca72532ecd5a93a416d1cb5c01b7827`

```diff
--- issue-18-before
+++ issue-18-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-MUSIC-ROM-LAYOUT-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-MUSIC-ROM-LAYOUT-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01754`<br>
```

## Issue #19 — BGM/SFXのゲーム内再生を完了する

本文SHA-256 before: `8b175ead23d2936ada90afb11993b765590821fc0481311f525f642c8a24599f`
候補SHA-256 after: `81620ddb0bd43dd243d3f8a09b8533404267b96d1864c7e9f211560afa626f4f`

```diff
--- issue-19-before
+++ issue-19-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-SOUND-RUNTIME-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-SOUND-RUNTIME-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01624`<br>
```

## Issue #20 — 固定パズルのモード・画面遷移仕様を決める

本文SHA-256 before: `afd8d9b0f6e3af860fa171fe5733fb4c4454b5167f0a22b3a8d40accd9aaa294`
候補SHA-256 after: `ff7ae85b9ad566496e5800c8b3050c76d1c41c2bfe66364d33a0f6281061dc36`

```diff
--- issue-20-before
+++ issue-20-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-PUZZLE-MODE-SPEC-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -19,7 +20,7 @@
␠
 **仮ID:** `MIG-PUZZLE-MODE-SPEC-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codex（製品判断待ちを含む）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01142`, `WBS-001-01143`, `WBS-001-01144`, `WBS-001-01145`, `WBS-001-01146`, `WBS-001-01147`, `WBS-001-01148`, `WBS-001-01149`, `WBS-001-01150`<br>
```

## Issue #21 — 固定パズル問題データとROM形式を決める

本文SHA-256 before: `7a6b6547b8a1c113f5fbbf0937ff09e7ec8e8a58aa0a935e1e0929fbf2fcb75c`
候補SHA-256 after: `6152fd725ac420d79e3ebd916bd10974e0ff838e6292ff99b3ccea5eed88f575`

```diff
--- issue-21-before
+++ issue-21-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-PUZZLE-DATA-SPEC-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -17,7 +18,7 @@
␠
 **仮ID:** `MIG-PUZZLE-DATA-SPEC-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codex（形式判断待ちあり）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01151`, `WBS-001-01152`, `WBS-001-01153`, `WBS-001-01154`, `WBS-001-01155`, `WBS-001-01156`, `WBS-001-01157`<br>
```

## Issue #22 — 固定パズルデータ生成・検証ツールを作成する

本文SHA-256 before: `c09f207d9f328504fc39ebf32ff857cfc41300f12de8de919aa1867859c36571`
候補SHA-256 after: `2962301a3da005d8fea1ff656a76b8c6aaffaecde2c64ed8acd29076d5b74676`

```diff
--- issue-22-before
+++ issue-22-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-PUZZLE-GEN-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -26,7 +27,7 @@
␠
 **仮ID:** `MIG-PUZZLE-GEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01158`, `WBS-001-01159`, `WBS-001-01160`, `WBS-001-01161`, `WBS-001-01162`, `WBS-001-01163`, `WBS-001-01164`, `WBS-001-01165`, `WBS-001-01166`, `WBS-001-01167`, `WBS-001-01168`, `WBS-001-01169`, `WBS-001-01170`, `WBS-001-01171`, `WBS-001-01172`, `WBS-001-01173`<br>
```

## Issue #23 — 承認済み固定パズル問題を制作・検証する

本文SHA-256 before: `a16afc14ab28c0f09173ca76af849864f19b9a5a1bfd4b1da2b3b5ed1c328ad6`
候補SHA-256 after: `bafffc665a632e095c181a82e9a3b25c0987cc577727d168bf7bd00ce1b24708`

```diff
--- issue-23-before
+++ issue-23-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-PUZZLE-CONTENT-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -20,7 +21,7 @@
␠
 **仮ID:** `MIG-PUZZLE-CONTENT-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex（収録方針の判断あり）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01174`, `WBS-001-01175`, `WBS-001-01176`, `WBS-001-01177`, `WBS-001-01178`, `WBS-001-01179`, `WBS-001-01180`, `WBS-001-01181`, `WBS-001-01182`, `WBS-001-01183`<br>
```

## Issue #24 — 固定パズルのゲームフローを実装する

本文SHA-256 before: `267dfa9a238e7e5d5d8f5f4f5d43efb0c058b179ed792e0ea2f9cbfda6e8598d`
候補SHA-256 after: `04ad1d719639d73e624801b27db8b34a00099c42432bc8d47a54efd2038ad375`

```diff
--- issue-24-before
+++ issue-24-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-PUZZLE-RUNTIME-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -23,7 +24,7 @@
␠
 **仮ID:** `MIG-PUZZLE-RUNTIME-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01184`, `WBS-001-01185`, `WBS-001-01186`, `WBS-001-01187`, `WBS-001-01188`, `WBS-001-01189`, `WBS-001-01190`, `WBS-001-01191`, `WBS-001-01192`, `WBS-001-01193`, `WBS-001-01194`, `WBS-001-01195`, `WBS-001-01196`<br>
```

## Issue #25 — 固定パズルの自動・機械検証を行う

本文SHA-256 before: `07af49f2f1b5a26fe75e3ec3324d5dc56730924439fa998883bf9b10929afff6`
候補SHA-256 after: `bc6ce2abd123dce30d7b866ece96f074b4557ee5708c578dce9634772fbc3ca1`

```diff
--- issue-25-before
+++ issue-25-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-PUZZLE-VERIFY-CODEX-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -15,7 +16,7 @@
␠
 **仮ID:** `MIG-PUZZLE-VERIFY-CODEX-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01198`, `WBS-001-01199`, `WBS-001-01200`, `WBS-001-01201`, `WBS-001-01202`<br>
```

## Issue #26 — SameBoy・必要時の実機で固定パズルを確認する

本文SHA-256 before: `01a02a9bd4cd21ea861615e5cddc2e81a5a5b4a6a2fb6f07f91deeb1be5dd4cf`
候補SHA-256 after: `9edc3492e9ec86f04182d9e7728d76e4fd806eebc713d2bba92b18ec6d3e9475`

```diff
--- issue-26-before
+++ issue-26-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-PUZZLE-VERIFY-HUMAN-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -12,7 +13,7 @@
␠
 **仮ID:** `MIG-PUZZLE-VERIFY-HUMAN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01203`, `WBS-001-01204`<br>
```

## Issue #27 — 人が作る初版BGM資産の機械的な追跡・入力確認を整える

本文SHA-256 before: `a7e2a4b0a9dce00e2d0ba7f63050ec69b658292643bf80e93e4ce03a2471893d`
候補SHA-256 after: `b5ea1552776c251527848532f4f05be987405d9e1d64b3a9cfec9c1a55bfd83d`

```diff
--- issue-27-before
+++ issue-27-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-BGM-CODEX-SUPPORT-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -13,7 +14,7 @@
␠
 **仮ID:** `MIG-BGM-CODEX-SUPPORT-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01608`, `WBS-001-01609`, `WBS-001-01610`<br>
```

## Issue #28 — 初版3曲をhUGETrackerで作曲・確定する

本文SHA-256 before: `a9b3be7e058bc03f6ea5200ecc9f76c214ae98277837cb28306e23629e1125b6`
候補SHA-256 after: `f3cc4883eb70556914d0d75be3a2df5eb0a5d74148462456805e834b854f457d`

```diff
--- issue-28-before
+++ issue-28-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-BGM-HUMAN-CREATE-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -13,7 +14,7 @@
␠
 **仮ID:** `MIG-BGM-HUMAN-CREATE-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01608`, `WBS-001-01609`, `WBS-001-01610`<br>
```

## Issue #29 — 初版3曲の音色・音量・チャンネル構成を人が比較する

本文SHA-256 before: `f7f0084c4b87ccf247fb4ae98e5a0180972e62352aa0c28a6fec306e34c8fe7e`
候補SHA-256 after: `a4b6609ed59804e0ee915b48e7dfab8644afbbc044b100bd8d8b02215b94cade`

```diff
--- issue-29-before
+++ issue-29-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-BGM-HUMAN-REVIEW-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-BGM-HUMAN-REVIEW-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01611`<br>
```

## Issue #30 — 初版BGMの曲データを変換・配置してROMへ組み込む

本文SHA-256 before: `514bdeae4aa57d67266fe0282dc2561da864f363a06b91c6a8a03d89d3c7f5f7`
候補SHA-256 after: `5c528f67c92c4c010d51d40bec119246e41ed38fc07731c5981bfbd7c6fabcbc`

```diff
--- issue-30-before
+++ issue-30-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-BGM-CODEX-INTEGRATE-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-BGM-CODEX-INTEGRATE-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01612`<br>
```

## Issue #31 — 統合・再生処理済み初版BGMをSameBoyで最終確認する

本文SHA-256 before: `a2769e379f155435c7752e4de0d0c9f1d154c7d8b8b97166fb44bda4276d402a`
候補SHA-256 after: `52b6c50b7a664f3b6006588d8e132bc32b79771f19ed4af644cffb12779799b4`

```diff
--- issue-31-before
+++ issue-31-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-BGM-HUMAN-LISTEN-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-BGM-HUMAN-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01612`<br>
```

## Issue #32 — 新ArrangementPlan ROMを人がSameBoyで試聴する

本文SHA-256 before: `13fd48e1626a78ddf9cf77b837f1cb9fd4b1945852ea7a82bd97f0c2103cc623`
候補SHA-256 after: `3729de9588c50ced322f97fe73790e78ffbe927803953a9c4491319fc1f4c0d2`

```diff
--- issue-32-before
+++ issue-32-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-MUSIC-ARRANGEMENT-LISTEN-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-MUSIC-ARRANGEMENT-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01740`<br>
```

## Issue #33 — Structure-aware ArrangementPlan ROMを人がSameBoyで試聴する

本文SHA-256 before: `ee29e36db5096e33ea98e1303e6e56b43f977e67160459521a19b76945ec0398`
候補SHA-256 after: `2c98eb5649c3967698baa61081acc5b82aa875ca27219c1773c60fabae1a8a77`

```diff
--- issue-33-before
+++ issue-33-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-MUSIC-STRUCTURE-LISTEN-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-MUSIC-STRUCTURE-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01746`<br>
```

## Issue #34 — full-song JSONからUGE・ASM・ROMまでを機械検証する

本文SHA-256 before: `c132947c28b3e20c8a49def183d59f348b288413e379ecc85aee7ee5c1fc63fc`
候補SHA-256 after: `910a4dbd841ed6c420a53494beb1610070930e669c75e13e60310b6914c54258`

```diff
--- issue-34-before
+++ issue-34-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-MUSIC-FULLSONG-E2E-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-MUSIC-FULLSONG-E2E-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01752`<br>
```

## Issue #35 — full-song ROMを人がSameBoyで試聴する

本文SHA-256 before: `0458dd8af8134dc0c6b483e91a1c227535603d15970927d1f01812c6da5ed5ae`
候補SHA-256 after: `aa783a4e0607087bd77f10eb063feb040bedbe5390c4c49562a731ff9aa40e04`

```diff
--- issue-35-before
+++ issue-35-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-MUSIC-FULLSONG-LISTEN-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-MUSIC-FULLSONG-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01753`<br>
```

## Issue #36 — full-song song dataの配置を実装・機械検証する

本文SHA-256 before: `c546fbd66046cb025d2bfdd19ce64bc30681889b0812d1b127653d9f3638207a`
候補SHA-256 after: `b3f65be2306ab8c4e0b73f334d0ce4308f004a1df26b192fac9790b4e60a1de9`

```diff
--- issue-36-before
+++ issue-36-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-MUSIC-ROM-LAYOUT-CODEX-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -13,7 +14,7 @@
␠
 **仮ID:** `MIG-MUSIC-ROM-LAYOUT-CODEX-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01757`, `WBS-001-01758`, `WBS-001-01759`<br>
```

## Issue #37 — full-song layout ROMを人がSameBoyで試聴する

本文SHA-256 before: `7c29121ee01c78c503414e12042fece057908da8506e5455e04cce1e217e42b6`
候補SHA-256 after: `faf7e1e56baa661073e79c0c391bdc46294065d06d5efd973ff61789c71b5ab8`

```diff
--- issue-37-before
+++ issue-37-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-MUSIC-ROM-LAYOUT-LISTEN-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-MUSIC-ROM-LAYOUT-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01760`<br>
```

## Issue #38 — tempo修正版抜粋ROMを人が再試聴する

本文SHA-256 before: `7dc226a7ac113928a0294754e4855e66a2f52a4560a559170db316b2246b19cf`
候補SHA-256 after: `80fa24dea8234a33f2086d4e7a866d992e7ff44603383d2c3c229265cc0bb648`

```diff
--- issue-38-before
+++ issue-38-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-MUSIC-TEMPO-RETEST-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -12,7 +13,7 @@
␠
 **仮ID:** `MIG-MUSIC-TEMPO-RETEST-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01764`, `WBS-001-01768`<br>
```

## Issue #39 — 承認済み16秒Maple Leaf Rag単旋律ROMを人が試聴する

本文SHA-256 before: `08c422d18dd19fc00aacc86088609c68698e4ec6e54b25fe3b04700ce1ddc06d`
候補SHA-256 after: `ceb00ef51bff2681c921f5ebca1bf09da7c1f6b0e915b79531680566257a335c`

```diff
--- issue-39-before
+++ issue-39-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-MUSIC-16SEC-LISTEN-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -12,7 +13,7 @@
␠
 **仮ID:** `MIG-MUSIC-16SEC-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01769`, `WBS-001-01771`<br>
```

## Issue #40 — 初版ゲーム効果音のJSON資産を作成する

本文SHA-256 before: `c78c44f30aecc40199f54a5615bce0f1a47a186b8209965385b69f0168525bac`
候補SHA-256 after: `44822d552273a6881c2b582a14961334120237eea11de5e75f95c32a47541c00`

```diff
--- issue-40-before
+++ issue-40-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-SFX-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -19,7 +20,7 @@
␠
 **仮ID:** `MIG-SFX-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01613`, `WBS-001-01616`, `WBS-001-01617`, `WBS-001-01618`, `WBS-001-01619`, `WBS-001-01620`, `WBS-001-01621`, `WBS-001-01622`, `WBS-001-01623`<br>
```

## Issue #41 — タイトル・プレイ・クリア時のBGMを再生する

本文SHA-256 before: `512d56fad80d169906c61dc8ff4fe206b636f0a62b4686826b6f8f452dca9d9b`
候補SHA-256 after: `0345a90b1131e8873146113197bdeb4c4fd619f425df9c99c147e98e9e62e92d`

```diff
--- issue-41-before
+++ issue-41-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-SOUND-RUNTIME-BGM-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -14,7 +15,7 @@
␠
 **仮ID:** `MIG-SOUND-RUNTIME-BGM-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01643`, `WBS-001-01648`, `WBS-001-01649`, `WBS-001-01650`<br>
```

## Issue #42 — ゲーム操作イベントへ決定/キャンセル/マス/SFXを接続する

本文SHA-256 before: `3d7cd1f1764282ae5463f810fe3fb1c005c5544f729ad7fe9c9cb04f23d7eb99`
候補SHA-256 after: `1cbad8e26d5d7a401a980bf53139988c8f3521d4327dce4a3f7801e70d0c6302`

```diff
--- issue-42-before
+++ issue-42-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-SOUND-RUNTIME-SFX-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -18,7 +19,7 @@
␠
 **仮ID:** `MIG-SOUND-RUNTIME-SFX-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01647`, `WBS-001-01652`, `WBS-001-01653`, `WBS-001-01654`, `WBS-001-01655`, `WBS-001-01656`, `WBS-001-01657`, `WBS-001-01658`<br>
```

## Issue #43 — ゲーム全体の最終テスト計画・受入マトリクスを作成する

本文SHA-256 before: `fd756a6b9c67fe9d9f00143dd41de52e55a6eb8a08bca1552a4e92cb1b4a4261`
候補SHA-256 after: `5684cf90396ad40ff51fcabebe17eb269f483bf66e518d9d98964ab90d9406fa`

```diff
--- issue-43-before
+++ issue-43-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-RELEASE-TEST-PLAN-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-RELEASE-TEST-PLAN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codexが既存仕様/実装/テストから計画案を作成し、テスト範囲はユーザーが承認。GitHub assigneeは未設定。<br>
 **旧WBS ID:** `WBS-001-01660`<br>
```

## Issue #44 — ゲーム本体の最終検証を実施して受入結果を記録する

本文SHA-256 before: `77f527da9bb5540a5b67879f192b9e1dc8b2bafee4a959a508621d2fa68e8a56`
候補SHA-256 after: `4490dd9d5c5e21c6ea6abb0f61a90f5928a2ce572e2f1ef811ab4cebaa0f1ded`

```diff
--- issue-44-before
+++ issue-44-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-RELEASE-TEST-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-RELEASE-TEST-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codex（範囲要判断）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01660`<br>
```

## Issue #45 — 実機検証用フラッシュカートの有無と方針を判断する

本文SHA-256 before: `a4218eeb636787b0a16acde2ae371106c01ac195f4eb4fd471b0a0a3727ae938`
候補SHA-256 after: `f8a6fde937df9a968c58a6b24d6cc768bba6bad8277a38ebfa763d977a1e3d70`

```diff
--- issue-45-before
+++ issue-45-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-RELEASE-FLASHCART-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -11,7 +12,7 @@
␠
 **仮ID:** `MIG-RELEASE-FLASHCART-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01661`<br>
```

## Issue #46 — README最終版をゲーム全体の受入後に整備する

本文SHA-256 before: `c87a42257217d77193bd977eb3907cde1225c644f56458680615e35f607b3e1a`
候補SHA-256 after: `9c7206f7c1109fb48ed693f6dc41188195c185097453146bbac58ab2bcb3f3c2`

```diff
--- issue-46-before
+++ issue-46-proposed
@@ -1,6 +1,7 @@
 **Migration tracking ID:** `MIG-RELEASE-README-001`␠␠
 **登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点:** 登録時の初期状態はOpen。現在状態はこのIssueのOpen/Closedで確認してください。␠␠
+**切替後の運用案（Issue #7 Phase Bで適用）:** 正本切替成立後の進捗管理はGitHub Issuesのみとし、このIssueのchecklist、作業結果コメント、commit・検証記録、必要なHuman結果を記録します。Issue #7に成立記録と進捗更新再開時刻が記録されるまでは、Issue進捗freezeを維持し、このIssueを含む開発・研究Issueを進捗更新に使用しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。Phase Bの逐次更新中または部分成功中に更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
 **仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
@@ -12,7 +13,7 @@
␠
 **仮ID:** `MIG-RELEASE-README-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で承認済みWBSから登録・照合された記録です。移行管理ID、旧WBS ID、承認済みWBS SHA、checklist、担当、受入条件、Human条件、証跡はこの本文と対応表に保持します。登録時点の情報と現在のIssue状態・進捗を区別してください。
 **推奨ラベル:** `documentation`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01662`, `WBS-001-01664`<br>
```

# Phase A最終修正案 v2

> **対象snapshot:** `reports/wbs-github-issues-cutover-snapshot-main-policy-review.json`（取得時刻 2026-12-02 00:05:34 UTC UTC）。Issue #9〜#46の38件と別対象Issue #4を含む。ライブ本文は変更していない。前半のv1は2026-12-01時点のPhase A提案として履歴保持し、このv2がmain一本化・配布方針の更新案である。

## 共通変更と保持確認

38件すべてについて、登録時点Openの履歴と現在state参照を分離し、Issue #7 cutover成立記録・進捗更新再開時刻が確定するまでWBS正本/freezeを維持する条件を記載する。今後の仕様・実装・test参照は`main`へ変更するが、固定WBS SHA、過去候補commit・履歴リンク、migration ID、旧WBS ID、checklist状態、担当、Human条件、証跡、登録時関係はそのまま保持する。

| Issue | 変更前body SHA-256 | 提案body SHA-256 | 主な差分 |
|---:|---|---|---|
| #9 | `a00309381f6f1dea0f149bc492a217fb98ae23b437b097b0ae365a3681dc9176` | `9a0c3e8da4d07ca65e8bd62eb7bc7b1348709f0301a8cc0708ffedc47cd07245` | main基準・条件付きIssue運用 |
| #10 | `9fdb38f93a28c5ef112ba1c631345934489db563dfeffdca59af395585628130` | `bc6cc7408888bd46320e4e42661fc490d190d8133db7f7b3c916d319f442a831` | main基準・条件付きIssue運用 |
| #11 | `89eeb943f435c9306ad4d5e5670ad11baecc67fb6bed0db50141fffe5b10a8ca` | `6852e7509124c34dc6597bcc8b102f248877516580f31094932b32ac9724f1f7` | main基準・条件付きIssue運用 |
| #12 | `f72cb558042098c85aad5ccddcd2cbb6b9d75226c00371c2cbe62c2fba348e8e` | `8e99e554ddecaa2d7bf95a054ddb212d17bb4e8b9be3569e2d493588b45416d8` | main基準・条件付きIssue運用 |
| #13 | `6ac8511c7c8d3ba9a7eaab84f92de321bc6aedd72a02c32214f51c76b6ccceb4` | `5aa70cdd1b852c2cf1da4c3ebdfd62fa89a98019d1821799a3e31223942deef0` | main基準・条件付きIssue運用 |
| #14 | `79bc44560fb1d38e3277e570d83c702cd00be4c5eb6d2e8cd952d5b4fb707662` | `827284bc915baa9e39a95c1233a16437d73aeead89ce16f9369748a1561f8a89` | ROMリリース範囲 |
| #15 | `9063343002b7955381dba11e0f025465c5ebcbd5cea2e75f96046c3c8319f241` | `cd87e91b04954739fdb6d95cc953e41ee14a670f9bb63f084c496fde71470a32` | main基準・条件付きIssue運用 |
| #16 | `76db7a9b8bb995647074081f949b60ea8a7801c40757fce275f5600e9ebcacbe` | `ea59776cfa330fd018e8bacf511e4de3d0d0df12154216595e61a72028e7bc24` | main基準・条件付きIssue運用 |
| #17 | `6b78231261a97703c595ba6b718c911f4d46aac4a89dfe9ca5b56951474ad548` | `f7baaf6701f73cb46a83606c48d4cb7521c2d3fe8e3dd8842975f163a94d3021` | main基準・条件付きIssue運用 |
| #18 | `27a0d801a1c221cb2945619553bf0b46173a914f2451031018caf9af87446287` | `db5d5bb315dcf4dd2b5827f8304493fb915e94918395a4e9a658a0910982e17e` | main基準・条件付きIssue運用 |
| #19 | `8b175ead23d2936ada90afb11993b765590821fc0481311f525f642c8a24599f` | `50e625fd7b3576852bca3256569b89207f38f852cc226e4c714cb68396b0b280` | main基準・条件付きIssue運用 |
| #20 | `afd8d9b0f6e3af860fa171fe5733fb4c4454b5167f0a22b3a8d40accd9aaa294` | `6dd5fb58adb0d1fd46f6063597b60c1924f6c24e677bb6fdeeb80f8aa7f3cd6a` | main基準・条件付きIssue運用 |
| #21 | `7a6b6547b8a1c113f5fbbf0937ff09e7ec8e8a58aa0a935e1e0929fbf2fcb75c` | `3686e1864778882a48deafcb3d12c5fa499a40ec8f722cb90de817b1181d6497` | main基準・条件付きIssue運用 |
| #22 | `c09f207d9f328504fc39ebf32ff857cfc41300f12de8de919aa1867859c36571` | `f79669c791d7f93dc8f3100e6395d34831405b5dda795c7afc0af1140b11284b` | main基準・条件付きIssue運用 |
| #23 | `a16afc14ab28c0f09173ca76af849864f19b9a5a1bfd4b1da2b3b5ed1c328ad6` | `8c292d03fa86568536385f7b15be9fa5ba41c7fc10fd01fa075d60d38dc370a6` | main基準・条件付きIssue運用 |
| #24 | `267dfa9a238e7e5d5d8f5f4f5d43efb0c058b179ed792e0ea2f9cbfda6e8598d` | `0e879cc823319985e9000201e6118dda1203e5cd07af786139344bf57338978c` | main基準・条件付きIssue運用 |
| #25 | `07af49f2f1b5a26fe75e3ec3324d5dc56730924439fa998883bf9b10929afff6` | `b567e7f1d2f30e002e3cbc2bc8e9462cc8a320851f5b89dd4663772d9d352a3f` | main基準・条件付きIssue運用 |
| #26 | `01a02a9bd4cd21ea861615e5cddc2e81a5a5b4a6a2fb6f07f91deeb1be5dd4cf` | `15260819761fdcc72a4b5f6121abd39158aa43925b0c77e2d258bdeef8258302` | main基準・条件付きIssue運用 |
| #27 | `a7e2a4b0a9dce00e2d0ba7f63050ec69b658292643bf80e93e4ce03a2471893d` | `4bd5d7db56d5b7ed1403120a3c09250b42312a4d65ceed94f468d405744354f5` | main基準・条件付きIssue運用 |
| #28 | `a9b3be7e058bc03f6ea5200ecc9f76c214ae98277837cb28306e23629e1125b6` | `8350cf28a9e3bd2acefb2695a394b3e202bf4e7f19f254df025ee288bd2476b8` | main基準・条件付きIssue運用 |
| #29 | `f7f0084c4b87ccf247fb4ae98e5a0180972e62352aa0c28a6fec306e34c8fe7e` | `15834fbb55f521956681c570ad7f90d850f4f2d7bb547b8d634fa9d3864a7a56` | main基準・条件付きIssue運用 |
| #30 | `514bdeae4aa57d67266fe0282dc2561da864f363a06b91c6a8a03d89d3c7f5f7` | `ced305a0a747b096ad1d6a3dda84db01809ccd48f3dafdcda2f03a2675810690` | main基準・条件付きIssue運用 |
| #31 | `a2769e379f155435c7752e4de0d0c9f1d154c7d8b8b97166fb44bda4276d402a` | `a6ca08ca16ff96ace5a1ee354dc926d99bf221f4365cb9a0f9f28e2fb781953e` | main基準・条件付きIssue運用 |
| #32 | `13fd48e1626a78ddf9cf77b837f1cb9fd4b1945852ea7a82bd97f0c2103cc623` | `a4a474eda1b8a5e44276f3d8617f51e630fef87c80c2ac7e78b4d4e9d1841b19` | main基準・条件付きIssue運用 |
| #33 | `ee29e36db5096e33ea98e1303e6e56b43f977e67160459521a19b76945ec0398` | `7f40ed0837bff50bbf835e750afd2aedc269410b3b70c6f12cbbee41d42a23c7` | main基準・条件付きIssue運用 |
| #34 | `c132947c28b3e20c8a49def183d59f348b288413e379ecc85aee7ee5c1fc63fc` | `803ecf0d834603add8287dacdfa03b6c952ec3487111ecbf385ec8f1e0bf31cf` | main基準・条件付きIssue運用 |
| #35 | `0458dd8af8134dc0c6b483e91a1c227535603d15970927d1f01812c6da5ed5ae` | `5e6437d742e43dd7f0402de187bc928869d75fe5198b2069ea785b5e91a1484a` | main基準・条件付きIssue運用 |
| #36 | `c546fbd66046cb025d2bfdd19ce64bc30681889b0812d1b127653d9f3638207a` | `595e9cb7baa4495cb1fb6d5ec86fef702aa5d26ca04f0ce0b16985330b77930e` | main基準・条件付きIssue運用 |
| #37 | `7c29121ee01c78c503414e12042fece057908da8506e5455e04cce1e217e42b6` | `9e71387c9125f82c86a69ae83bfda86a77d4ded487cfadde95e567766cf4aa12` | main基準・条件付きIssue運用 |
| #38 | `7dc226a7ac113928a0294754e4855e66a2f52a4560a559170db316b2246b19cf` | `efbdcf7eb0b10965ee23424e1b388a19369f0162114b2d4023235a680a868f60` | main基準・条件付きIssue運用 |
| #39 | `08c422d18dd19fc00aacc86088609c68698e4ec6e54b25fe3b04700ce1ddc06d` | `bb7547c314669cacc53e82b2ac006437734b19aba20f83be36e473cfd95f4b9f` | main基準・条件付きIssue運用 |
| #40 | `c78c44f30aecc40199f54a5615bce0f1a47a186b8209965385b69f0168525bac` | `6091332032410ad0cfb2603819ed3e6435a3651270ec8c7a35b639b54d1b4427` | main基準・条件付きIssue運用 |
| #41 | `512d56fad80d169906c61dc8ff4fe206b636f0a62b4686826b6f8f452dca9d9b` | `964e03af2e6a294ad6550ad609a9ac40625d5c2749fc99508447ba27edec617e` | main基準・条件付きIssue運用 |
| #42 | `3d7cd1f1764282ae5463f810fe3fb1c005c5544f729ad7fe9c9cb04f23d7eb99` | `f24d90a9f47ac556182a433ef860a9f79ef5bc110c3c11589a0115b0f0d911ad` | main基準・条件付きIssue運用 |
| #43 | `fd756a6b9c67fe9d9f00143dd41de52e55a6eb8a08bca1552a4e92cb1b4a4261` | `f2488799ef87f80cd957eacf7bcf094f7dcd77beeac0f2233b949ff8b21b25bd` | ROM向けtest plan |
| #44 | `77f527da9bb5540a5b67879f192b9e1dc8b2bafee4a959a508621d2fa68e8a56` | `1ffd652f52689a8c3313ac0af3e93b4453d1c847e58db65ba91043228fc95052` | ROM受入commit/hash |
| #45 | `a4218eeb636787b0a16acde2ae371106c01ac195f4eb4fd471b0a0a3727ae938` | `ab330e5f9b37b7dcca5e7af4db78c8709d3cfe52be1819d323b806a94866bbfa` | Human実機判断 |
| #46 | `c87a42257217d77193bd977eb3907cde1225c644f56458680615e35f607b3e1a` | `a3baee149501d913632f25d87e9ea56303937c890cd543a68590c901cc456e7c` | README配布区分 |

| #4（別対象） | `5e576154fe22acea4388790e45fafa26ba07caeb2f08e1572862df843a970a34` | `6aeb2c78329aa4c26d6f6475df9ec16294ffdfd459741fe229170f8d03456447` | Web開発版・Pages provenance・stale run防止 |

### Snapshot上の一括適用検証

- 提案生成対象: #9〜#46の38件とIssue #4の1件。snapshot内の該当bodyへ差分を適用した場合、各after SHA-256は下記diffに記録した候補本文と一致する。
- metadata/chk保持検査: 全38件でstable migration ID、承認WBS SHA、旧WBS ID列、checkbox個数がbefore/afterで一致。ラベル、assignee、state、parent/blocked-byは本文提案で変更せず、live更新もしていない。
- Issue #4はIssue #9〜#46の38件集計と別に管理し、同Issueの受入要件・チェック状態を変更せず追記だけを提案する。
- 親子32辺、開発・研究必須依存37辺はsnapshot上変更なし。新規Release Issueとその親/依存は候補文書だけであり、実関係を作成していない。

## Issue #4の候補全文差分

```diff
--- issue-4-live-before
+++ issue-4-proposed-after
@@ -73,4 +73,16 @@
 - PWA化・オフラインキャッシュ・ホーム画面追加
 - セーブデータ同期、クラウド保存、オンライン通信
␠
-これらは必要になった時点で別Issueとして検討する。+これらは必要になった時点で別Issueとして検討する。
+
+## 2026-12-02 配布方針追記案（Issue #4用・未反映）
+
+- Webアプリは開発版・動作確認環境です。正式リリースはGame Boy ROMで、Web版の完成・受入は正式ROM公開の必須条件にしません。両方で同じゲームソース・ROMを使い、Web固有問題とゲーム本体の問題を分けます。
+- 必要な変更を含む`main`へのpushを起点とし、必須自動test、ROM build/検証、Web固有testとPages artifact検証がすべて成功した場合にだけ公開します。失敗時は直前の正常公開を維持します。
+- ROMを一度build・検証し、同じartifactをWeb配布物に使います。artifact digest、source commit SHA、公開ROMのSHA-256を照合します。
+- Pages専用concurrencyと古いrunのcancel、deploy直前のGitHub `main`実SHA再確認を組み合わせ、対象SHAが最新でないrunはdeployしません。後から終わった古いrunが公開を巻き戻さないようにし、deploy後も公開SHA/hashを検証します。
+- 160×144表示領域外に`Development Build`/「開発版」、完全なsource commit SHA、build UTC日時、ROM識別情報を表示します。ROM SHA-256は公開artifact metadataまたはsidecarから追跡可能にします。
+- 現行のbinjgb/Cartouche比較、固定ROM自動起動、任意ROM選択・upload UIなし、iPhone Safariタッチ、PC keyboard、160×144比率、音声、license、生成ROMをsource Git履歴へ含めない要件、自動検証とHuman確認を保ちます。
+- 通信対戦、PWA、save同期等は追加しません。
+
+GitHub Pagesは現在無効です。これはIssue #4本文の変更案だけで、本文更新・実装・公開は行いません。
```

## Issue #9〜#46の候補全文差分

### Issue #9 — 初回開封3×3安全領域を実装・検証する

- before SHA-256: `a00309381f6f1dea0f149bc492a217fb98ae23b437b097b0ae365a3681dc9176`
- after SHA-256: `9a0c3e8da4d07ca65e8bd62eb7bc7b1348709f0301a8cc0708ffedc47cd07245`

```diff
--- issue-9-live-before
+++ issue-9-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-GAME-BOARD-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01027` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01027.md)
 - [`WBS-001-01029` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01029.md)
@@ -24,7 +24,7 @@
␠
 **仮ID:** `MIG-GAME-BOARD-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01027`, `WBS-001-01029`, `WBS-001-01031`, `WBS-001-01032`, `WBS-001-01033`, `WBS-001-01034`, `WBS-001-01035`, `WBS-001-01036`, `WBS-001-01037`, `WBS-001-01038`, `WBS-001-01039`, `WBS-001-01040`, `WBS-001-01041`, `WBS-001-01042`<br>
```

### Issue #10 — 入力リピート・SELECTの役割・未確定UI表示を整理する

- before SHA-256: `9fdb38f93a28c5ef112ba1c631345934489db563dfeffdca59af395585628130`
- after SHA-256: `bc6cc7408888bd46320e4e42661fc490d190d8133db7f7b3c916d319f442a831`

```diff
--- issue-10-live-before
+++ issue-10-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-UI-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01054` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01054.md)
 - [`WBS-001-01073` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01073.md)
@@ -14,7 +14,7 @@
␠
 **仮ID:** `MIG-UI-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codex（仕様判断項目あり）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01054`, `WBS-001-01073`, `WBS-001-01104`, `WBS-001-01140`<br>
```

### Issue #11 — 固定パズルモードを完了する

- before SHA-256: `89eeb943f435c9306ad4d5e5670ad11baecc67fb6bed0db50141fffe5b10a8ca`
- after SHA-256: `6852e7509124c34dc6597bcc8b102f248877516580f31094932b32ac9724f1f7`

```diff
--- issue-11-live-before
+++ issue-11-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01141` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01141.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-PUZZLE-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01141`<br>
```

### Issue #12 — ゲームサウンドを完成する

- before SHA-256: `f72cb558042098c85aad5ccddcd2cbb6b9d75226c00371c2cbe62c2fba348e8e`
- after SHA-256: `8e99e554ddecaa2d7bf95a054ddb212d17bb4e8b9be3569e2d493588b45416d8`

```diff
--- issue-12-live-before
+++ issue-12-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-SOUND-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01205` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01205.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-SOUND-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01205`<br>
```

### Issue #13 — PD曲のGame Boy自動編曲方式を段階的に検証する

- before SHA-256: `6ac8511c7c8d3ba9a7eaab84f92de321bc6aedd72a02c32214f51c76b6ccceb4`
- after SHA-256: `5aa70cdd1b852c2cf1da4c3ebdfd62fa89a98019d1821799a3e31223942deef0`

```diff
--- issue-13-live-before
+++ issue-13-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-RESEARCH-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01684` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01684.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-RESEARCH-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01684`<br>
```

### Issue #14 — ゲームの最終検証・公開準備を完了する

- before SHA-256: `79bc44560fb1d38e3277e570d83c702cd00be4c5eb6d2e8cd952d5b4fb707662`
- after SHA-256: `827284bc915baa9e39a95c1233a16437d73aeead89ce16f9369748a1561f8a89`

```diff
--- issue-14-live-before
+++ issue-14-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-RELEASE-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01659` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01659.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-RELEASE-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01659`<br>
@@ -97,3 +97,7 @@
 - 関連する移行管理Issue（親子・blocker関係ではない）: [1 — WBSによる進捗管理をGitHub Issuesへ移行する](https://github.com/ak-sekine/pocket-sweeper/issues/1), [3 — GitHub Issuesへの移行設計と実施計画の策定（Issue #1）](https://github.com/ak-sekine/pocket-sweeper/issues/3).
␠
 この関係一覧は登録時点の実番号を示す。本文中の`MIG-…`識別子は対応表との安定照合用に保持する。
+
+### 正式ROMリリース範囲（2026-12-02変更案）
+
+本Issueでは正式Game Boy ROMリリースの対象機能、受入条件、必要成果物、ユーザー判断を管理します。Web開発版の完成・受入や独立音楽研究を、ユーザーが明示的に選択しない限り正式ROMの必須gateにしません。GitHub ReleasesでのROM配布・tag・asset公開は独立作業Issue案で扱います。
```

### Issue #15 — 固定パズルモード全体の受入検証を管理する

- before SHA-256: `9063343002b7955381dba11e0f025465c5ebcbd5cea2e75f96046c3c8319f241`
- after SHA-256: `cd87e91b04954739fdb6d95cc953e41ee14a670f9bb63f084c496fde71470a32`

```diff
--- issue-15-live-before
+++ issue-15-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-VERIFY-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01197` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01197.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-PUZZLE-VERIFY-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01197`<br>
```

### Issue #16 — 初版BGMの制作・統合を完了する

- before SHA-256: `76db7a9b8bb995647074081f949b60ea8a7801c40757fce275f5600e9ebcacbe`
- after SHA-256: `ea59776cfa330fd018e8bacf511e4de3d0d0df12154216595e61a72028e7bc24`

```diff
--- issue-16-live-before
+++ issue-16-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-BGM-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01441` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01441.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-BGM-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01441`<br>
```

### Issue #17 — NormalizedScoreからArrangementPlanを説明可能に検証する

- before SHA-256: `6b78231261a97703c595ba6b718c911f4d46aac4a89dfe9ca5b56951474ad548`
- after SHA-256: `f7baaf6701f73cb46a83606c48d4cb7521c2d3fe8e3dd8842975f163a94d3021`

```diff
--- issue-17-live-before
+++ issue-17-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-ARRANGEMENT-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01734` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01734.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-ARRANGEMENT-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01734`<br>
```

### Issue #18 — full-song ROMのsong data配置を解決する

- before SHA-256: `27a0d801a1c221cb2945619553bf0b46173a914f2451031018caf9af87446287`
- after SHA-256: `db5d5bb315dcf4dd2b5827f8304493fb915e94918395a4e9a658a0910982e17e`

```diff
--- issue-18-live-before
+++ issue-18-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-ROM-LAYOUT-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01754` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01754.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-ROM-LAYOUT-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01754`<br>
```

### Issue #19 — BGM/SFXのゲーム内再生を完了する

- before SHA-256: `8b175ead23d2936ada90afb11993b765590821fc0481311f525f642c8a24599f`
- after SHA-256: `50e625fd7b3576852bca3256569b89207f38f852cc226e4c714cb68396b0b280`

```diff
--- issue-19-live-before
+++ issue-19-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-SOUND-RUNTIME-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01624` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01624.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-SOUND-RUNTIME-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01624`<br>
```

### Issue #20 — 固定パズルのモード・画面遷移仕様を決める

- before SHA-256: `afd8d9b0f6e3af860fa171fe5733fb4c4454b5167f0a22b3a8d40accd9aaa294`
- after SHA-256: `6dd5fb58adb0d1fd46f6063597b60c1924f6c24e677bb6fdeeb80f8aa7f3cd6a`

```diff
--- issue-20-live-before
+++ issue-20-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-MODE-SPEC-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01142` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01142.md)
 - [`WBS-001-01143` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01143.md)
@@ -19,7 +19,7 @@
␠
 **仮ID:** `MIG-PUZZLE-MODE-SPEC-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codex（製品判断待ちを含む）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01142`, `WBS-001-01143`, `WBS-001-01144`, `WBS-001-01145`, `WBS-001-01146`, `WBS-001-01147`, `WBS-001-01148`, `WBS-001-01149`, `WBS-001-01150`<br>
```

### Issue #21 — 固定パズル問題データとROM形式を決める

- before SHA-256: `7a6b6547b8a1c113f5fbbf0937ff09e7ec8e8a58aa0a935e1e0929fbf2fcb75c`
- after SHA-256: `3686e1864778882a48deafcb3d12c5fa499a40ec8f722cb90de817b1181d6497`

```diff
--- issue-21-live-before
+++ issue-21-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-DATA-SPEC-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01151` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01151.md)
 - [`WBS-001-01152` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01152.md)
@@ -17,7 +17,7 @@
␠
 **仮ID:** `MIG-PUZZLE-DATA-SPEC-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codex（形式判断待ちあり）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01151`, `WBS-001-01152`, `WBS-001-01153`, `WBS-001-01154`, `WBS-001-01155`, `WBS-001-01156`, `WBS-001-01157`<br>
```

### Issue #22 — 固定パズルデータ生成・検証ツールを作成する

- before SHA-256: `c09f207d9f328504fc39ebf32ff857cfc41300f12de8de919aa1867859c36571`
- after SHA-256: `f79669c791d7f93dc8f3100e6395d34831405b5dda795c7afc0af1140b11284b`

```diff
--- issue-22-live-before
+++ issue-22-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-GEN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01158` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01158.md)
 - [`WBS-001-01159` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01159.md)
@@ -26,7 +26,7 @@
␠
 **仮ID:** `MIG-PUZZLE-GEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01158`, `WBS-001-01159`, `WBS-001-01160`, `WBS-001-01161`, `WBS-001-01162`, `WBS-001-01163`, `WBS-001-01164`, `WBS-001-01165`, `WBS-001-01166`, `WBS-001-01167`, `WBS-001-01168`, `WBS-001-01169`, `WBS-001-01170`, `WBS-001-01171`, `WBS-001-01172`, `WBS-001-01173`<br>
```

### Issue #23 — 承認済み固定パズル問題を制作・検証する

- before SHA-256: `a16afc14ab28c0f09173ca76af849864f19b9a5a1bfd4b1da2b3b5ed1c328ad6`
- after SHA-256: `8c292d03fa86568536385f7b15be9fa5ba41c7fc10fd01fa075d60d38dc370a6`

```diff
--- issue-23-live-before
+++ issue-23-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-CONTENT-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01174` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01174.md)
 - [`WBS-001-01175` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01175.md)
@@ -20,7 +20,7 @@
␠
 **仮ID:** `MIG-PUZZLE-CONTENT-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex（収録方針の判断あり）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01174`, `WBS-001-01175`, `WBS-001-01176`, `WBS-001-01177`, `WBS-001-01178`, `WBS-001-01179`, `WBS-001-01180`, `WBS-001-01181`, `WBS-001-01182`, `WBS-001-01183`<br>
```

### Issue #24 — 固定パズルのゲームフローを実装する

- before SHA-256: `267dfa9a238e7e5d5d8f5f4f5d43efb0c058b179ed792e0ea2f9cbfda6e8598d`
- after SHA-256: `0e879cc823319985e9000201e6118dda1203e5cd07af786139344bf57338978c`

```diff
--- issue-24-live-before
+++ issue-24-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-RUNTIME-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01184` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01184.md)
 - [`WBS-001-01185` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01185.md)
@@ -23,7 +23,7 @@
␠
 **仮ID:** `MIG-PUZZLE-RUNTIME-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01184`, `WBS-001-01185`, `WBS-001-01186`, `WBS-001-01187`, `WBS-001-01188`, `WBS-001-01189`, `WBS-001-01190`, `WBS-001-01191`, `WBS-001-01192`, `WBS-001-01193`, `WBS-001-01194`, `WBS-001-01195`, `WBS-001-01196`<br>
```

### Issue #25 — 固定パズルの自動・機械検証を行う

- before SHA-256: `07af49f2f1b5a26fe75e3ec3324d5dc56730924439fa998883bf9b10929afff6`
- after SHA-256: `b567e7f1d2f30e002e3cbc2bc8e9462cc8a320851f5b89dd4663772d9d352a3f`

```diff
--- issue-25-live-before
+++ issue-25-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-VERIFY-CODEX-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01198` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01198.md)
 - [`WBS-001-01199` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01199.md)
@@ -15,7 +15,7 @@
␠
 **仮ID:** `MIG-PUZZLE-VERIFY-CODEX-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01198`, `WBS-001-01199`, `WBS-001-01200`, `WBS-001-01201`, `WBS-001-01202`<br>
```

### Issue #26 — SameBoy・必要時の実機で固定パズルを確認する

- before SHA-256: `01a02a9bd4cd21ea861615e5cddc2e81a5a5b4a6a2fb6f07f91deeb1be5dd4cf`
- after SHA-256: `15260819761fdcc72a4b5f6121abd39158aa43925b0c77e2d258bdeef8258302`

```diff
--- issue-26-live-before
+++ issue-26-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-VERIFY-HUMAN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01203` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01203.md)
 - [`WBS-001-01204` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01204.md)
@@ -12,7 +12,7 @@
␠
 **仮ID:** `MIG-PUZZLE-VERIFY-HUMAN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01203`, `WBS-001-01204`<br>
```

### Issue #27 — 人が作る初版BGM資産の機械的な追跡・入力確認を整える

- before SHA-256: `a7e2a4b0a9dce00e2d0ba7f63050ec69b658292643bf80e93e4ce03a2471893d`
- after SHA-256: `4bd5d7db56d5b7ed1403120a3c09250b42312a4d65ceed94f468d405744354f5`

```diff
--- issue-27-live-before
+++ issue-27-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-BGM-CODEX-SUPPORT-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01608` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01608.md)
 - [`WBS-001-01609` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01609.md)
@@ -13,7 +13,7 @@
␠
 **仮ID:** `MIG-BGM-CODEX-SUPPORT-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01608`, `WBS-001-01609`, `WBS-001-01610`<br>
```

### Issue #28 — 初版3曲をhUGETrackerで作曲・確定する

- before SHA-256: `a9b3be7e058bc03f6ea5200ecc9f76c214ae98277837cb28306e23629e1125b6`
- after SHA-256: `8350cf28a9e3bd2acefb2695a394b3e202bf4e7f19f254df025ee288bd2476b8`

```diff
--- issue-28-live-before
+++ issue-28-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-BGM-HUMAN-CREATE-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01608` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01608.md)
 - [`WBS-001-01609` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01609.md)
@@ -13,7 +13,7 @@
␠
 **仮ID:** `MIG-BGM-HUMAN-CREATE-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01608`, `WBS-001-01609`, `WBS-001-01610`<br>
```

### Issue #29 — 初版3曲の音色・音量・チャンネル構成を人が比較する

- before SHA-256: `f7f0084c4b87ccf247fb4ae98e5a0180972e62352aa0c28a6fec306e34c8fe7e`
- after SHA-256: `15834fbb55f521956681c570ad7f90d850f4f2d7bb547b8d634fa9d3864a7a56`

```diff
--- issue-29-live-before
+++ issue-29-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-BGM-HUMAN-REVIEW-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01611` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01611.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-BGM-HUMAN-REVIEW-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01611`<br>
```

### Issue #30 — 初版BGMの曲データを変換・配置してROMへ組み込む

- before SHA-256: `514bdeae4aa57d67266fe0282dc2561da864f363a06b91c6a8a03d89d3c7f5f7`
- after SHA-256: `ced305a0a747b096ad1d6a3dda84db01809ccd48f3dafdcda2f03a2675810690`

```diff
--- issue-30-live-before
+++ issue-30-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-BGM-CODEX-INTEGRATE-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01612` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01612.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-BGM-CODEX-INTEGRATE-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01612`<br>
```

### Issue #31 — 統合・再生処理済み初版BGMをSameBoyで最終確認する

- before SHA-256: `a2769e379f155435c7752e4de0d0c9f1d154c7d8b8b97166fb44bda4276d402a`
- after SHA-256: `a6ca08ca16ff96ace5a1ee354dc926d99bf221f4365cb9a0f9f28e2fb781953e`

```diff
--- issue-31-live-before
+++ issue-31-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-BGM-HUMAN-LISTEN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01612` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01612.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-BGM-HUMAN-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01612`<br>
```

### Issue #32 — 新ArrangementPlan ROMを人がSameBoyで試聴する

- before SHA-256: `13fd48e1626a78ddf9cf77b837f1cb9fd4b1945852ea7a82bd97f0c2103cc623`
- after SHA-256: `a4a474eda1b8a5e44276f3d8617f51e630fef87c80c2ac7e78b4d4e9d1841b19`

```diff
--- issue-32-live-before
+++ issue-32-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-ARRANGEMENT-LISTEN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01740` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01740.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-ARRANGEMENT-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01740`<br>
```

### Issue #33 — Structure-aware ArrangementPlan ROMを人がSameBoyで試聴する

- before SHA-256: `ee29e36db5096e33ea98e1303e6e56b43f977e67160459521a19b76945ec0398`
- after SHA-256: `7f40ed0837bff50bbf835e750afd2aedc269410b3b70c6f12cbbee41d42a23c7`

```diff
--- issue-33-live-before
+++ issue-33-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-STRUCTURE-LISTEN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01746` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01746.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-STRUCTURE-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01746`<br>
```

### Issue #34 — full-song JSONからUGE・ASM・ROMまでを機械検証する

- before SHA-256: `c132947c28b3e20c8a49def183d59f348b288413e379ecc85aee7ee5c1fc63fc`
- after SHA-256: `803ecf0d834603add8287dacdfa03b6c952ec3487111ecbf385ec8f1e0bf31cf`

```diff
--- issue-34-live-before
+++ issue-34-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-FULLSONG-E2E-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01752` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01752.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-FULLSONG-E2E-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01752`<br>
```

### Issue #35 — full-song ROMを人がSameBoyで試聴する

- before SHA-256: `0458dd8af8134dc0c6b483e91a1c227535603d15970927d1f01812c6da5ed5ae`
- after SHA-256: `5e6437d742e43dd7f0402de187bc928869d75fe5198b2069ea785b5e91a1484a`

```diff
--- issue-35-live-before
+++ issue-35-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-FULLSONG-LISTEN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01753` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01753.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-FULLSONG-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01753`<br>
```

### Issue #36 — full-song song dataの配置を実装・機械検証する

- before SHA-256: `c546fbd66046cb025d2bfdd19ce64bc30681889b0812d1b127653d9f3638207a`
- after SHA-256: `595e9cb7baa4495cb1fb6d5ec86fef702aa5d26ca04f0ce0b16985330b77930e`

```diff
--- issue-36-live-before
+++ issue-36-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-ROM-LAYOUT-CODEX-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01757` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01757.md)
 - [`WBS-001-01758` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01758.md)
@@ -13,7 +13,7 @@
␠
 **仮ID:** `MIG-MUSIC-ROM-LAYOUT-CODEX-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01757`, `WBS-001-01758`, `WBS-001-01759`<br>
```

### Issue #37 — full-song layout ROMを人がSameBoyで試聴する

- before SHA-256: `7c29121ee01c78c503414e12042fece057908da8506e5455e04cce1e217e42b6`
- after SHA-256: `9e71387c9125f82c86a69ae83bfda86a77d4ded487cfadde95e567766cf4aa12`

```diff
--- issue-37-live-before
+++ issue-37-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-ROM-LAYOUT-LISTEN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01760` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01760.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-ROM-LAYOUT-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01760`<br>
```

### Issue #38 — tempo修正版抜粋ROMを人が再試聴する

- before SHA-256: `7dc226a7ac113928a0294754e4855e66a2f52a4560a559170db316b2246b19cf`
- after SHA-256: `efbdcf7eb0b10965ee23424e1b388a19369f0162114b2d4023235a680a868f60`

```diff
--- issue-38-live-before
+++ issue-38-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-TEMPO-RETEST-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01764` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01764.md)
 - [`WBS-001-01768` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01768.md)
@@ -12,7 +12,7 @@
␠
 **仮ID:** `MIG-MUSIC-TEMPO-RETEST-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01764`, `WBS-001-01768`<br>
```

### Issue #39 — 承認済み16秒Maple Leaf Rag単旋律ROMを人が試聴する

- before SHA-256: `08c422d18dd19fc00aacc86088609c68698e4ec6e54b25fe3b04700ce1ddc06d`
- after SHA-256: `bb7547c314669cacc53e82b2ac006437734b19aba20f83be36e473cfd95f4b9f`

```diff
--- issue-39-live-before
+++ issue-39-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-16SEC-LISTEN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01769` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01769.md)
 - [`WBS-001-01771` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01771.md)
@@ -12,7 +12,7 @@
␠
 **仮ID:** `MIG-MUSIC-16SEC-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01769`, `WBS-001-01771`<br>
```

### Issue #40 — 初版ゲーム効果音のJSON資産を作成する

- before SHA-256: `c78c44f30aecc40199f54a5615bce0f1a47a186b8209965385b69f0168525bac`
- after SHA-256: `6091332032410ad0cfb2603819ed3e6435a3651270ec8c7a35b639b54d1b4427`

```diff
--- issue-40-live-before
+++ issue-40-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-SFX-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01613` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01613.md)
 - [`WBS-001-01616` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01616.md)
@@ -19,7 +19,7 @@
␠
 **仮ID:** `MIG-SFX-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01613`, `WBS-001-01616`, `WBS-001-01617`, `WBS-001-01618`, `WBS-001-01619`, `WBS-001-01620`, `WBS-001-01621`, `WBS-001-01622`, `WBS-001-01623`<br>
```

### Issue #41 — タイトル・プレイ・クリア時のBGMを再生する

- before SHA-256: `512d56fad80d169906c61dc8ff4fe206b636f0a62b4686826b6f8f452dca9d9b`
- after SHA-256: `964e03af2e6a294ad6550ad609a9ac40625d5c2749fc99508447ba27edec617e`

```diff
--- issue-41-live-before
+++ issue-41-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-SOUND-RUNTIME-BGM-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01643` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01643.md)
 - [`WBS-001-01648` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01648.md)
@@ -14,7 +14,7 @@
␠
 **仮ID:** `MIG-SOUND-RUNTIME-BGM-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01643`, `WBS-001-01648`, `WBS-001-01649`, `WBS-001-01650`<br>
```

### Issue #42 — ゲーム操作イベントへ決定/キャンセル/マス/SFXを接続する

- before SHA-256: `3d7cd1f1764282ae5463f810fe3fb1c005c5544f729ad7fe9c9cb04f23d7eb99`
- after SHA-256: `f24d90a9f47ac556182a433ef860a9f79ef5bc110c3c11589a0115b0f0d911ad`

```diff
--- issue-42-live-before
+++ issue-42-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-SOUND-RUNTIME-SFX-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01647` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01647.md)
 - [`WBS-001-01652` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01652.md)
@@ -18,7 +18,7 @@
␠
 **仮ID:** `MIG-SOUND-RUNTIME-SFX-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01647`, `WBS-001-01652`, `WBS-001-01653`, `WBS-001-01654`, `WBS-001-01655`, `WBS-001-01656`, `WBS-001-01657`, `WBS-001-01658`<br>
```

### Issue #43 — ゲーム全体の最終テスト計画・受入マトリクスを作成する

- before SHA-256: `fd756a6b9c67fe9d9f00143dd41de52e55a6eb8a08bca1552a4e92cb1b4a4261`
- after SHA-256: `f2488799ef87f80cd957eacf7bcf094f7dcd77beeac0f2233b949ff8b21b25bd`

```diff
--- issue-43-live-before
+++ issue-43-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-RELEASE-TEST-PLAN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01660` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01660.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-RELEASE-TEST-PLAN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codexが既存仕様/実装/テストから計画案を作成し、テスト範囲はユーザーが承認。GitHub assigneeは未設定。<br>
 **旧WBS ID:** `WBS-001-01660`<br>
@@ -88,3 +88,7 @@
 - 関連する移行管理Issue（親子・blocker関係ではない）: [1 — WBSによる進捗管理をGitHub Issuesへ移行する](https://github.com/ak-sekine/pocket-sweeper/issues/1), [3 — GitHub Issuesへの移行設計と実施計画の策定（Issue #1）](https://github.com/ak-sekine/pocket-sweeper/issues/3).
␠
 この関係一覧は登録時点の実番号を示す。本文中の`MIG-…`識別子は対応表との安定照合用に保持する。
+
+### 正式ROM向けtest plan追記案（2026-12-02）
+
+テスト計画では対象環境、必要な自動test、SameBoy等でHumanが確認する範囲、実機確認範囲、必要証跡を整理します。実機確認を必須にするかはユーザー判断として残します。Web開発版固有の確認とROMの受入条件を分けます。
```

### Issue #44 — ゲーム本体の最終検証を実施して受入結果を記録する

- before SHA-256: `77f527da9bb5540a5b67879f192b9e1dc8b2bafee4a959a508621d2fa68e8a56`
- after SHA-256: `1ffd652f52689a8c3313ac0af3e93b4453d1c847e58db65ba91043228fc95052`

```diff
--- issue-44-live-before
+++ issue-44-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-RELEASE-TEST-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01660` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01660.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-RELEASE-TEST-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codex（範囲要判断）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01660`<br>
@@ -97,3 +97,7 @@
 - 関連する移行管理Issue（親子・blocker関係ではない）: [1 — WBSによる進捗管理をGitHub Issuesへ移行する](https://github.com/ak-sekine/pocket-sweeper/issues/1), [3 — GitHub Issuesへの移行設計と実施計画の策定（Issue #1）](https://github.com/ak-sekine/pocket-sweeper/issues/3).
␠
 この関係一覧は登録時点の実番号を示す。本文中の`MIG-…`識別子は対応表との安定照合用に保持する。
+
+### 正式ROM受入追記案（2026-12-02）
+
+受入対象commit SHAと生成ROM SHA-256を固定し、承認済みtest planに基づいて検証します。Web版動作確認は必要なROM検証・Human確認・実機確認を無条件には代替しません。GitHub Releaseの作成・公開は別途明示承認後に行います。
```

### Issue #45 — 実機検証用フラッシュカートの有無と方針を判断する

- before SHA-256: `a4218eeb636787b0a16acde2ae371106c01ac195f4eb4fd471b0a0a3727ae938`
- after SHA-256: `ab330e5f9b37b7dcca5e7af4db78c8709d3cfe52be1819d323b806a94866bbfa`

```diff
--- issue-45-live-before
+++ issue-45-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-RELEASE-FLASHCART-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01661` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01661.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-RELEASE-FLASHCART-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01661`<br>
@@ -87,3 +87,7 @@
 - 関連する移行管理Issue（親子・blocker関係ではない）: [1 — WBSによる進捗管理をGitHub Issuesへ移行する](https://github.com/ak-sekine/pocket-sweeper/issues/1), [3 — GitHub Issuesへの移行設計と実施計画の策定（Issue #1）](https://github.com/ak-sekine/pocket-sweeper/issues/3).
␠
 この関係一覧は登録時点の実番号を示す。本文中の`MIG-…`識別子は対応表との安定照合用に保持する。
+
+### 正式ROM向け実機判断（2026-12-02変更案）
+
+正式ROM検証に必要な機材の有無と実施範囲をHumanが判断します。実機必須・新規購入を自動前提にせず、ユーザーが選択した検証範囲、機材、対象ROM SHA、結果を記録します。
```

### Issue #46 — README最終版をゲーム全体の受入後に整備する

- before SHA-256: `c87a42257217d77193bd977eb3907cde1225c644f56458680615e35f607b3e1a`
- after SHA-256: `a3baee149501d913632f25d87e9ea56303937c890cd543a68590c901cc456e7c`

```diff
--- issue-46-live-before
+++ issue-46-proposed-after
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-RELEASE-README-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**切替後の進捗運用案:** Issue #7の切替成立記録と進捗更新再開日時の両方が確定した時点から、このIssueで進捗を管理し、GitHub Issuesを唯一の進捗正本とします。それまではWBS正本とfreezeを維持し、開発・研究Issueの進捗更新を停止します。Phase Bの逐次更新中または部分成功中に再開しません。成立記録は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01662` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01662.md)
 - [`WBS-001-01664` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01664.md)
@@ -12,7 +12,7 @@
␠
 **仮ID:** `MIG-RELEASE-README-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `documentation`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01662`, `WBS-001-01664`<br>
@@ -93,3 +93,7 @@
 - 関連する移行管理Issue（親子・blocker関係ではない）: [1 — WBSによる進捗管理をGitHub Issuesへ移行する](https://github.com/ak-sekine/pocket-sweeper/issues/1), [3 — GitHub Issuesへの移行設計と実施計画の策定（Issue #1）](https://github.com/ak-sekine/pocket-sweeper/issues/3).
␠
 この関係一覧は登録時点の実番号を示す。本文中の`MIG-…`識別子は対応表との安定照合用に保持する。
+
+### READMEの配布区分（2026-12-02変更案）
+
+最終READMEでは、Web開発版（GitHub Pagesを予定）と正式Game Boy ROM（GitHub Releasesを基本案）の公開先・更新方法・動作環境・既知制限を区別します。Web版は開発版であり、正式ROMリリースを意味しません。Web公開が未実施なら公開済みと記載しません。既存のゲーム全体README受入範囲は維持します。
```


# Phase B1 Issue本文変更案 v3（2026-12-02、最新）
対象はIssue #4と#9〜#46の39件。before本文は[reports/wbs-github-issues-cutover-snapshot-main-policy-review.json](wbs-github-issues-cutover-snapshot-main-policy-review.json)のsnapshotから取得し、B1開始時のGitHub API本文とhash一致を確認した。v1/v2は当時の候補履歴として保持する。v3では適用条件、Issue #4のWeb開発版、Issue #14/#43/#44/#45/#46の正式ROM方針を整理した。チェック状態、WBS ID、安定移行ID、過去SHA固定リンク、担当・Human条件、受入条件、親子・依存関係は変更していない。詳細なbefore/after本文・hash・変更理由は[`wbs-github-issues-cutover-issue-body-proposals-v3.json`](wbs-github-issues-cutover-issue-body-proposals-v3.json)とhash一覧を参照する。

## Issue #4 — [Web] 固定ROM同梱のGBエミュレータWebアプリをGitHub Pagesへ自動公開する

安定移行ID: `該当なし（Issue #4）`␠␠
本文SHA-256 before: `5e576154fe22acea4388790e45fafa26ba07caeb2f08e1572862df843a970a34`␠␠
本文SHA-256 after: `1f9bafe2d485453af3fe2b94afe8eb393957d58d1af26beefb135245e7ba41f7`␠␠
変更理由: Issue #4の配布運用要件を現行方針として整理し、未実装・Pages無効の状態を明示する。

```diff
--- issue-4-before
+++ issue-4-v3
@@ -8,7 +8,7 @@
␠
 - `Makefile` により `make` で `build/pocket-sweeper.gb` を生成する。
 - `docs/system-design.md` では `build/` と `obj/` をGit管理対象外の生成物として扱う。
-- `AGENTS.md` に従って作業し、既存のROMビルド・仕様・WBS運用を壊さない。
+- `AGENTS.md` に従って作業し、ROM buildと詳細仕様を保持する。Issue #7の成立記録と実際の進捗更新再開日時が記録されるまではWBSを進捗正本としてfreezeを維持し、切替後はWBSを同じpathの固定履歴として保全して進捗をGitHub Issuesで管理する。
 - Web版でもネイティブGB版と同一ROMを実行し、ゲームロジックをWeb用に重複実装しない。
␠
 参考:
@@ -73,4 +73,16 @@
 - PWA化・オフラインキャッシュ・ホーム画面追加
 - セーブデータ同期、クラウド保存、オンライン通信
␠
-これらは必要になった時点で別Issueとして検討する。+これらは必要になった時点で別Issueとして検討する。
+
+## Web開発版の位置付けと配信要件
+
+Web版はGitHub Pagesで配信する開発版・動作確認環境です。正式リリース版はGame Boy ROMであり、Web版の完成・受入を正式ROMリリースの必須条件にしません。Web版とROM版は同一ゲームソースから生成した同一ROMを使用し、Web固有の問題とゲーム本体の問題を分けて記録します。
+
+- 対象変更を含む`main`の検証成功後に、必須test、ROM build、Web固有test、公開artifact検証がすべて成功した成果物を自動公開します。失敗時は直前の正常公開を維持します。
+- 検証したROMと実際に配信するROMは同じartifactとし、source commit SHA、artifact digest、ROM SHA-256を照合します。deploy直前にmainの実SHAを確認し、古いWorkflow runが新しい公開版を上書きしない制御を設け、公開後もSHA/hashを検証します。
+- 160×144のGB表示領域外に`Development Build`または「開発版」、完全なsource commit SHA、build UTC日時、ROM識別情報を表示します。ROM SHA-256はartifact metadataまたはsidecarから追跡可能にします。
+- binjgbとCartoucheの比較、固定ROM自動起動、任意ROM選択・upload UIなし、iPhone Safariのtouch操作、PC keyboard、160×144表示比率、音声、license表示、生成ROMをsource Git履歴へ追加しないこと、自動検証とHuman確認を維持します。
+- 通信対戦、PWA、save同期等は追加しません。
+
+**公開状況（2026-12-02時点）:** GitHub Pagesは無効で、Web版の実装・公開は未完了です。公開後はこの状態記述を実績に合わせて更新します。

```

## Issue #9 — 初回開封3×3安全領域を実装・検証する

安定移行ID: `MIG-GAME-BOARD-001`␠␠
本文SHA-256 before: `a00309381f6f1dea0f149bc492a217fb98ae23b437b097b0ae365a3681dc9176`␠␠
本文SHA-256 after: `ed387b5fa498acc0b3769aaa7d863939141b381f22a7da0209b2145ee620a71c`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-9-before
+++ issue-9-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-GAME-BOARD-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01027` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01027.md)
 - [`WBS-001-01029` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01029.md)
@@ -24,7 +24,7 @@
␠
 **仮ID:** `MIG-GAME-BOARD-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01027`, `WBS-001-01029`, `WBS-001-01031`, `WBS-001-01032`, `WBS-001-01033`, `WBS-001-01034`, `WBS-001-01035`, `WBS-001-01036`, `WBS-001-01037`, `WBS-001-01038`, `WBS-001-01039`, `WBS-001-01040`, `WBS-001-01041`, `WBS-001-01042`<br>

```

## Issue #10 — 入力リピート・SELECTの役割・未確定UI表示を整理する

安定移行ID: `MIG-UI-001`␠␠
本文SHA-256 before: `9fdb38f93a28c5ef112ba1c631345934489db563dfeffdca59af395585628130`␠␠
本文SHA-256 after: `50e9340d15ce11b11f353a3cd2827490b48805f6dc24273cd2be111e3560fb81`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-10-before
+++ issue-10-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-UI-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01054` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01054.md)
 - [`WBS-001-01073` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01073.md)
@@ -14,7 +14,7 @@
␠
 **仮ID:** `MIG-UI-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codex（仕様判断項目あり）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01054`, `WBS-001-01073`, `WBS-001-01104`, `WBS-001-01140`<br>

```

## Issue #11 — 固定パズルモードを完了する

安定移行ID: `MIG-PUZZLE-001`␠␠
本文SHA-256 before: `89eeb943f435c9306ad4d5e5670ad11baecc67fb6bed0db50141fffe5b10a8ca`␠␠
本文SHA-256 after: `aa5a2c8d43ffd5f5e7e7b06f9d8236c9fe74312d949b68a774fd642bed24ad2a`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-11-before
+++ issue-11-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01141` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01141.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-PUZZLE-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01141`<br>

```

## Issue #12 — ゲームサウンドを完成する

安定移行ID: `MIG-SOUND-001`␠␠
本文SHA-256 before: `f72cb558042098c85aad5ccddcd2cbb6b9d75226c00371c2cbe62c2fba348e8e`␠␠
本文SHA-256 after: `cbde4de9c67f7fec13a6b7bdb47878b3363ea587505ab04a4f15bdf01db539f5`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-12-before
+++ issue-12-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-SOUND-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01205` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01205.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-SOUND-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01205`<br>

```

## Issue #13 — PD曲のGame Boy自動編曲方式を段階的に検証する

安定移行ID: `MIG-MUSIC-RESEARCH-001`␠␠
本文SHA-256 before: `6ac8511c7c8d3ba9a7eaab84f92de321bc6aedd72a02c32214f51c76b6ccceb4`␠␠
本文SHA-256 after: `148516802106279c9080ceffc1e4ca598369e3663db41a7b08d89cb417fe1b48`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-13-before
+++ issue-13-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-RESEARCH-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01684` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01684.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-RESEARCH-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01684`<br>

```

## Issue #14 — ゲームの最終検証・公開準備を完了する

安定移行ID: `MIG-RELEASE-001`␠␠
本文SHA-256 before: `79bc44560fb1d38e3277e570d83c702cd00be4c5eb6d2e8cd952d5b4fb707662`␠␠
本文SHA-256 after: `c94e88e8b89103823a151427f7b27bcaf97c91bc46db021e42d239b16571d8d3`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。 正式ROMの受入、test plan、実機判断、READMEの役割を現在の配布方針に合わせて明文化するが、受入範囲・Human条件・チェック状態・関係は変更しない。

```diff
--- issue-14-before
+++ issue-14-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-RELEASE-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01659` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01659.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-RELEASE-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01659`<br>
@@ -97,3 +97,7 @@
 - 関連する移行管理Issue（親子・blocker関係ではない）: [1 — WBSによる進捗管理をGitHub Issuesへ移行する](https://github.com/ak-sekine/pocket-sweeper/issues/1), [3 — GitHub Issuesへの移行設計と実施計画の策定（Issue #1）](https://github.com/ak-sekine/pocket-sweeper/issues/3).
␠
 この関係一覧は登録時点の実番号を示す。本文中の`MIG-…`識別子は対応表との安定照合用に保持する。
+
+### 正式ROMリリース範囲
+
+本Issueでは正式Game Boy ROMリリースの対象機能、受入条件、必要成果物、ユーザー判断を管理します。対象機能と受入範囲は未確定事項を推測せず、Issue上で判断を記録します。Web開発版の完成・受入や独立音楽研究を、ユーザーが明示的に選択しない限り正式ROMの必須gateにしません。GitHub ReleasesでのROM配布、tag、asset公開は独立した作業単位として管理し、mainへのpushと区別します。

```

## Issue #15 — 固定パズルモード全体の受入検証を管理する

安定移行ID: `MIG-PUZZLE-VERIFY-001`␠␠
本文SHA-256 before: `9063343002b7955381dba11e0f025465c5ebcbd5cea2e75f96046c3c8319f241`␠␠
本文SHA-256 after: `cf5f5cb2b8284f77a12845cf6d9589b6d77b7304136d80a94c4eac123070eaf8`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-15-before
+++ issue-15-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-VERIFY-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01197` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01197.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-PUZZLE-VERIFY-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01197`<br>

```

## Issue #16 — 初版BGMの制作・統合を完了する

安定移行ID: `MIG-BGM-001`␠␠
本文SHA-256 before: `76db7a9b8bb995647074081f949b60ea8a7801c40757fce275f5600e9ebcacbe`␠␠
本文SHA-256 after: `cac43f005e62b2ad72b97e89e29e100b7ac4440f78e2c76c2cf42178f7091ca1`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-16-before
+++ issue-16-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-BGM-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01441` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01441.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-BGM-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01441`<br>

```

## Issue #17 — NormalizedScoreからArrangementPlanを説明可能に検証する

安定移行ID: `MIG-MUSIC-ARRANGEMENT-001`␠␠
本文SHA-256 before: `6b78231261a97703c595ba6b718c911f4d46aac4a89dfe9ca5b56951474ad548`␠␠
本文SHA-256 after: `191dc09bdc2cd59a265b1c6fa2cd5d9004e7fb16423291fd3224c27dfd456dca`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-17-before
+++ issue-17-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-ARRANGEMENT-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01734` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01734.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-ARRANGEMENT-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01734`<br>

```

## Issue #18 — full-song ROMのsong data配置を解決する

安定移行ID: `MIG-MUSIC-ROM-LAYOUT-001`␠␠
本文SHA-256 before: `27a0d801a1c221cb2945619553bf0b46173a914f2451031018caf9af87446287`␠␠
本文SHA-256 after: `c91a8c958e790607ec216a03983ccb3b83b71d65ee47c462a9e1b3b185f84424`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-18-before
+++ issue-18-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-ROM-LAYOUT-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01754` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01754.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-ROM-LAYOUT-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01754`<br>

```

## Issue #19 — BGM/SFXのゲーム内再生を完了する

安定移行ID: `MIG-SOUND-RUNTIME-001`␠␠
本文SHA-256 before: `8b175ead23d2936ada90afb11993b765590821fc0481311f525f642c8a24599f`␠␠
本文SHA-256 after: `bed1dde605c9b32e795881733a903385f906e4c131ff531f83bf998c8e430ec7`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-19-before
+++ issue-19-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-SOUND-RUNTIME-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01624` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01624.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-SOUND-RUNTIME-001`<br>
 **Issue種類:** 親Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01624`<br>

```

## Issue #20 — 固定パズルのモード・画面遷移仕様を決める

安定移行ID: `MIG-PUZZLE-MODE-SPEC-001`␠␠
本文SHA-256 before: `afd8d9b0f6e3af860fa171fe5733fb4c4454b5167f0a22b3a8d40accd9aaa294`␠␠
本文SHA-256 after: `c9549487f51529584989e9feb9152aa0d25fda9c9095b887363d3f6b68939341`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-20-before
+++ issue-20-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-MODE-SPEC-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01142` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01142.md)
 - [`WBS-001-01143` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01143.md)
@@ -19,7 +19,7 @@
␠
 **仮ID:** `MIG-PUZZLE-MODE-SPEC-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codex（製品判断待ちを含む）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01142`, `WBS-001-01143`, `WBS-001-01144`, `WBS-001-01145`, `WBS-001-01146`, `WBS-001-01147`, `WBS-001-01148`, `WBS-001-01149`, `WBS-001-01150`<br>

```

## Issue #21 — 固定パズル問題データとROM形式を決める

安定移行ID: `MIG-PUZZLE-DATA-SPEC-001`␠␠
本文SHA-256 before: `7a6b6547b8a1c113f5fbbf0937ff09e7ec8e8a58aa0a935e1e0929fbf2fcb75c`␠␠
本文SHA-256 after: `f064d5f901c7d8d76f57459e754f35907fd1a582182c2562663b4f7015192c8c`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-21-before
+++ issue-21-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-DATA-SPEC-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01151` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01151.md)
 - [`WBS-001-01152` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01152.md)
@@ -17,7 +17,7 @@
␠
 **仮ID:** `MIG-PUZZLE-DATA-SPEC-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codex（形式判断待ちあり）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01151`, `WBS-001-01152`, `WBS-001-01153`, `WBS-001-01154`, `WBS-001-01155`, `WBS-001-01156`, `WBS-001-01157`<br>

```

## Issue #22 — 固定パズルデータ生成・検証ツールを作成する

安定移行ID: `MIG-PUZZLE-GEN-001`␠␠
本文SHA-256 before: `c09f207d9f328504fc39ebf32ff857cfc41300f12de8de919aa1867859c36571`␠␠
本文SHA-256 after: `8eb53cac0b9c1bddb30afeaeafa86e7f2f8aa0c31143405eca6f60a315f03f07`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-22-before
+++ issue-22-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-GEN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01158` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01158.md)
 - [`WBS-001-01159` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01159.md)
@@ -26,7 +26,7 @@
␠
 **仮ID:** `MIG-PUZZLE-GEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01158`, `WBS-001-01159`, `WBS-001-01160`, `WBS-001-01161`, `WBS-001-01162`, `WBS-001-01163`, `WBS-001-01164`, `WBS-001-01165`, `WBS-001-01166`, `WBS-001-01167`, `WBS-001-01168`, `WBS-001-01169`, `WBS-001-01170`, `WBS-001-01171`, `WBS-001-01172`, `WBS-001-01173`<br>

```

## Issue #23 — 承認済み固定パズル問題を制作・検証する

安定移行ID: `MIG-PUZZLE-CONTENT-001`␠␠
本文SHA-256 before: `a16afc14ab28c0f09173ca76af849864f19b9a5a1bfd4b1da2b3b5ed1c328ad6`␠␠
本文SHA-256 after: `3f2888b4e93abea76f4fb29d00318b6da5f789a41b23267a938b2a1d524ffebb`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-23-before
+++ issue-23-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-CONTENT-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01174` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01174.md)
 - [`WBS-001-01175` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01175.md)
@@ -20,7 +20,7 @@
␠
 **仮ID:** `MIG-PUZZLE-CONTENT-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex（収録方針の判断あり）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01174`, `WBS-001-01175`, `WBS-001-01176`, `WBS-001-01177`, `WBS-001-01178`, `WBS-001-01179`, `WBS-001-01180`, `WBS-001-01181`, `WBS-001-01182`, `WBS-001-01183`<br>

```

## Issue #24 — 固定パズルのゲームフローを実装する

安定移行ID: `MIG-PUZZLE-RUNTIME-001`␠␠
本文SHA-256 before: `267dfa9a238e7e5d5d8f5f4f5d43efb0c058b179ed792e0ea2f9cbfda6e8598d`␠␠
本文SHA-256 after: `bc594379448c185ad8f3db808a967463f97bad9fef7b66acb2cc39d86275d6ea`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-24-before
+++ issue-24-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-RUNTIME-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01184` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01184.md)
 - [`WBS-001-01185` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01185.md)
@@ -23,7 +23,7 @@
␠
 **仮ID:** `MIG-PUZZLE-RUNTIME-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01184`, `WBS-001-01185`, `WBS-001-01186`, `WBS-001-01187`, `WBS-001-01188`, `WBS-001-01189`, `WBS-001-01190`, `WBS-001-01191`, `WBS-001-01192`, `WBS-001-01193`, `WBS-001-01194`, `WBS-001-01195`, `WBS-001-01196`<br>

```

## Issue #25 — 固定パズルの自動・機械検証を行う

安定移行ID: `MIG-PUZZLE-VERIFY-CODEX-001`␠␠
本文SHA-256 before: `07af49f2f1b5a26fe75e3ec3324d5dc56730924439fa998883bf9b10929afff6`␠␠
本文SHA-256 after: `fd374b373b42bc6395103f0bff8769b2ec9724944dc755b31286650236f45ad2`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-25-before
+++ issue-25-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-VERIFY-CODEX-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01198` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01198.md)
 - [`WBS-001-01199` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01199.md)
@@ -15,7 +15,7 @@
␠
 **仮ID:** `MIG-PUZZLE-VERIFY-CODEX-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01198`, `WBS-001-01199`, `WBS-001-01200`, `WBS-001-01201`, `WBS-001-01202`<br>

```

## Issue #26 — SameBoy・必要時の実機で固定パズルを確認する

安定移行ID: `MIG-PUZZLE-VERIFY-HUMAN-001`␠␠
本文SHA-256 before: `01a02a9bd4cd21ea861615e5cddc2e81a5a5b4a6a2fb6f07f91deeb1be5dd4cf`␠␠
本文SHA-256 after: `045427a4e6abea9639876c9652845a6720b537921a91fb6cf38ab520f2e7979f`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-26-before
+++ issue-26-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-PUZZLE-VERIFY-HUMAN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01203` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01203.md)
 - [`WBS-001-01204` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01204.md)
@@ -12,7 +12,7 @@
␠
 **仮ID:** `MIG-PUZZLE-VERIFY-HUMAN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01203`, `WBS-001-01204`<br>

```

## Issue #27 — 人が作る初版BGM資産の機械的な追跡・入力確認を整える

安定移行ID: `MIG-BGM-CODEX-SUPPORT-001`␠␠
本文SHA-256 before: `a7e2a4b0a9dce00e2d0ba7f63050ec69b658292643bf80e93e4ce03a2471893d`␠␠
本文SHA-256 after: `38675016b7b0dd2b59d5bdd41ca6675035da658bb219e7769532a45838d94409`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-27-before
+++ issue-27-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-BGM-CODEX-SUPPORT-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01608` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01608.md)
 - [`WBS-001-01609` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01609.md)
@@ -13,7 +13,7 @@
␠
 **仮ID:** `MIG-BGM-CODEX-SUPPORT-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01608`, `WBS-001-01609`, `WBS-001-01610`<br>

```

## Issue #28 — 初版3曲をhUGETrackerで作曲・確定する

安定移行ID: `MIG-BGM-HUMAN-CREATE-001`␠␠
本文SHA-256 before: `a9b3be7e058bc03f6ea5200ecc9f76c214ae98277837cb28306e23629e1125b6`␠␠
本文SHA-256 after: `c458053cfac7a12e4ca3d048c8bbccdd98607f684d443a1a1f17bc41882651c5`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-28-before
+++ issue-28-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-BGM-HUMAN-CREATE-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01608` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01608.md)
 - [`WBS-001-01609` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01609.md)
@@ -13,7 +13,7 @@
␠
 **仮ID:** `MIG-BGM-HUMAN-CREATE-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01608`, `WBS-001-01609`, `WBS-001-01610`<br>

```

## Issue #29 — 初版3曲の音色・音量・チャンネル構成を人が比較する

安定移行ID: `MIG-BGM-HUMAN-REVIEW-001`␠␠
本文SHA-256 before: `f7f0084c4b87ccf247fb4ae98e5a0180972e62352aa0c28a6fec306e34c8fe7e`␠␠
本文SHA-256 after: `6999ed9f4a6f6dad8458918cd15db952b6b0d77b889840351e836bab0151c742`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-29-before
+++ issue-29-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-BGM-HUMAN-REVIEW-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01611` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01611.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-BGM-HUMAN-REVIEW-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01611`<br>

```

## Issue #30 — 初版BGMの曲データを変換・配置してROMへ組み込む

安定移行ID: `MIG-BGM-CODEX-INTEGRATE-001`␠␠
本文SHA-256 before: `514bdeae4aa57d67266fe0282dc2561da864f363a06b91c6a8a03d89d3c7f5f7`␠␠
本文SHA-256 after: `6c0d21735ff9c0e55ec1c14980c745cd04a6f07c47f5ac2fe693f701acbe90f4`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-30-before
+++ issue-30-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-BGM-CODEX-INTEGRATE-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01612` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01612.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-BGM-CODEX-INTEGRATE-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01612`<br>

```

## Issue #31 — 統合・再生処理済み初版BGMをSameBoyで最終確認する

安定移行ID: `MIG-BGM-HUMAN-LISTEN-001`␠␠
本文SHA-256 before: `a2769e379f155435c7752e4de0d0c9f1d154c7d8b8b97166fb44bda4276d402a`␠␠
本文SHA-256 after: `163b7174b9ebf7acfb3fc025ed298e05cc85a24f270ee2c4b110f353ccb3cefe`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-31-before
+++ issue-31-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-BGM-HUMAN-LISTEN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01612` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01612.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-BGM-HUMAN-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01612`<br>

```

## Issue #32 — 新ArrangementPlan ROMを人がSameBoyで試聴する

安定移行ID: `MIG-MUSIC-ARRANGEMENT-LISTEN-001`␠␠
本文SHA-256 before: `13fd48e1626a78ddf9cf77b837f1cb9fd4b1945852ea7a82bd97f0c2103cc623`␠␠
本文SHA-256 after: `42698bfb4f83861b18f5f1d2dc0884e8a7f75922fa8a41b1f8d19e586e31706e`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-32-before
+++ issue-32-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-ARRANGEMENT-LISTEN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01740` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01740.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-ARRANGEMENT-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01740`<br>

```

## Issue #33 — Structure-aware ArrangementPlan ROMを人がSameBoyで試聴する

安定移行ID: `MIG-MUSIC-STRUCTURE-LISTEN-001`␠␠
本文SHA-256 before: `ee29e36db5096e33ea98e1303e6e56b43f977e67160459521a19b76945ec0398`␠␠
本文SHA-256 after: `64cc99dfe5d1aa1dbeba09c6e110e03ecbf89f640ad35529238a36e3db4327bb`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-33-before
+++ issue-33-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-STRUCTURE-LISTEN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01746` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01746.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-STRUCTURE-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01746`<br>

```

## Issue #34 — full-song JSONからUGE・ASM・ROMまでを機械検証する

安定移行ID: `MIG-MUSIC-FULLSONG-E2E-001`␠␠
本文SHA-256 before: `c132947c28b3e20c8a49def183d59f348b288413e379ecc85aee7ee5c1fc63fc`␠␠
本文SHA-256 after: `11bee3f97aeb9dd1e20f5ddbbe1fc89531468833eb5cdae843619537ebd3276e`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-34-before
+++ issue-34-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-FULLSONG-E2E-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01752` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01752.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-FULLSONG-E2E-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01752`<br>

```

## Issue #35 — full-song ROMを人がSameBoyで試聴する

安定移行ID: `MIG-MUSIC-FULLSONG-LISTEN-001`␠␠
本文SHA-256 before: `0458dd8af8134dc0c6b483e91a1c227535603d15970927d1f01812c6da5ed5ae`␠␠
本文SHA-256 after: `76983f49ec54d9eff4b2e8e55cd8ab42d9ec41d3cc2a468563cfe4e4c02cfedf`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-35-before
+++ issue-35-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-FULLSONG-LISTEN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01753` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01753.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-FULLSONG-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01753`<br>

```

## Issue #36 — full-song song dataの配置を実装・機械検証する

安定移行ID: `MIG-MUSIC-ROM-LAYOUT-CODEX-001`␠␠
本文SHA-256 before: `c546fbd66046cb025d2bfdd19ce64bc30681889b0812d1b127653d9f3638207a`␠␠
本文SHA-256 after: `98da01e812cefb1c59e9d754c5701d7075a0c62b3f70a2ea5dc34b2d0b00b8fe`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-36-before
+++ issue-36-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-ROM-LAYOUT-CODEX-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01757` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01757.md)
 - [`WBS-001-01758` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01758.md)
@@ -13,7 +13,7 @@
␠
 **仮ID:** `MIG-MUSIC-ROM-LAYOUT-CODEX-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01757`, `WBS-001-01758`, `WBS-001-01759`<br>

```

## Issue #37 — full-song layout ROMを人がSameBoyで試聴する

安定移行ID: `MIG-MUSIC-ROM-LAYOUT-LISTEN-001`␠␠
本文SHA-256 before: `7c29121ee01c78c503414e12042fece057908da8506e5455e04cce1e217e42b6`␠␠
本文SHA-256 after: `68ff406d02e5d9fbfeef8865d31cf7f9997b9c810710f656591edf5e91465313`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-37-before
+++ issue-37-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-ROM-LAYOUT-LISTEN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01760` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01760.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-MUSIC-ROM-LAYOUT-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01760`<br>

```

## Issue #38 — tempo修正版抜粋ROMを人が再試聴する

安定移行ID: `MIG-MUSIC-TEMPO-RETEST-001`␠␠
本文SHA-256 before: `7dc226a7ac113928a0294754e4855e66a2f52a4560a559170db316b2246b19cf`␠␠
本文SHA-256 after: `83267038a8989b1257ccb0f957f926ec53ce9052edc5f42eb3f4ebcf9b037766`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-38-before
+++ issue-38-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-TEMPO-RETEST-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01764` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01764.md)
 - [`WBS-001-01768` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01768.md)
@@ -12,7 +12,7 @@
␠
 **仮ID:** `MIG-MUSIC-TEMPO-RETEST-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01764`, `WBS-001-01768`<br>

```

## Issue #39 — 承認済み16秒Maple Leaf Rag単旋律ROMを人が試聴する

安定移行ID: `MIG-MUSIC-16SEC-LISTEN-001`␠␠
本文SHA-256 before: `08c422d18dd19fc00aacc86088609c68698e4ec6e54b25fe3b04700ce1ddc06d`␠␠
本文SHA-256 after: `11e8bdccbb6f92359bca01b11503a1f2468ea42cfbd55eb6dfe8b4cc0f94c47b`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-39-before
+++ issue-39-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-MUSIC-16SEC-LISTEN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01769` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01769.md)
 - [`WBS-001-01771` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01771.md)
@@ -12,7 +12,7 @@
␠
 **仮ID:** `MIG-MUSIC-16SEC-LISTEN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01769`, `WBS-001-01771`<br>

```

## Issue #40 — 初版ゲーム効果音のJSON資産を作成する

安定移行ID: `MIG-SFX-001`␠␠
本文SHA-256 before: `c78c44f30aecc40199f54a5615bce0f1a47a186b8209965385b69f0168525bac`␠␠
本文SHA-256 after: `86c9e2f47d4889be8437b22fe749740cf9a25e6544735c910dd526d187a29a01`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-40-before
+++ issue-40-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-SFX-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01613` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01613.md)
 - [`WBS-001-01616` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01616.md)
@@ -19,7 +19,7 @@
␠
 **仮ID:** `MIG-SFX-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01613`, `WBS-001-01616`, `WBS-001-01617`, `WBS-001-01618`, `WBS-001-01619`, `WBS-001-01620`, `WBS-001-01621`, `WBS-001-01622`, `WBS-001-01623`<br>

```

## Issue #41 — タイトル・プレイ・クリア時のBGMを再生する

安定移行ID: `MIG-SOUND-RUNTIME-BGM-001`␠␠
本文SHA-256 before: `512d56fad80d169906c61dc8ff4fe206b636f0a62b4686826b6f8f452dca9d9b`␠␠
本文SHA-256 after: `e7dcfea7758d1cac4a2f10e3ddd1d67225a37d9e3e7840c6deea89eb0f6bb7fd`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-41-before
+++ issue-41-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-SOUND-RUNTIME-BGM-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01643` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01643.md)
 - [`WBS-001-01648` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01648.md)
@@ -14,7 +14,7 @@
␠
 **仮ID:** `MIG-SOUND-RUNTIME-BGM-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01643`, `WBS-001-01648`, `WBS-001-01649`, `WBS-001-01650`<br>

```

## Issue #42 — ゲーム操作イベントへ決定/キャンセル/マス/SFXを接続する

安定移行ID: `MIG-SOUND-RUNTIME-SFX-001`␠␠
本文SHA-256 before: `3d7cd1f1764282ae5463f810fe3fb1c005c5544f729ad7fe9c9cb04f23d7eb99`␠␠
本文SHA-256 after: `7b6568664b990fafe890335ee165d3cb7413126c635d7236b2596242b68c01e7`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。

```diff
--- issue-42-before
+++ issue-42-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-SOUND-RUNTIME-SFX-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01647` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01647.md)
 - [`WBS-001-01652` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01652.md)
@@ -18,7 +18,7 @@
␠
 **仮ID:** `MIG-SOUND-RUNTIME-SFX-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `enhancement`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01647`, `WBS-001-01652`, `WBS-001-01653`, `WBS-001-01654`, `WBS-001-01655`, `WBS-001-01656`, `WBS-001-01657`, `WBS-001-01658`<br>

```

## Issue #43 — ゲーム全体の最終テスト計画・受入マトリクスを作成する

安定移行ID: `MIG-RELEASE-TEST-PLAN-001`␠␠
本文SHA-256 before: `fd756a6b9c67fe9d9f00143dd41de52e55a6eb8a08bca1552a4e92cb1b4a4261`␠␠
本文SHA-256 after: `ff187afff026e52d75d7ea5de02bab9661935d42718884758fab1a5c5f96ee8e`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。 正式ROMの受入、test plan、実機判断、READMEの役割を現在の配布方針に合わせて明文化するが、受入範囲・Human条件・チェック状態・関係は変更しない。

```diff
--- issue-43-before
+++ issue-43-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-RELEASE-TEST-PLAN-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01660` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01660.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-RELEASE-TEST-PLAN-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codexが既存仕様/実装/テストから計画案を作成し、テスト範囲はユーザーが承認。GitHub assigneeは未設定。<br>
 **旧WBS ID:** `WBS-001-01660`<br>
@@ -88,3 +88,7 @@
 - 関連する移行管理Issue（親子・blocker関係ではない）: [1 — WBSによる進捗管理をGitHub Issuesへ移行する](https://github.com/ak-sekine/pocket-sweeper/issues/1), [3 — GitHub Issuesへの移行設計と実施計画の策定（Issue #1）](https://github.com/ak-sekine/pocket-sweeper/issues/3).
␠
 この関係一覧は登録時点の実番号を示す。本文中の`MIG-…`識別子は対応表との安定照合用に保持する。
+
+### 正式ROM向けtest plan
+
+テスト計画では正式ROMの対象環境、必要な自動test、SameBoy等でHumanが確認する範囲、実機確認範囲、必要な証跡を整理します。実施者、環境、対象commit/ROM SHA、手順、結果、未解決事項を記録します。実機確認を必須にするかはユーザー判断として残し、承認済みtest planに従います。Web開発版固有の確認とROMの受入条件を分けます。

```

## Issue #44 — ゲーム本体の最終検証を実施して受入結果を記録する

安定移行ID: `MIG-RELEASE-TEST-001`␠␠
本文SHA-256 before: `77f527da9bb5540a5b67879f192b9e1dc8b2bafee4a959a508621d2fa68e8a56`␠␠
本文SHA-256 after: `8894b3bc80c4aab24a30e8f656e7102765ca345a18e08be815e680a659c60235`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。 正式ROMの受入、test plan、実機判断、READMEの役割を現在の配布方針に合わせて明文化するが、受入範囲・Human条件・チェック状態・関係は変更しない。

```diff
--- issue-44-before
+++ issue-44-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-RELEASE-TEST-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01660` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01660.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-RELEASE-TEST-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Codex（範囲要判断）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01660`<br>
@@ -57,7 +57,7 @@
␠
 ### 自動検証条件
␠
-AGENTS.mdで定めたvalidator/generator、関連テスト、ROM buildおよびmatrixの機械testを実施し、exit statusとログを保存する。ツール未使用/実機未実施を成功扱いしない。
+正式ROM受入では承認済みtest matrixに従ってROM build、関連testと標準test、matrixで定めた機械testを実施し、exit statusとログを保存する。標準test suiteに含まれる既存test（WBS履歴監査関連testを含む）は除外しません。WBS validator/generatorは通常のIssue進捗更新の実施条件ではなく、必要な旧WBS履歴監査時に実行します。未実施の必須testやHuman/実機確認を成功扱いしません。
␠
 ### Human確認条件
␠
@@ -97,3 +97,7 @@
 - 関連する移行管理Issue（親子・blocker関係ではない）: [1 — WBSによる進捗管理をGitHub Issuesへ移行する](https://github.com/ak-sekine/pocket-sweeper/issues/1), [3 — GitHub Issuesへの移行設計と実施計画の策定（Issue #1）](https://github.com/ak-sekine/pocket-sweeper/issues/3).
␠
 この関係一覧は登録時点の実番号を示す。本文中の`MIG-…`識別子は対応表との安定照合用に保持する。
+
+### 正式ROM受入検証
+
+正式ROMの受入対象commit SHAと生成ROM SHA-256を固定し、承認済みtest planに基づき、必要な関連test・標準test・ROM build・matrixの機械検証を実施します。Web版動作確認は必要なROM検証・Human確認・実機確認を無条件には代替しません。GitHub Releaseの作成・公開は別途明示承認後に行います。旧WBS validator/generatorは必要に応じた履歴監査用です。

```

## Issue #45 — 実機検証用フラッシュカートの有無と方針を判断する

安定移行ID: `MIG-RELEASE-FLASHCART-001`␠␠
本文SHA-256 before: `a4218eeb636787b0a16acde2ae371106c01ac195f4eb4fd471b0a0a3727ae938`␠␠
本文SHA-256 after: `eab67ed6c16d2b7dfb98f1da3d84bc844cbed8fd619f80d46688faa9a5666a00`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。 正式ROMの受入、test plan、実機判断、READMEの役割を現在の配布方針に合わせて明文化するが、受入範囲・Human条件・チェック状態・関係は変更しない。

```diff
--- issue-45-before
+++ issue-45-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-RELEASE-FLASHCART-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01661` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01661.md)
␠
@@ -11,7 +11,7 @@
␠
 **仮ID:** `MIG-RELEASE-FLASHCART-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `question`（既存ラベル）<br>
 **担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01661`<br>
@@ -87,3 +87,7 @@
 - 関連する移行管理Issue（親子・blocker関係ではない）: [1 — WBSによる進捗管理をGitHub Issuesへ移行する](https://github.com/ak-sekine/pocket-sweeper/issues/1), [3 — GitHub Issuesへの移行設計と実施計画の策定（Issue #1）](https://github.com/ak-sekine/pocket-sweeper/issues/3).
␠
 この関係一覧は登録時点の実番号を示す。本文中の`MIG-…`識別子は対応表との安定照合用に保持する。
+
+### 正式ROM向け実機判断
+
+正式ROM検証に必要な機材の有無と実施範囲をHumanが判断します。実機確認の必須性や新規購入を自動前提にせず、承認済みtest planとユーザー判断に従って検証範囲、機材、対象ROM SHA、実施者、結果、証跡を記録します。

```

## Issue #46 — README最終版をゲーム全体の受入後に整備する

安定移行ID: `MIG-RELEASE-README-001`␠␠
本文SHA-256 before: `c87a42257217d77193bd977eb3907cde1225c644f56458680615e35f607b3e1a`␠␠
本文SHA-256 after: `0e88f3756a129a80bae9a9905a8b90f1bd785bbae592359a6c04015b8b703ab2`␠␠
変更理由: Issue本文の移行準備中表示を登録時履歴として残しつつ、Issue #7の成立記録と実際の進捗更新再開日時を条件とする正式運用規定へ整理し、最新仕様参照をmainに統一する。 正式ROMの受入、test plan、実機判断、READMEの役割を現在の配布方針に合わせて明文化するが、受入範囲・Human条件・チェック状態・関係は変更しない。

```diff
--- issue-46-before
+++ issue-46-v3
@@ -1,9 +1,9 @@
 **Migration tracking ID:** `MIG-RELEASE-README-001`␠␠
-**登録状態:** Open。WBSからの移行準備として登録。␠␠
-**Issue作業進捗の注意:** Issue #7による正本切替成立までは`wbs/tasks/*.md`が進捗管理の正本です。本Issueはゲーム開発進捗の更新に使用しないでください。␠␠
+**登録時点の状態:** Issue #6の登録時はOpenでした。これは登録時点の記録です。現在状態はGitHub上のIssue stateを確認してください。␠␠
+**進捗管理の適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から、GitHub Issuesを唯一の進捗管理正本とし、本Issueを進捗記録として使用します。それまではWBSを進捗正本とし、freezeを維持して、本Issueを含む開発・研究Issueの進捗更新を行いません。成立記録と再開時刻は[Issue #7の切替記録](https://github.com/ak-sekine/pocket-sweeper/issues/7)を参照してください。一件ずつの本文更新中または部分成功中に進捗更新を再開しません。␠␠
 **承認済みWBS source SHA:** `051282e0a28a69c07f7295579cbee37959c73506`␠␠
 **承認済み候補本文:** [設計承認版 `5a610acc9346b06762656e098e521a5d41bb16cb`](https://github.com/ak-sekine/pocket-sweeper/blob/5a610acc9346b06762656e098e521a5d41bb16cb/docs/wbs-github-issues-issue-candidates.md) / [freeze後の候補本文 `7d11c8a`](https://github.com/ak-sekine/pocket-sweeper/blob/7d11c8a/docs/wbs-github-issues-issue-candidates.md)␠␠
-**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`work`最新commitで再取得して確認してください。␠␠
+**仕様参照の更新:** 以下の仕様・実装・テスト参照を作業開始時にGitHub上の`main`最新commitで再取得して確認してください。␠␠
 **旧WBS ID固定リンク:**
 - [`WBS-001-01662` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01662.md)
 - [`WBS-001-01664` source (approved WBS)](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01664.md)
@@ -12,7 +12,7 @@
␠
 **仮ID:** `MIG-RELEASE-README-001`<br>
 **Issue種類:** 作業Issue案<br>
-**移行登録:** 承認済みWBSからの準備登録。Issue #7の正本切替成立まではゲーム開発進捗の更新に使用しない。
+**移行登録履歴:** Issue #6で登録・照合した当時の記録です。安定移行ID、旧WBS ID、承認済みWBS SHA固定リンク、checklist識別子、担当区分、受入条件、Human条件、証跡、登録時状態を保持し、現在のIssue状態・進捗と区別します。
 **推奨ラベル:** `documentation`（既存ラベル）<br>
 **担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
 **旧WBS ID:** `WBS-001-01662`, `WBS-001-01664`<br>
@@ -93,3 +93,7 @@
 - 関連する移行管理Issue（親子・blocker関係ではない）: [1 — WBSによる進捗管理をGitHub Issuesへ移行する](https://github.com/ak-sekine/pocket-sweeper/issues/1), [3 — GitHub Issuesへの移行設計と実施計画の策定（Issue #1）](https://github.com/ak-sekine/pocket-sweeper/issues/3).
␠
 この関係一覧は登録時点の実番号を示す。本文中の`MIG-…`識別子は対応表との安定照合用に保持する。
+
+### READMEの配布区分
+
+このIssueではゲーム全体のREADME受入条件を維持し、Web開発版と正式Game Boy ROMリリース版を区別して記載します。公開先、更新方法、動作環境、既知制限をそれぞれ明示し、Web版を正式ROMリリースと扱いません。Web公開・ROM配布が未実施の間は公開済みと記載せず、実施後に実際の状態へ更新します。

```
