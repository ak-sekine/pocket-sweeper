# Phase A Issue本文変更案（Issue #9〜#46、ライブ更新なし）

対象は2026-12-01のsnapshotでOpenだった38 Issue。本文の仮ID、checklist、受入条件、assignee、label、Human条件、旧WBS SHA固定リンク、migration tracking IDは変更しない。以下は共通の上部運用案内を置換するunified diffであり、本文の他部分はbyte-for-byte保持する。末尾ASCII空白は`␠`記号で可視化した。各変更前後SHA-256は生のIssue body byte列のhashである。Issue #7の最終成立コメントpermalinkはPhase Bの実記録後に確定し、Phase A案はIssue #7のstable threadを指す。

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
