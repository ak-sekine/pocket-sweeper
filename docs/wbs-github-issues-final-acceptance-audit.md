# Issue #8 独立最終監査・ユーザー受入準備

**監査対象:** GitHub リポジトリ `ak-sekine/pocket-sweeper`、main `3919ab1378dba5ee7b3fed69d0f47f00cf6ef8c6`、承認済みWBS `051282e0a28a69c07f7295579cbee37959c73506`
**GitHub API snapshot取得:** 2026-12-02 11:56:27.046100 UTC開始（API応答ヘッダー11:56:28〜11:56:36 UTC、全Issue・コメント・関係を全ページ取得。11:35の全件snapshotからIssue/comment/branch/relationship差分なしを確認）
**目的:** Issue #8と親Issue #1の独立したユーザー受入判断に必要な証跡を準備する。これは受入承認でもIssue Closeでもない。

## 結論

切替成立後のmainとGitHub Issuesを独立に再取得し、WBS原本773件、対応表、登録台帳、39件の承認済み本文変更、Issue状態・コメント、正式な親子・依存関係、Human条件、main/work履歴、運用文書、現行テストを照合した。移行受入を妨げる未解決の不整合は見つからなかった。完了済みWBS-001-01755の移行先要約差と、Issue #2で受け入れられたWBS-001-01594用schema例外は、範囲を明示した既承認例外として扱う。

Issue #8の4項目について監査証跡は揃った。第4項目は「ユーザー最終受入に必要な証跡の準備」が完了したという意味であり、ユーザー受入済みという意味ではない。Issue #1の最終受入条件はユーザー判断待ちである。したがってIssue #8と#1はOpenのまま維持し、Closeしない。

## 1. 作業基準・環境

- GitHub APIで取得したmainは `3919ab1378dba5ee7b3fed69d0f47f00cf6ef8c6`、default branchは`main`。監査作業はこのmainを隔離cloneでcheckoutして実施した。
- GitHub上の`work`は `7de95ecedea15b74c6c58d0dd86f591a75b03b53`、`codex/issue-5-integration`は `ada211e852e33d76a3cce5595a66b4bcbe4c304f`、`codex/issue-7-cutover`はmainと同じ `3919ab1378dba5ee7b3fed69d0f47f00cf6ef8c6`。
- 共有checkoutはローカル`work`の `2a5fbcbc396c38c3ced8983751dd93b4f8583897` にあり、clean、local untracked/modifiedなし、worktreeは1つだった。`origin/main`は `0a1eebd…` と古く、local `work`にupstreamはない。このcheckoutを作業基準にせず変更もしなかった。GitHubのSHA、local HEAD、remote-tracking refを区別した。
- 共有checkout以外の利用者端末やcloneは確認できない。これらに未push commit・未コミット変更がないとは推測しない。
- 新しいfreezeは開始していない。Issue #7のfreezeは2026-12-02 06:07:19 UTCの進捗再開・freeze解除記録で解除済み。

## 2. Issue #7の正本切替成立確認

以下のGitHub記録を取得し、本文・状態・時刻を相互照合した。

- [freeze開始記録 #7327644842](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7327644842): 本文の開始時刻は2026-12-01 22:19:44 UTC。API上のcomment作成時刻は22:20:02 UTC。
- [切替前snapshot #7335773970](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7335773970): 本文の取得時刻は2026-12-02 05:16:58 UTC、API上のcomment作成時刻は05:17:05 UTC。
- [本文更新逐次台帳 #7335833238](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7335833238): 39件の個別更新・GET・hashの台帳。
- [切替直前snapshot #7336543504](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7336543504): 本文に全39 after hashの取得時刻05:49:20 UTCを記録。comment自体のAPI作成時刻は06:01:09 UTC。
- [切替成立記録 #7336628026](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7336628026): API作成時刻と本文記録の成立時刻は06:05:41 UTC。本文は後から06:15:18 UTCに更新され、39件更新完了確認時刻が追加された。
- [進捗更新再開宣言 #7336654138](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7336654138)のAPI作成は06:07:09 UTC。[実時刻記録 #7336662245](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7336662245)本文の再開・freeze解除時刻は06:07:19 UTC、commentのAPI作成時刻は06:07:36 UTC。
- [B2最終監査 #7336772776](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7336772776)、[切替記録の監査追記 #7336843638](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7336843638)、[Issue #7最終受入・Close承認 #7343297752](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7343297752)を取得。#7はAPI上`closed/completed`、closed_atは11:00:47 UTC。Close記録commentの作成時刻は11:00:44 UTC。

API commentの`created_at`はGitHubへのcomment投稿時刻であり、本文に記録されたsnapshot取得・main反映確認・再開確認時刻と同一とは限らない。上記では区別した。切替成立記録と進捗更新再開時刻が両方存在し、現行AGENTS.mdのIssue中心・main一本化運用の適用条件は満たされている。

## 3. WBS 773件の独立監査

承認済み基準の集計と、main上の全task Markdownを再解析した結果は一致する。

| 項目 | 監査結果 |
|---|---:|
| WBS ID / task Markdown | 773 / 773、一意 |
| complete / incomplete | 642 / 131 |
| group / task | 128 / 645 |
| incomplete group / task | 21 / 110 |
| incomplete Codex / Human task | 100 / 10 |
| incomplete taskの追跡作業単位 | 115 |
| Human作業単位 / 関係Issue | 14 / 11 |

承認済み手順の`path + NUL + SHA-256 hex + newline`で全773 task fileを再計算したmanifestは `ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`。`wbs/schema.md`と`reports/wbs.md`を加えた775 entry manifestはファイル記載hash `b5a2a13940d295e9c939d0d1a17a1463677c01dba01142d6f436d4575af57330`と全775実ファイルのpath/hashが一致した。生成一覧のSHA-256は `b18e814162b176a8dc5368bfa046d5cb8bca2725a42e4c6114eb8747ca734106`。

承認済みWBS基準との差分は`wbs/schema.md`の2行追加だけである。`wbs/tasks/*.md`全773件と`reports/wbs.md`は基準SHAから不変。schemaの追加は完了済みWBS-001-01594が記録する3つの再生成可能・Git管理外ROM pathに限ったvalidator例外で、commit `77d60bd640926d59c748ca2e975c57e59e9d4c75`およびIssue #2受入記録 [#7311018009](https://github.com/ak-sekine/pocket-sweeper/issues/2#issuecomment-7311018009)で既に扱われている。別の未承認WBS変更ではない。

ID、YAML metadata、status、actor、parent、depends_on、blocked_by、source_wbs、仕様参照、作業内容、完了・Human条件、成果物および証跡は固定task原本から検証した。旧WBSのstate/actorを現在のIssue進捗へ合わせていない。

### 完了642 ID

642件すべてが固定WBSに残り、承認済みcomplete状態・条件・検証結果・既存Human証跡を保持する。完了taskを一括してClosed Issueへ変換した記録はなく、完了IDを未完了作業として扱っていない。過去に生成したROMなどのbinaryが現在もdownload可能かどうかは、履歴証跡の保持とは別であり、全過去binaryの再取得・hash再検査はしていない。

### WBS-001-01755の受容済み要約例外

完了済みWBS-001-01755は「作業内容」「入力」の見出しが各2回あり、移行対応表の単一要約欄は前半の説明を保持し、後半2節を要約欄に含めない。固定原本 [WBS-001-01755 at 051282e](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01755.md)には全記述・確認結果・証跡がある。ユーザー受容はIssue #7の記録 [#7333284564](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7333284564) に残る。例外はこの完了済み1 IDの要約欄に限り、未完了131 IDの移行漏れではない。WBS原本・対応表は変更せず、追加Issueも作成していない。WBS全件と要約欄が「完全一致」とは扱わない。

## 4. 移行対応表・登録台帳

### 対応表

[`reports/wbs-github-issues-mapping.csv`](../reports/wbs-github-issues-mapping.csv)は実CSVとして解析し、83列・773 data rows・一意ID 773件を確認した。WBS ID集合は全773原本と一致。旧main/work両方のbranch別metadata・本文section・sourceリンク列は、見出し階層を考慮して773行のWBS原本へ比較し一致した。完了642 IDは履歴参照として保持され実Issueを割り当てていない。未完了131 IDはすべて実Issue番号/URL、安定移行ID、実checklist識別子へ追跡でき、URLとIssue実体に不一致はない。

未完了110 taskは115作業単位へ、未完了21 groupは21個の一意なgroup受入checklist識別子へ追跡され、すべての対象ID/checklistはlive bodyに存在する。分割IDは01608/01609/01610→#27/#28、01612→#30/#31、01660→#43/#44。複数IDの統合先でも旧IDごとの内容・条件・担当・Human/証跡情報を追える。対応表から集約した実親32辺・開発必須依存37辺は、GitHub正式relationship APIと一致した。#4との部分重複は01660と01664の範囲に限定される。対応表は固定履歴であり、今後のIssue進捗を同期しない。

- commit: `7c3a7a7ddd9835fa23875dbe25f57fc1e8f694f5`
- blob: `bd937ca64e46847cf8da1fd3f882c2d76b5729f5`
- file SHA-256: `ecb411444143b7df307089970cbea8f6643bc3f7f38798d290cc2561688ef879`

### 登録台帳

[`reports/wbs-github-issues-migration-ledger.csv`](../reports/wbs-github-issues-migration-ledger.csv)は190 data rows、19列、38安定移行IDを確認した。各IDに`intent`、`post-response`、`verified`、`relations-verified`、`mapping-synced`が各1件ずつ存在し、Issue番号・URL・stable IDはlive Issueと一致する。登録時本文hashは登録時証跡のまま維持され、切替後のv3本文hashとは区別されている。

- commit: `7de95ecedea15b74c6c58d0dd86f591a75b03b53`
- blob: `3712e6e7f38ca183454ab78bb72f2f8f100133d1`
- file SHA-256: `8c344ec00cd931002ea24062112be8216c6cc5e7de126d1b5cdde838a04ae521`

両CSVの履歴は変更していない。

## 5. GitHub Issue全件・39本文の監査

2026-12-02 11:56:27 UTC開始の全ページAPI snapshotは46 Issue（Open 41、Closed 5）、Pull Request 0、comment 38件。全46 comment endpointを取得し、各IssueのAPI comment countと取得件数が一致した。Closedは#2/#3/#5/#6/#7、Openは#1/#4/#8/#9〜#46。

#9〜#46の38安定移行IDは一意。登録時Open状態の履歴記述と現在stateを区別し、現Issue stateはすべてOpen。Issue本文、checklist、actor/Human条件、証跡、assignee、label、comment、state、parent情報をsnapshotへ収録した。39件の本文候補v3 [`reports/wbs-github-issues-cutover-issue-body-proposals-v3.json`](../reports/wbs-github-issues-cutover-issue-body-proposals-v3.json) はSHA-256 `ad8206509cff82e697b51240038d84a511c946486b0ac6694f0332e68e2d2032`、hash sidecarは `bb5c26de7fc09f1c437cc73f99bb8004e8531cc4f36587f0dc4fe321547865ea`。#4および#9〜#46のbefore/after hashesはファイル内部で有効で、現在のlive body 39件すべてafter hashに一致する。v3のbefore hashは切替前snapshot #7335773970の46件表と39/39一致し、after hashは本文更新後snapshot #7336543504と39/39一致した。現在のbodyも39/39 after hash一致。checklistの状態、旧WBS IDの多重集合、移行ID、担当・Human条件・証跡は保持されている。

- #38の更新は個別PATCH後GETでafter hashを確認済み。逐次台帳の直後GETが一度古い内容を返したが、停止して後続の全件GETで台帳内容が一致した。重複PATCHは行われていない（[#7335833238](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7335833238)）。
- 切替成立comment #7336628026は初回snapshot後に本文が追記された。hashは `f2cf5f4b8a915320044c4297a39eb5f46e08164110a87b14426a0fd94d66119c` から `31b6861e4f8095325bc1346fa007df7ba98c42ab4af2c529d7a5b406b86010e7` に変わり、05:49:20 UTCの全件更新確認と最後のPATCH時刻を明記した。理由と範囲は監査追記 [#7336843638](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7336843638) に残り、Issue本文/state/assignee/labels/checklist、WBS、mapping、ledger、関係は変えていない。後続の#1/#7管理コメントもゲーム進捗の変更ではない。

### Issue API snapshot方式

[`reports/wbs-github-issues-final-audit-snapshot.json`](../reports/wbs-github-issues-final-audit-snapshot.json) は2026-12-02 11:56:27.046100 UTC時点の全Issue body・comment bodyを含む監査用正規化snapshotである。Issue番号昇順、UTF-8 JSON、コメント本文を維持し、API user情報はloginに縮約、relation responseはIssue番号へ縮約した。credentials、tokens、avatar URL、rate-limit header、repository permissionsを保存していない。Issue一覧1ページ/46件、PR一覧1ページ/0件、comment endpoint 46件/46ページ、parent endpoint 10件/10ページ、blocked_by 46件/46ページ、blocking 46件/46ページ。HTTP 403/404のendpointは未取得情報として明示した。JSON SHA-256は[`reports/wbs-github-issues-final-audit-sha256.txt`](../reports/wbs-github-issues-final-audit-sha256.txt)に記録する。

## 6. 親子・依存、分割統合、#4境界

正式Sub-issue APIと各Issueの`parent_issue_url`を突き合わせ、親子38辺（開発・研究32辺、移行管理Issue #1配下6辺）の両方向一致を確認した。#1の子は#2/#3/#5/#6/#7/#8のみ。すべての開発Issueを#1配下にしていない。

依存APIは全Issueを取得し、blocked_by 40辺と逆向きblocking 40辺が一致。重複、自己参照、欠落、依存グラフ循環はなく、親→子辺を合わせても循環なし。#8はblocked-by #7を保ったまま、先行#7がClosed/completedなので条件解消済み。

分割先の作業内容と関係は移行表・live body・API relationで確認した。01612は#30の曲データ変換/ROM組込みと#31の両実装後Human試聴に分かれる。#30と#41の機械側作業は#31に依存しない。#31は#30および#41の後段Human確認。#30/#41をHuman試聴で相互にブロックしていない。01608/9/10は#27/#28双方を追跡し、01660は#43/#44双方で全体テスト計画と実施を分ける。

#4はWeb固有のエミュレータ・Pages受入である。01660のゲーム全体testや01664のREADME全体作業の代替ではない。Issue #4のWeb受入を正式ROM受入に必須化していない。独立したMaple Leaf Rag研究も正式ROMの自動blockerではない。01771の既存評価と未解決の聴感問題は固定原本/Issueのまま保持した。

## 7. Human条件・証跡

切替時点の未完了Human作業14単位/11 Issueを移行先本文・チェックリスト・WBS原本と照合した。

| Issue | 旧WBS ID |
|---|---|
| #26 | 01203, 01204 |
| #28 | 01608, 01609, 01610 |
| #29 | 01611 |
| #31 | 01612 |
| #32 | 01740 |
| #33 | 01746 |
| #35 | 01753 |
| #37 | 01760 |
| #38 | 01768 |
| #39 | 01771 |
| #45 | 01661 |

Codex/Human actor区分とGitHub assigneeを別々に確認した。人による作曲、試聴、GUI、実機、判断・承認の条件、実施手順、対象commit/ROM SHA、環境、評価項目、証跡保存条件はIssue/WBS履歴に残る。本人結果がない作業は未完了のまま。過去の試聴・ROM hash・評価原文が記録として残ることを確認したが、過去の各ROM binaryが現在も取得できるとは断定しない。新規実機確認・試聴・作曲は依頼も実施もしていない。ゲーム側Human作業の完了は本移行監査の受入条件ではない。

## 8. main一本化・work削除評価

mainはdefault branchで、切替対象SHA `3919ab…`がmainから到達可能。旧main `ada211…`、GitHub work `7de95…`、共有checkoutのlocal work `2a5f…`、Phase A候補 `ed04…`/`fe452…`はいずれもmainの祖先。GitHub work SHA以降にmainから到達不能なwork commitは0件。`7de95…`から`3919ab…`へのtree差分は移行・運用資料20ファイルに限られ、ゲーム実装、仕様、音楽資産、tests、Makefile、Workflow、WBS tasks、対応表、台帳は変わっていない。履歴到達可能性と現treeでの内容保持の両方を確認した。

現在の運用文書・Issue・Workflow・設定で通常開発基準はmain。現行運用に`/blob/work`等のmutable workリンク、checkout/work、workを通常開発基準とする依存を確認しなかった。Issue #5の旧work開発方針、WBS移行記録、固定SHA link等は歴史として維持する。Issue/PR API上のPRは0。Workflowはworkを通常起点にしていない。

**work削除判定: 条件付きで削除可能。今回は削除しない。** GitHub workの全commitおよび現在アクセスできたlocal work HEADはmainから到達可能で、未統合commitは見つからない。一方、共有checkoutは`origin/main`が古く`origin/work`がなく、remote-trackingやupstreamの状態が通常と異なる。他のclone、端末、他worktree、未push/未コミット状態は本環境から確認できない。削除前にそれらを確認し、必要な証跡をSHA固定linkへ置き換え、Issue #8監査後にユーザーから別途明示承認を得ること。保護規則・外部参照も削除直前に再取得する。

## 9. 運用文書、Web/ROM方針、CI

現行mainのAGENTS.md、PROJECT.md、README.md、tools/README.md、wbs/README.mdと関連docsは、切替成立・再開の条件付き規定を含み、成立記録と再開日時が揃った現在、GitHub Issuesのみが進捗正本、mainが恒常的開発基準、`docs/*.md`が仕様正本、旧WBSが固定履歴という運用に整合する。標準依頼「Issue #NNを実施してください。」からIssue本文、依存、仕様、test、Human条件を特定できる。通常進捗にWBS更新、一覧再生成、validatorを要求せず、既存validator/generator/test/CIを削除・緩和していない。旧work運用記述は歴史記録に限る。

Web版は未実装・未公開の開発版、Game Boy ROMは明示承認後の正式配布対象。GitHub Pages APIは404、repository `has_pages=false`。main pushは正式ROM公開承認ではない。既存の2つのReleaseはtest用prereleaseで、正式releaseではない。Release作成Workflowは見当たらない。正式ROM配布Issue案 [`reports/rom-release-issue-candidate.md`](../reports/rom-release-issue-candidate.md) は未登録の新規作業で、stable ID案`NEW-ROM-DISTRIBUTION-001`、親#14、blocked-by #44/#46、#45は#44経由という案。WBS 773 IDとledger 190行に追加しない。登録は別途承認後。

現行Workflowは`.github/workflows/maple-leaf-rag-rom.yml`のみでMaple Leaf Rag比較ROM artifact生成用。Pages/正式Release用ではない。今回の監査資料はdocs/reports pathでWorkflowのpush path filter対象外。監査時点でmain SHA `3919…`に紐づくrunはない。これはWorkflow/CI成功を意味しない。Pagesは無効で、未承認公開処理はない。

GitHub APIではmainの`protected=false`、Rulesets一覧は空、main protection detail APIとActions permissions APIは403で詳細を取得できなかった。Issue #7承認記録 [#7335695204](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7335695204) には、2026-12-02のSettings画面でユーザー本人がRulesets未登録・classic protection ruleなしと確認した旨が記録され、Codexが画像を直接見たわけではないと明記されている。今回のAPI所見と矛盾しない。Actions environmentsは0件。将来のWeb/ROM公開でenvironment approvalが利用可能かは未確定。

### 検証

- `python3 tools/validate_wbs.py`: 0 errors、0 warnings。
- `python3 tools/generate_wbs_markdown.py`: 成功。追跡済み`reports/wbs.md`は実行前後・承認済みhashと一致。
- `python3 -m unittest discover -s tests`: fixture生成前はignored `obj/` fixture不足で12件失敗した。`tools/README.md`の手順に従って必要なASM fixtureを生成し再実行、387 passed / 1 skipped。test削除・除外・緩和はしていない。
- 9運用文書のMarkdown relative file link scan: 45件、missing 0。既存記録には42、44、45件の件数記述がある。今回の再現可能なscanでは45件だったが、以前の44/45の差の正確な原因は保存されたlink単位一覧がなく再構成できない。リンク切れは今回見つからなかった。
- Git履歴、task/manifest, CSV hashes, v3 live body hashes, API graph, actor/Human条件を照合した。
- ROM build・実機・試聴は実施していない。移行監査資料以外のゲーム変更がなく、ゲーム受入確認は本Issueの条件外であるため。
- 監査資料の`git diff --check`、変更後hash、test後のtracked file状態をcommit前に検証する。

## 10. 残存事項・リスク分類

| 項目 | 分類 | 対応 |
|---|---|---|
| WBS-001-01755の完了済み要約差 | 承認済み例外 | Issue #7受容記録を保持し、Issue #8へ引継ぎ。移行欠落ではない。 |
| Issue #2由来のWBS-001-01594 schema例外 | 承認済み例外 | 範囲限定のvalidator運用。task内容/一覧の変更ではない。 |
| 42/44/45 link-count記録差 | 残存する監査説明差 | 今回の45/0を再現可能な方法とともに保存。歴史記録を改変しない。 |
| branch protection / Actions permissions API 403 | 未確認・将来運用 | 管理画面によるHuman確認を記録。API詳細を取得したとは言わない。将来のdeploy前に再確認。 |
| Actions environment approval可否 | 将来Web/ROM公開 | environment 0件/API制限あり。利用可能と断定しない。 |
| 他端末・clone内のwork | work削除前確認 | 本環境では未確認。work削除前に所有者が全clone/worktreeを調査。 |
| 過去ROM等の取得可能性 | 履歴証跡と別 | WBS内の記録とhashは保全。全過去binaryの現存性は未監査。 |
| Web版/Pages | 将来開発 | 未実装・未公開。Issue #4で実施。移行受入のblockerではない。 |
| 正式ROM配布Issue | ユーザー承認後の新規作業 | 候補は維持、未登録。移行対象に含めない。 |
| 未完了Human作業14/11 | 移行後の通常開発 | Issueに条件・証跡を保持。移行受入のblockerではない。 |

移行完了を妨げる不整合は見つからなかった。上記の未確認項目は範囲を限定して報告する。

## 11. Issue #8の4項目評価

| # | 判定 | 根拠 | 残存事項 |
|---:|---|---|---|
| 1. 切替成立記録と全Issue・対応表・WBS履歴を再取得 | 達成 | 最新APIとmainから再取得しhashを再計算。 | なし |
| 2. 状態・担当・親子・依存・証跡・分割統合・#4境界を監査 | 達成 | 全46 Issue、全relationship、773 WBS、Human条件、39本文、分割統合を照合。 | 承認済み01755例外は記録済み。 |
| 3. 運用文書・CI・検証結果・例外とリスクを照合 | 達成 | 現行main文書、Workflow、設定、validator/generator/test、制限を照合。 | API 403等は未確認として残す。 |
| 4. ユーザー最終受入と#1独立Close判断の証跡を準備 | 達成（証跡準備のみ） | 本報告、snapshot、checks、hash manifestとIssueコメントを用意。 | ユーザー最終受入は未実施。Issue #8/#1はOpen。 |

## 12. Issue #1の16項目評価

| # | 判定 | 根拠 | 残存事項 |
|---:|---|---|---|
| 1. 最新repo・AGENTS/PROJECT/WBS/spec確認 | 達成 | 最新mainと関連文書・仕様を取得。 | なし |
| 2. status/type/actor/関係/条件/証跡棚卸し | 達成 | 773原本とmetadataを全件解析。 | なし |
| 3. 既存Issue重複・WBS対応表 | 達成 | 773行/83列とlive Issues照合。 | 完了01755の要約例外のみ。 |
| 4. 粒度、分割・統合、checklist追跡 | 達成 | 115作業単位と分割先を監査。 | なし |
| 5. 親子・依存と未完了の移行 | 達成 | 38親子/40依存と131未完了を検証。 | なし |
| 6. Human/Codex区分 | 達成 | actor/assignee/Human条件を分離照合。 | 14 Human単位はIssue上で未完了のまま。 |
| 7. Issue目的・範囲・仕様・完了条件・証跡 | 達成 | 38 stable IDsと本文・checklistを確認。 | なし |
| 8. Issue中心文書とdocs仕様正本 | 達成 | main上の運用文書と参照先を確認。 | なし |
| 9. WBSの履歴化・通常更新から除外 | 達成 | 固定path/manifest、tool位置付けを確認。 | 旧WBSは削除しない。 |
| 10. 全件・状態・リンク・関係・参照検証 | 達成 | 最新snapshotと機械検証を記録。 | API 403等は注記済み。 |
| 11. 未完了WBS全件のIssue追跡 | 達成 | 未完了131 IDすべてIssue/checklistに追跡。 | なし |
| 12. 旧IDの追跡と欠落/重複防止 | 達成 | 773 ID一意、未完了漏れ0。 | 完了01755要約差はユーザー受容済み。 |
| 13. 関係・担当・条件・Human/証跡保持 | 達成 | API関係とWBS/Issueを照合。 | なし |
| 14. 運用文書整合・通常WBS更新なし | 達成 | main基準、Issue正本、docs仕様、固定WBS。 | なし |
| 15. WBS参照可能な状態で切替記録 | 達成 | Issue #7成立・再開記録とWBS hashを確認。 | なし |
| 16. ユーザーが移行をレビューし最終了承 | ユーザー承認待ち | Issue #8監査証跡を今回準備。 | ユーザーの最終受入が必要。 |

Issue #1本文に残る2026-11-07時点の769件（640 complete/129 incomplete）は当時のmain側初期記録であり、今回の誤りとして削除しない。移行時点の承認済み基準はwork SHA 051282e…の773件（642/131）。両方の時点と役割を区別する。#1 checklist/body/stateはこの監査で変更しない。

## 13. ユーザー受入に必要な判断

- 本独立監査と例外・残存リスクをレビューし、Issue #8の最終受入を判断する。
- Issue #1の親固有受入とcloseを別途判断する。Issue #7のcloseだけを親完了の根拠にしない。
- work削除はIssue #8受入後に全clone/worktree確認を経て、別途明示承認する。
- `NEW-ROM-DISTRIBUTION-001`候補のIssue登録と親子/依存の正式登録は別途承認する。

Issue #8は証跡準備済みだが、ユーザー受入前なのでClose不可。Issue #1は項目16の最終ユーザー了承待ちなのでClose不可。Issue #8/#1のstateをOpenのまま維持する。

## 補助成果物

- [`reports/wbs-github-issues-final-audit-snapshot.json`](../reports/wbs-github-issues-final-audit-snapshot.json): 2026-12-02 11:35:50 UTCの正規化API snapshot。
- [`reports/wbs-github-issues-final-audit-checks.csv`](../reports/wbs-github-issues-final-audit-checks.csv): 59個の機械・手動チェックと結果。
- [`reports/wbs-github-issues-final-audit-sha256.txt`](../reports/wbs-github-issues-final-audit-sha256.txt): WBS・mapping・ledger・v3・監査成果物のhash。監査報告自身のcommit SHAは自己参照せず、後続Issueコメントに記録する。
