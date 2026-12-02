# Issue #7 Phase A: 正本切替準備・全件照合記録（候補）

> **Phase A候補・切替未成立。** この記録、AGENTS.md等の候補、WBS履歴案内は `codex/issue-7-cutover` だけにあります。ユーザーの明示切替承認、正式反映、Issue本文38件の更新、切替成立記録の確定、進捗更新再開はいずれも未実施です。作成時点の進捗正本はWBSです。Issue #6受入を切替承認とは扱いません。

## 2026-12-02 Phase A最終修正追補（最新方針の候補）

この追補は、ユーザーが決定した「mainを唯一の恒常的開発branch」「Web版=開発版」「Game Boy ROM=正式リリース版」を前回候補に反映する。追補はPhase Aのレビュー用成果であり、正本切替・main反映・Web公開・ROM Release・ライブ開発Issue本文更新を承認したものではない。現行進捗正本は引き続きWBSで、freeze開始記録・日時を変更せず維持する。

- 既存候補起点: `ed04e63921d896cb6c188a0fba3c6939deded2b4`。今回の候補変更は同じ`codex/issue-7-cutover`に通常commitする。過去commitを書き換えない。
- 最新再取得: GitHub `main=ada211e852e33d76a3cce5595a66b4bcbe4c304f`、`work=7de95ecedea15b74c6c58d0dd86f591a75b03b53`、`codex/issue-5-integration=ada211e852e33d76a3cce5595a66b4bcbe4c304f`、candidate=`ed04e63921d896cb6c188a0fba3c6939deded2b4`。`main`は既定branch、main/work/candidateの関係・変更範囲の追加詳細は[`main/ROM方針候補`](wbs-github-issues-main-rom-policy.md)。
- 全Issue listと全件コメントを再取得。46 Issue（PR 0）、Open 42、Closed/completed #2/#3/#5/#6の4件。#1/#4/#7/#8と#9〜#46はOpen、#5はClosed維持。前回snapshot以降、Issue body/state/updated_atは同一で、既存コメントも不変。許可済み前回Phase A報告コメント（#1/#7）はsnapshotに記録済み。
- 正式親子38辺（#1の移行管理6辺、ゲーム32辺）・正式依存40辺（移行管理3辺、開発/研究37辺）を再取得し変更なし。#6←#5、#7←#6、#8←#7を維持。新規ROM Release Issue案や関係の追加は資料上の提案に限る。
- Repository metadata: default `main`、Pages `has_pages=false`。Release APIはtest用prerelease 2件、正式安定版ROM Releaseなし。branch listは4 branchすべて`protected:false`、rulesets listは空。branch-protection detail endpointは管理権限不足で403のため完全確認できず、Actions environment approvalも未確認。
- `main`の候補差分は移行・運用文書と監査資料に限定する案。workflowは`.github/workflows/maple-leaf-rag-rom.yml`のみ確認でき、Maple Leaf Rag比較ROM artifact用。今回の候補pathはそのpush path filter対象外。main/work/candidateの実SHA、fast-forward等は最終commit後に更新する。
- Issue本文案: #9〜#46の38件に#4別案を加え、現在live bodyに適用できる提案本文・unified diff・before/after SHA-256を保存。ライブ本文を変更しない。#14/#43/#44/#45/#46はROM/Web境界を追記。
- Issue #5の旧`work`開発/`main`公開方針は時点付き履歴として残す。main一本化への新決定はIssue #5をreopenせず、切替後の方針として優先する。
- WBS-001-01755の既知の要約差を、完了WBSの履歴例外として明記。WBS・mappingは変更せず、未完了131 IDの移行漏れではない。ユーザー受容は切替承認時に必要で、Issue #8監査へ引き継ぐ。
- 作成したファイル・body hash・snapshot hashは後続の最終manifestで固定する。WBS validator/generator、標準test、Markdown link、mapping/ledgerとIssue body一括適用検証は§23に記録する。

## 1. Issue #7の目的・範囲

WBSを進捗正本とする現状を維持したまま、最終WBS・全GitHub Issue・対応表・登録台帳・Human条件をfreeze下で照合し、Issue中心運用への文書候補、WBS履歴化案、38件のIssue本文差分、Phase B切替・復旧手順をレビュー可能にする。ゲーム開発、Issue #4を含む通常作業、WBS状態の変更、Issue #9〜#46本文の実更新、main/workへの正式反映は本Phaseに含めない。

## 2. 作業開始・承認基準・作業環境

- repo: `ak-sekine/pocket-sweeper`、既定branch `main`。
- GitHub実branch SHA（GitHub API再取得）: `work=7de95ecedea15b74c6c58d0dd86f591a75b03b53`、`main=ada211e852e33d76a3cce5595a66b4bcbe4c304f`、`codex/issue-5-integration=ada211e852e33d76a3cce5595a66b4bcbe4c304f`。
- 承認済みWBS基準: `051282e0a28a69c07f7295579cbee37959c73506`。
- 承認済み移行設計: `5a610acc9346b06762656e098e521a5d41bb16cb`。
- Issue #6最終成果SHA: `7de95ecedea15b74c6c58d0dd86f591a75b03b53`。
- Issue #3最終設計受入: [comment 7315465008](https://github.com/ak-sekine/pocket-sweeper/issues/3#issuecomment-7315465008)。Issue #5最終受入: [comment 7318015138](https://github.com/ak-sekine/pocket-sweeper/issues/5#issuecomment-7318015138)。Issue #6最終受入: [comment 7326801429](https://github.com/ak-sekine/pocket-sweeper/issues/6#issuecomment-7326801429)。
- GitHubでの初期確認: 2026-12-01 UTC。Phase A候補は `7de95ec…` 起点の独立clone/branch `codex/issue-7-cutover` で作成。共有 `/workspace/pocket-sweeper` は変更していない。
- 共有checkoutのlocal `work` HEADは `2a5fbcbc396c38c3ced8983751dd93b4f8583897`、`origin/main` remote-tracking refは `0a1eebd…`で、いずれも提示されたGitHub最新状態と異なっていた。shared checkoutのHEAD/refsを最新と誤認せず保持した。
- 通常sandboxの`git ls-remote`と`curl api.github.com`はproxy port 8080に接続できず失敗。AGENTSの正規network許可フローを用いた読み取りcloneは成功し、隔離cloneのlocal HEADと`origin/work`は `7de95ec…` と一致。GitHub APIのmain/work実refは別に再取得した。proxy設定変更・迂回は行っていない。
- 候補作成branchはwork SHAからの `codex/issue-7-cutover`。main/work/`codex/issue-5-integration`、default branch、Pages設定、Releaseは変更していない。

## 3. 正本切替用freeze

- 開始: **2026-12-01 22:19:44 UTC**。Issue #7へのfreeze開始記録: [comment 7327644842](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7327644842)。
- 対象: WBS進捗、移行先ゲームIssueの進捗、ゲーム仕様・実装・音楽研究、Human結果の進捗反映、他作業者による移行対象・対応関係の変更。Issue #4を含む通常ゲーム開発は停止。
- 許可: Issue #7準備、全件照合・検証、隔離候補作成、移行管理Issueへの報告、ユーザーレビュー。
- freezeは技術的な書込禁止ではなく運用宣言。Issue #7のcomment 7327644842には対象・許可作業・解除条件・再開条件を記録した。
- freeze中は定期的にGitHub branch SHA、Issue本文/state/親子/依存/コメントを再取得した。freeze comment以外に予期しない対象Issue本文・state・親子・依存の差は検出していない。Issue #7のfreeze checklist第一項目のみ達成済みとして `[x]` に更新し、承認・正式反映・成立・進捗再開の3項目は未完了のまま。Phase Aの報告後に全件再取得し、差分がこのcheckboxと許可した#1/#7のPhase A報告コメントだけであることを記録する。
- 継続状態: **Phase A終了時もfreeze継続**。解除は、ユーザー承認後にPhase Bの文書反映・Issue本文38件更新・GET検証・グラフ/証跡照合・成立記録のすべてが成功し、Issue #7に実際の進捗更新再開UTC時刻を記録した後のみ。切替前の中断ではWBSを正本のまま維持。想定外の変更または部分成功ではfreezeを維持し、変更差分・適用済み/未適用・現在正本を記録してユーザー判断を待つ。

### Freeze時の固定hash

- WBS task Markdown: 773 files、path + NUL + file SHA-256 hex文字列 + newline manifest `ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`。
- `wbs/tasks/*.md` 773件 + `wbs/schema.md` + `reports/wbs.md` の775ファイルを含む完全path/SHA-256 manifest: [`reports/wbs-github-issues-cutover-wbs-manifest.txt`](../reports/wbs-github-issues-cutover-wbs-manifest.txt)、manifest file SHA-256 `b5a2a13940d295e9c939d0d1a17a1463677c01dba01142d6f436d4575af57330`。schema SHA-256 `c6ff831fd95c0cecf57e721c5f1a77e5dda0d08b9f9e5e58463de939cbfeda2e`、report SHA-256 `b18e814162b176a8dc5368bfa046d5cb8bca2725a42e4c6114eb8747ca734106`。
- mapping CSV (`reports/wbs-github-issues-mapping.csv`): commit `7c3a7a7ddd9835fa23875dbe25f57fc1e8f694f5`、blob `bd937ca64e46847cf8da1fd3f882c2d76b5729f5`、file SHA-256 `ecb411444143b7df307089970cbea8f6643bc3f7f38798d290cc2561688ef879`。
- migration ledger (`reports/wbs-github-issues-migration-ledger.csv`): commit `7de95ecedea15b74c6c58d0dd86f591a75b03b53`、blob `3712e6e7f38ca183454ab78bb72b2f8f100133d1`、file SHA-256 `8c344ec00cd931002ea24062112be8216c6cc5e7de126d1b5cdde838a04ae521`。
- GitHub全Issue本文・状態・labels・assignee・コメント・親/依存API snapshot: [`reports/wbs-github-issues-cutover-snapshot.json`](../reports/wbs-github-issues-cutover-snapshot.json)、snapshot SHA-256 `38d40e18eadb98c02f198ba7646d60443aa542ca36c267c78fc852cc5cf77f54`。Issue一覧/body/state取得は `2026-12-01T22:20:02Z`、全46件commentsは22:44:00 UTCに全コメントendpointから取得し、freeze listとcomment ID/bodyが全件一致。全46本文・20コメント（author、timestamp、URL含む）、labels/assignees、親/依存両方向の番号を含む。PR 0。
- snapshotはfreeze開始時のIssue本文/stateを `22:20:02Z` に固定した記録であり、その時点のIssue #7第一checkboxは未チェックだった。freeze開始確認後、Phase Aの進捗としてそのcheckboxだけを `2026-12-01T22:41:41Z` に `[x]` へ更新した。後続の全件再取得では、この許可済みcheckbox変更以外にIssue本文・状態・担当・label・既存comment・親子・依存の差を検出していない。Issue #1/#7への本Phase A結果報告commentはcandidate commit後に追加し、そのpermalinkを最終報告へ記録する。

## 4. 先行Issue #6完了確認

Issue #6はClosed/completed、close日時 `2026-12-01T21:48:09Z`。最終受入コメント7326801429を再取得した。正式 `#7 blocked-by #6` と `#8 blocked-by #7`、#1の親Sub-issues `#2/#3/#5/#6/#7/#8`をGitHub APIで取得した。Issue #2/#3/#5/#6はClosed/completed、#1/#4/#7/#8はOpen。Issue #6承認は登録成果の受入であり、正本切替実行の承認ではない。

## 5. WBS最終スナップショット

監査対象はGitHub `work=7de95ec…`。Issue #6記録のpath/NUL/SHA256/newline方式を再実装し、期待manifestと一致した。

| 項目 | 再照合 |
|---|---:|
| 全WBS ID / task Markdown | 773 / 773 |
| complete / incomplete | 642 / 131 |
| group / task | 128 / 645 |
| incomplete group / task | 21 / 110 |
| incomplete Codex task / Human task | 100 / 10 |
| 一意ID | 773 |
| manifest | `ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`（承認値一致）|

全task Markdown path+SHA-256は承認済みWBS commit `051282e…` とbyte単位で一致し、`reports/wbs.md`もSHA-256 `b18e814162b176a8dc5368bfa046d5cb8bca2725a42e4c6114eb8747ca734106`で不変。`WBS-001-01769`〜`01772`と`WBS-001-01684`もbaselineと完全一致。status/type/actor/parent/depends_on/blocked_by/source_wbs/specs/related_files/outputs/evidence_required、本文、完了条件、証跡、既存Human確認結果も、ファイル全体SHA一致により不変と確認した。承認基準との差はtask Markdown 0件。`wbs/schema.md`だけはbaseline後にWBS-001-01594の履歴ROM参照例外を説明する2行が追加済みであり、Issue #6 validator/test結果と一致する。WBS項目の状態・担当・本文変更ではない。

WBS validator: 0 errors/0 warnings。generator成功後の`reports/wbs.md` hashは前後とも同一。集計は承認済み値と一致。

## 6. GitHub Issues全件snapshot・正式関係

公式REST `GET /issues?state=all&per_page=100&page=1`で46件を取得、Pull Requestをissue件数に含めず0件。1ページで全件、全issueコメントをissue単位の全ページ取得した。snapshot fileに全本文・チェックリスト・state・担当・label・コメント・parent・dependenciesを保存した。

| 区分 | 件数/状態 |
|---|---|
| 全Issue / PR | 46 / 0 |
| Open / Closed | 42 / 4 |
| Closed/completed | #2, #3, #5, #6 |
| Open | #1, #4, #7, #8, #9〜#46 |
| 新規開発・研究Issue | 38（#9〜#46）、38 Open |
| 取得コメント | 20 |

38新規Issueはmigration tracking IDが1つずつ一意、本文checklistと旧WBS固定リンクを保持し、labelは既存label（documentation 1 / question 6 / enhancement 31）のみ、assigneeは全件未設定。

正式Sub-issueは38辺。#1には移行管理Issue #2/#3/#5/#6/#7/#8の6辺を維持し、新規ゲームIssueを一律に#1へ追加していない。残り開発・研究親子は32辺。正式依存は40辺で、移行管理 `#6 blocked-by #5`、`#7 blocked-by #6`、`#8 blocked-by #7` の3辺と、開発・研究の必須依存37辺。全46 Issueに対するblocked_byとblocking両方向endpointを取得し、40辺で完全一致。#7は#6にblocked-by、blocking側では#8のみ。

## 7. 移行対応表・登録台帳監査

`reports/wbs-github-issues-mapping.csv`をBOM-aware CSV parserで全行・全列読込した。83列、773 data rows、773一意ID。source work metadata（title/type/status/actor/parent/depends_on/blocked_by/specs/related_files/outputs/source_wbs/evidence_required）は773件すべてWBS front matterと一致、比較error 0。body section 10項目×773行も照合したところ、**2セルだけ**差があった。どちらもcomplete ID `WBS-001-01755`の重複heading（`# 作業内容`と`# 入力`が各2回）で、CSVの`work_work`/`work_input`は先頭の記述「pattern/order/instrument/wave…」「full-song JSON/UGE/ASMと既存sound-test runtime。」を保持し、同じWBS Markdown内の後続記述「生成ASMとruntimeのsection…」「full-song JSON/UGE/ASM、hUGEDriver、sound-test ROM builder。」はその単一CSV欄に表現されていない。重複は2026-09-27にWBS項目を追加したcommit [`0499919`](https://github.com/ak-sekine/pocket-sweeper/commit/0499919db50b15a450a1f5a776e3b9540bfffcc5)から存在し、承認SHAの[固定ファイル](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01755.md)にそのまま保持されている。file SHA-256は`a49a2314ead2d3a67340feda5c2043e68b0eedb9143cd9b15bf702e740789f94`。Issue #6記録の一般的な全field照合説明を、このPhase Aの重複heading単位の検査結果で限定する。このIDはcompleteで実Issue/checklistの対象ではないため未完了作業の移行欠落ではないが、mappingのbody summaryは重複節を完全に再現しない。どちらの節が優先かを推測せず、WBS/対応表を変更していない。**Phase B前にユーザーがこの既存履歴表現を受容するか判断する必要がある。**

未完了131全IDにIssue URL/実番号/checklist identifierがあり、Issue #9〜#46全38を網羅。migration tracking IDと番号、Issue本文のchecklist token、実親、URL、依存37辺をAPI/Issue本文と機械照合しerror 0。

- 完了642 IDはWBS SHA固定参照で履歴保持、Closed Issueを新規作成していない。
- 未完了task 110 IDは115作業checklist単位、未完了group 21 IDは21個の独立受入識別子。
- 分割は01608→#27/#28、01609→#27/#28、01610→#27/#28、01612→#30/#31、01660→#43/#44。checklist identifiersも各Issue本文に存在。
- Issue #4との部分重複はWBS-001-01660（Web固有範囲とゲーム全体テストの境界）、01664（Web公開説明とゲーム全体READMEの境界）の2項目のみ。Web Issueをゲーム全体テスト/READMEへ完全移行した行は0。#4のstate/body/acceptance/依存を変更していない。
- parent/dependency edge、Codex/Human担当、受入条件、Human条件・必要証跡、旧ID、固定WBS SHA、既存承認・判断コメントを保持。

登録台帳は190 data rows、38 stable ID、`intent`/`post-response`/`verified`/`relations-verified`/`mapping-synced`各38行。各IDは5段階各1行で状態重複・欠落なし。

## 8. Human条件と既存証跡

登録時集計の未完了Human作業14単位、Human関係Issue 11件を維持。incomplete Human WBS taskは10件、5つの作業ID分割を含むため作業単位集計は14。Human作曲、試聴、GUI、実機確認、Human判断・承認はCodexのassigneeや機械検証と分け、本人結果未提供は未完了としている。Human条件に必要なROM SHA、実施者、環境、結果の記録要件を各Issue本文に保持。新しい試聴、実機確認、GUI操作、作曲を求めていない。

未完了Human work unit 14件（親groupの受入checkboxは別集計）:

| Issue | 移行管理ID | 旧WBS ID |
|---:|---|---|
| #26 | `MIG-PUZZLE-VERIFY-HUMAN-001` | `WBS-001-01203`, `WBS-001-01204` |
| #28 | `MIG-BGM-HUMAN-CREATE-001` | `WBS-001-01608`, `WBS-001-01609`, `WBS-001-01610` |
| #29 | `MIG-BGM-HUMAN-REVIEW-001` | `WBS-001-01611` |
| #31 | `MIG-BGM-HUMAN-LISTEN-001` | `WBS-001-01612` |
| #32 | `MIG-MUSIC-ARRANGEMENT-LISTEN-001` | `WBS-001-01740` |
| #33 | `MIG-MUSIC-STRUCTURE-LISTEN-001` | `WBS-001-01746` |
| #35 | `MIG-MUSIC-FULLSONG-LISTEN-001` | `WBS-001-01753` |
| #37 | `MIG-MUSIC-ROM-LAYOUT-LISTEN-001` | `WBS-001-01760` |
| #38 | `MIG-MUSIC-TEMPO-RETEST-001` | `WBS-001-01768` |
| #39 | `MIG-MUSIC-16SEC-LISTEN-001` | `WBS-001-01771` |
| #45 | `MIG-RELEASE-FLASHCART-001` | `WBS-001-01661` |

#27 Codex support and #30 Codex integration are separate Codex-owned units; #38/#39 group acceptance items are additional parent acceptance, not part of the 14 Human task work units. The 14-item/11-Issue registration summary is retained without marking these items complete.

既存Maple Leaf Rag評価: `WBS-001-01771`に現行ROM SHA-256 `82773f4ac58a4f676110feb72eeb29e0208c0795a4c46ca213be1ce2f14bfd3f`、SameBoyでの既存Human結果（8–9秒G#6反復、12–13秒G#5反復、クリック/音切れ/tempo/loopはOK、6–7秒bridgeはNG、+12半音比較は現行より違和感が大きく不採用）を保持。bridgeの聴感問題は未解決で01771はincomplete。比較ROM/評価は `docs/generated-maple-leaf-rag-bridge-diagnosis.md` と `docs/generated-maple-leaf-rag-16bars-melody-human-evaluation.md` を参照。

BGM責務は #30 曲データ変換・ROM組込みと機械検証、#41 再生イベント接続と機械検証、#31 両実装完了後にHumanが統合ROMを最終試聴、で分離。Maple Leaf Rag等の研究もproduction BGMや切替受入条件にしない。

## 9. 運用文書変更候補・WBS関連記述の分類

このbranch候補ではAGENTS.md、PROJECT.md、README.md、tools/README.md、wbs/README.md、migration planの現行interpretation節、Issue本文差分案、切替検証記録を作成する。候補をwork/mainに反映していない。

| 分類 | 対象と処理 |
|---|---|
| 現行運用として変更候補 | `AGENTS.md`（Issue依頼・開始前確認・担当・Issue進捗・close・Git安全）、`PROJECT.md`（正本/固定パズル判断/branch）、`README.md`（Issue開発管理と旧WBS履歴の分離）、`tools/README.md`（validator/generatorの履歴監査用途とHuman記録の履歴性） |
| 過去履歴として保持 | `docs/wbs-migration-report.md`、`docs/wbs-github-issues-migration-plan.md`の設計段階記録、`docs/wbs-github-issues-issue-candidates.md`の承認前候補・レビュー履歴、`docs/wbs-github-issues-registration-verification.md`、`docs/wbs-github-issues-branch-alignment.md`、`reports/wbs-github-issues-migration-ledger.csv` |
| 旧WBSへの参照として保持 | `wbs/tasks/*.md`全773件、`wbs/schema.md`、`reports/wbs.md`、移行対応表。ID・状態・担当・Human結果・完了条件・SHA固定リンクを変更しない |
| 詳細仕様で変更不要 | `docs/*.md`のゲーム/system/sound/graphics/JSON仕様、音楽研究、Human評価、変換・ROM検証記録。移行管理のみを理由に本文変更しない |
| 追加判断・維持対象 | `tools/validate_wbs.py`、`tools/generate_wbs_markdown.py`、WBS関連2 tests、Makefile、`.github/workflows/maple-leaf-rag-rom.yml`。validator/generatorは残す。MakefileにWBS実行はなく、現行workflowもWBSを参照しない。テストとworkflowを削除・除外しない。変更が必要なら依存・影響・代替検証を提示し別承認を得る |

全repoのWBS関連文字列を検索し、一般置換をしていない。`tools/README.md`の音楽確認手順にある「WBSを完了しない」記述は当時のHuman判定記録として残し、切替後は該当Issueの進捗を参照する旨を注記した。

## 10. main/workの運用整合案（2026-12-01旧案・履歴）

Issue #5承認方針に合わせ、workはCodexの通常開発・実装/仕様/test/開発文書の基準と公開候補元、mainはdefault・公開/release用としてAGENTS/PROJECT/README候補を整合した。

| 案 | 評価 |
|---|---|
| A: workだけ更新し、毎作業時にworkのAGENTSを読む | 既存Codex作業基準と一致するが、default mainの旧AGENTS/PROJECT/READMEを新sessionが読める。作業開始branchがworkに確実にpinされる仕組みはこの調査では確認できず、単独対策として不十分 |
| B: 切替時にmainにも承認済み運用文書を反映 | default branchの誤運用を抑える最も直接的な案。mainは公開/release用のため、PR review、Pages/Actions/release影響、branch protectionを直前に再確認し、main反映は別途明示承認を得る |
| C: mainのbootstrap guardだけ更新 | mainから開始したsessionにwork文書の確認を促す小さいguardを置く案。Guard自体のmain反映承認が必要で、運用文書の不整合を残し、branch/commit確認の誤り余地も残す |

**推奨:** B。正式切替は、workへ候補を通常commit/fast-forward反映する承認に加え、mainの公開影響を確認し別途承認された通常PR/fast-forwardによる運用文書整合が終わるまで進捗更新を再開しない。Phase Aのcandidate-only pushは運用変更反映とは区別する。現在GitHub `main=ada211e…`、`work=7de95ec…`、default `main`。Repository metadataには`has_pages=false`と記録、現行の唯一workflowは`.github/workflows/maple-leaf-rag-rom.yml`でpush path対象は既存音楽source/toolのみ。今回の候補変更対象はそのpath filterに該当せず、workflow run、Pages、Releaseを起動しない。main protection/Actions権限はIssue #5検証時にGitHub API 403で未確認のためPhase B直前に再確認する。

## 11. WBS履歴化候補

基本案は `wbs/tasks/*.md`、`wbs/schema.md`、`reports/wbs.md`を同じpathで保持し、cutover成立時の内容で固定。物理移動・削除・圧縮なし。`wbs/README.md`はこの候補の案内文書であり、正式切替未成立・切替日時/反映SHA未確定を明記。完了642、未完了131の参照、Human証跡、migration table/ledgerの履歴用途、validator/generatorの監査用途を記載した。

## 12. WBSツール・テスト・CI

通常Issue進捗のためのWBS更新・一覧生成・validator実行を外す候補とし、ツール・テスト・CIそのものは廃止しない。`Makefile`はゲームbuild/runのみでWBS taskなし。`.github/workflows/maple-leaf-rag-rom.yml`はMaple Leaf Rag artifact buildで、WBS validator/generatorを呼ばない。`tests/test_validate_wbs.py`と`tests/test_generate_wbs_markdown.py`を標準testに残す。既存CI構成の変更はなし。

## 13. Issue #9〜#46本文38件の変更案とPhase B安全手順（v1・履歴）

[`reports/wbs-github-issues-cutover-issue-body-diffs.md`](../reports/wbs-github-issues-cutover-issue-body-diffs.md)に38件すべての変更前後unified diff、変更前後body SHA-256、タイトルを記録。変更候補は冒頭の登録時状態を履歴として明示し、切替後にGitHub Issuesが唯一の進捗正本になる案内とIssue #7成立記録参照を追加する。migration tracking ID、登録時点のOpen状態記録、旧WBS source SHA/link、checklist、担当、label、受入条件、Human条件、証跡は維持。残る本文はbyte-for-byte保持する案。live #9〜#46は更新していない。

Phase Bで実施する場合:

1. 承認された対象番号・現在body SHA-256・issue number・migration ID・approved diff hashの38件固定リストを保存する。
2. 各変更前本文を不変snapshotへ保存し、全body hash・Issue状態・コメント数・labels・assignees・parent/dependenciesを再取得する。
3. 現在body SHAが承認diffの変更前SHAと一致するIssueのみ一件ずつ更新する。一致しなければ停止して差分再承認する。
4. 逐次更新し、各応答後すぐ個別GETで本文・hash・state・metadataを照合する。直前の結果を記録するまで次Issueへ進まない。
5. 台帳に対象総数、成功番号、次の番号、変更前後hash、API response、GET、開始/完了日時を記録し、中断位置を永続化する。
6. 再実行時はGET本文が承認済みのafter hashならskipし、before hashなら未更新として実行し、どちらでもなければ停止。重複コメントを作らない。
7. 部分成功ではfreezeを維持。更新済み/未更新/不一致を一覧化し、承認された同じ差分の継続かforward correctionを行う。更新済みIssueを削除/closeしない。
8. 38件全てのafter hash、state、metadata、旧ID・checklist・Human証跡・グラフを再取得して照合し、成功記録を追加。全件成立記録と再開時刻を確定するまで進捗更新を許可しない。

## 14. 正式切替プロトコル（2026-12-01案・履歴）

A. **切替準備完了:** WBSと対象Issue freeze。最終WBS SHA/manifest、全Issue snapshot、対応表/ledger hash、親子・依存/Human条件、候補文書test、38本文差分を固定。直前再取得で予期しない更新0を確認。

B. **ユーザー承認:** 運用文書候補SHA、WBS最終SHA/manifest、mapping SHA、ledger、WBS path保持方式、38 Issue本文差分、main/work運用、切替成立条件、復旧手順、公開影響、反映先branchを示し、明示切替承認を受ける。main反映には公開影響確認後の別途承認も受ける。

C. **正式反映:** 承認済み文書を承認branchへ通常commit/fast-forward。PR/ref更新の直前にmain/work/candidate actual SHA、branch rules、Actions/Pages/Release影響を確認。文書反映後、38 IssueをPhase B安全手順で逐次更新し、各更新後GET。Git refとIssue API更新をatomicとは仮定しない。

D. **切替成立:** 文書だけでは成立しない。文書反映、38 Issue更新、snapshot/graph/checklist/Human条件/証跡の再取得監査、WBS manifest不変性、Issue #7成立記録がすべて確定してから唯一の進捗正本をGitHub Issuesと宣言する。部分成功中はfreeze。

E. **進捗更新再開:** 成立記録確定後の実時刻UTCを記録してから更新を許可する。成立日時と最初のゲーム開発作業日時は別々に記録する。

F. **切替後監査:** Issue #8が独立して最終監査とユーザー受入を実施。Issue #1のCloseは親固有受入と別判断。

## 15. 切替成立記録様式

Issue #7の専用コメントまたは後続verification commitに、最低限次のfieldを記録する。運用文書commit自身には自己SHAを入れず、後続commitまたはIssue commentから確定参照する。

```text
status: CUTOVER COMPLETE (Phase B only; leave blank until actually complete)
cutover_at_utc:
repository:
target_branch:
actual_branch_sha_after_document_reflection:
operating_document_commit_sha:
wbs_final_commit_sha:
wbs_task_manifest_algorithm: path + NUL + file SHA-256 hex + newline
wbs_task_manifest_sha256:
wbs_schema_sha256:
wbs_report_sha256:
mapping_commit_sha:
mapping_blob_sha:
mapping_file_sha256:
registration_ledger_commit/blob/file_sha256:
github_api_snapshot_at_utc:
issue_pages_and_count:
issue_open_closed_pr_counts:
parent_edge_audit:
blocked_by_and_blocking_edge_audit:
human_conditions_and_existing_evidence_audit:
incomplete_human_work_units_and_issue_numbers:
validation_and_test_results:
user_approval_permalink:
issue_body_batch_before_after_hashes:
progress_updates_resume_at_utc:
first_game_development_work_at_utc: (record later, not inferred from resume time)
```

成立日時、反映SHA、再開時刻を先に推測記載しない。`operating_document_commit_sha`はそのcommit作成後、後続記録で確定する。

## 16. 中断・ロールバック・復旧

**切替前の問題:** WBSを正本のまま維持。該当差分、承認基準との差、freeze状態、再開条件を報告する。

**途中障害:** 現在main/work/candidate SHA、反映済み文書、更新済み/未更新Issue、変更前後本文/hash、comments/state/graph、正本、freezeを確認。部分成功ではゲーム進捗更新を再開しない。再開は差分と手順のユーザー判断後のみ。

**切替後の重大障害:**

1. 進捗更新停止と新たなfreezeを宣言。
2. 全Issue本文/state/comments/assignees/labels/parent/dependenciesを保存する。
3. 切替後に生成した作業・進捗・証跡をIssue/commitから抽出する。
4. WBS最終snapshotと照合する。
5. 分割・統合で直接WBSへ戻せない情報を特定する。
6. 情報を失わないforward recovery案を作成する。
7. ユーザー承認後、通常commitまたは承認済みIssue修正で実施する。
8. 正本・対応関係・進捗・証跡を再検証し、停止解除を記録する。

旧WBSへ単純復帰しない。force push、reset --hard、rebase等の履歴巻戻しは行わない。安全な復旧を確かめられない場合はデータを保全して判断を待つ。

## 17. Phase A候補の検証結果

- WBS validator: `python3 tools/validate_wbs.py` — PASS、0 errors/0 warnings。
- WBS generator: `python3 tools/generate_wbs_markdown.py` — PASS。`reports/wbs.md` before/after SHA-256 `b18e814162b176a8dc5368bfa046d5cb8bca2725a42e4c6114eb8747ca734106`。
- mapping CSV: 83 columns / 773 data rows / unique ID 773 / work metadata parity errors 0 / 未完了IDの移行先、実URL、checklist識別子、Issue本文との同一性、親子、依存のerror 0。完了済み`WBS-001-01755`の重複見出し要約に関する2セルの制限は§7に別記。
- GitHub Issues: 46 total, 42 Open / 4 Closed, PR 0; body/comments/relationships snapshot saved. Formal parent edges 38 (migration 6 + game 32), dependency edges 40 (migration 3 + game 37), bidirectional GET match.
- registration ledger: 190 data rows, stable IDs 38, each five processing states once.
- standard test fixtures: tools/READMEの既存JSON→ASM/SFX手順でBGM JSON 5個とcursor SFX fixtureを`obj/`に生成（Git管理対象外）。`python3 -m unittest discover -s tests`: 387 tests OK、1 skipped。テストやassertionを削除・緩和していない。
- `git diff --check`: 候補完成後に再実施。generator追跡済み一覧不変。
- games source, specs, test source, music assets: Phase A候補差分では変更対象なし。追加/更新したのは運用文書・WBS案内・migration plan interpretation・snapshot・body diff report。

## 18. 成果物・freeze終了状態

Phase A候補ファイル:

- `AGENTS.md`
- `PROJECT.md`
- `README.md`
- `tools/README.md`
- `wbs/README.md`
- `docs/wbs-github-issues-migration-plan.md`
- `docs/wbs-github-issues-cutover-verification.md`（本記録）
- `reports/wbs-github-issues-cutover-snapshot.json`
- `reports/wbs-github-issues-cutover-issue-body-diffs.md`

最後のcandidate commit SHAとfile SHA-256一覧はcommit後に確定し、Issue #1/#7報告commentから参照する。Issue #9〜#46本文は未更新。main/workは未更新。Issue #7はOpenで、切替承認・正式反映・切替成立・進捗更新再開checklistは未完了。

**Phase A freeze継続条件:** ユーザーの正式切替可否判断、Phase B全件成功、Issue #7成立記録確定、再開時刻記録まではfreeze維持。予期しない変更を検知した場合は候補作成を停止し、差分・影響・正本・中断箇所・再開条件を提示する。

## 19. Phase A初回版の残存リスク・ユーザー承認事項（履歴）

1. この候補はPhase Aであり、切替成立ではない。
2. mainはdefaultで、旧運用文書が残る。推奨Bのmain運用文書反映は公開影響・branch protectionを再確認し、別途承認を得るまで実施しない。
3. main protection/Actions permissionの状態はAPI権限により未確認。Phase B直前に確認する。
4. Issue本文の直接permalinkは切替成立コメントの作成後に確定する。Phase A差分には安定Issue #7 threadを記載。
5. GitHubのGit ref更新と38 Issue本文変更はatomicでなく、逐次GET・freeze・中断台帳が必要。
6. WBS、mapping、registration ledgerの履歴を現行進捗と同期しない。

ユーザーが決める項目: 運用文書変更候補SHA、最終WBS SHA/manifest、mapping/ledger hash、同pathでのWBS履歴化、38件body diff、main/work役割とmain反映の別承認、成立条件、issue updateの一件ずつの反映方法、復旧計画、正式切替を進めるか。Phase Bの前に、完了済み`WBS-001-01755`で対応表の単一欄が重複した二つ目の節を表現していない既存差分を、履歴要約の例外として受容するか、別監査・再承認を先に行うか判断する。承認なくWBSや対応表を推測で修正しない。

## 20. 2026-12-02改訂Phase B手順・main反映案

この節は当時のPhase A設計時点で§10・§14の2026-12-01 main/work案を置き換えた記録です。その時点ではWBS-001-01755の例外は未承認でしたが、後続の§24 Phase B1でユーザー受容が記録されており、本節の保留状態を置き換えます。

1. freezeを維持し、GitHubからmain/work/candidate、全Issue本文・状態・コメント・assignee/label、全ページ、Sub-issue/blocked-by/blocking、WBS最終manifest、mapping/ledger SHA-256を再取得する。予期しない進捗変更があれば停止し、差分と再開条件を示す。
2. 最終candidate SHAとmain/work/previous Phase A SHAの履歴関係・diffを固定する。承認済みWBS task manifest `ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`、mapping、ledgerを照合し、既知01755 summary差を例外として明示する。
3. ユーザーから最終candidate SHA、運用文書、WBS固定方式、mapping/ledger、全Issue本文diff、01755例外の扱い、main一本化、ROM/Web境界、成立/再開条件、復旧案に対する明示承認を受ける。main正式反映は別途明示承認を得る。
4. GitHub実SHAを再取得してmain/work/candidateのadvanceを調べる。最終候補がmainからfast-forward可能であり、main・work・前候補の全履歴/成果を含むことを検証する。workへcandidateを反映することは要求しない。
5. mainへのPRが必須なら現在のrules/branch protectionと必要reviewを確認して承認済み手順に従う。直近APIではbranch一覧の`protected=false`、rulesets空だったが、branch-protection detail APIは権限不足403であるため、mainへの反映前に十分な権限で確認する。Pages、Actions、Release影響も再確認する。
6. ユーザーが承認した候補SHAをmainへ通常fast-forwardまたはbranch rulesに従ったPRで反映する。force push、rebase、amend、未承認のmerge/squash構造変更をしない。必要な検証を実施し、mainの実SHAをGETする。
7. 承認済みIssue本文差分だけを逐次更新する。対象番号・before hash・after hash・本文を固定し、before hashが一致するものだけ一件ずつ更新、応答ごとにGET。既にafter hashならskip、不一致なら停止。成功位置・残り番号・旧新hash・API結果を永続記録する。ラベル/state/assignee/parent/dependenciesを更新しない。
8. 一部更新後に障害があればfreezeを維持し、更新済み/未更新/差分不一致を列挙する。再開には同じ承認済みdiffの継続か修正案に対する判断を得る。ref更新とIssue更新は単一transactionとみなさない。
9. 全Issue本文・状態・コメント・担当・関係を再GETし、38件・#4の適用範囲、WBS ID/checklist/Human/証跡、parent 32辺/dependency 37辺（移行管理辺は別計上）、#4部分重複、WBS manifest、mapping/ledgerを再監査する。
10. 後続コメントまたは後続commitにcutover記録を確定する。そこに実UTC、branchとdocument commit SHA、WBS/manifest、mapping commit/blob/hash、ledger参照、API snapshot/count/graph、Human条件・既存証跡、未完了Human一覧、検証結果、ユーザー承認permalink、Issue本文batch hashを保存する。文書commit自身に自己SHAを書かない。
11. すべてが検証され成立記録が確定した時点でGitHub Issuesを唯一の進捗正本と宣言する。実際の進捗更新再開日時を記録してからmain通常開発を再開する。成立日時と最初のゲーム作業日時を別にする。
12. Issue #8で独立した監査とユーザー受入を行う。#1のCloseは親固有判断として切り離す。Issue #4実装/Pages公開とROM Releaseは切替成立条件に含めない。

## 21. work廃止の順序とIssue #8への引継ぎ

- **履歴統合:** 最新main/work/candidate SHAとwork固有commitを取得。候補が旧main, 旧work, Phase A前候補の全履歴/成果を含むこと、mainからfast-forwardできることを検証する。
- **切替:** 承認済みcandidateをmainへ反映し、Issue切替を成立させる。workを候補SHAへ揃える必要はない。
- **依存解消:** AGENTS/PROJECT/README/tools/WBS案内、全Issue、Workflow、script/config、開発・Release手順、Codex作業環境で現行work依存を調べる。歴史上のcommit/path参照は残す。
- **Issue #8監査:** workの成果がmainから到達可能、main運用文書が最新、Issuesのみが進捗正本、現行運用がworkに依存しない、Web開発版/正式ROM方針が整合、main pushがROM releaseでない、01755例外の承認/追跡、work削除前のlocal未commit・unpush commit・worktree・参照・protection確認を監査する。
- **削除:** Issue #8の受入と明示的ユーザー承認後、別変更として検討する。GitHub remote reachabilityだけでlocal-only成果がないとは仮定しない。今回はworkの更新停止・削除やprotection変更をしない。

## 22. 検証環境・Push安全性の現在確認

最新候補のdiff確認では、mainから追加する差分を運用文書・計画・検証/issue proposal/snapshotのみとし、WBS・ゲーム実装・詳細仕様・音楽資産・test sourceを変更しないことを確認した。候補push前に `.github/workflows/maple-leaf-rag-rom.yml` のpathsと候補pathを再照合し、既存artifact workflowが音楽比較ROM生成用で、Web/正式ROM配信とは独立と確認した。candidate pushはpath条件に一致せず、公開環境を変更しない。Pagesは無効。最終pushのGitHub SHAとWorkflow run有無はpush後に再取得し、Issue #1/#7報告に記録する。

## 23. Phase A最終候補の再照合・検証（2026-12-02、履歴）

この節はPhase B1のユーザー例外受容前に取得した状態の記録です。最新の受容・B1結果は後続の§24を参照してください。

### GitHub状態とfreeze

作業中にGitHub APIからall-state Issue一覧、46件すべてのcomment endpoint、46件すべてのblocked-by/blocking endpoint、Sub-issue parent 10件を再取得した。初回候補snapshot以降、Issue本文・state・updated_at・comment ID/body・正式関係に差分なし。全46件（PR 0）、Open42/Closed4、parent38辺、blocked-by40辺、reverse blocking40辺。Issue #1/#4/#7/#8/#9〜#46 Open、#2/#3/#5/#6 completed。Issue #7のfreeze開始日時は既存記録どおり2026-12-01 22:19:44 UTCで、freeze解除・切替承認・進捗再開は未実施。

GitHub refsの再確認値はmain `ada211e852e33d76a3cce5595a66b4bcbe4c304f`、work `7de95ecedea15b74c6c58d0dd86f591a75b03b53`、`codex/issue-5-integration` `ada211e852e33d76a3cce5595a66b4bcbe4c304f`、今回作業開始candidate `ed04e63921d896cb6c188a0fba3c6939deded2b4`。`main`はworkとPhase A候補のancestorで、workは今回候補のancestor。main...work履歴差は0/157 commits、main...candidateは0/158。mainからcandidateはfast-forward可能。

`git diff --name-status origin/main..HEAD`は14ファイルで、AGENTS/PROJECT/README/tools、WBS移行計画/候補本文/登録検証、Phase A検証/body diff/snapshot/WBS manifest、mapping/ledger、wbs/READMEに限定される。WBS task、schema、生成WBS一覧、ゲーム実装、詳細仕様、test source、音楽資産、Actions workflowに差分なし。候補SHAまでのmain tree差分は移行・運用・監査成果物のみ。

Repository API: default branch main、Pages無効、試験用prerelease Release 2件、正式安定版Releaseなし。branch listの各branch `protected:false`、rulesets APIは空。branch-protection detailは権限不足403のため設定詳細を確認できず、Actions environment approvalも確認できていない。main正式反映前に要再取得。

### WBS・mapping・ledger固定値の再確認

- 承認済みWBS基準SHA `051282e0a28a69c07f7295579cbee37959c73506`、773 task manifest SHA-256 `ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`。773 task fileとmanifestを再比較し、全件一致。773 ID、complete642/incomplete131、group128/task645、incomplete group/task21/110、Codex/Human100/10。
- WBS validator `errors=0 warnings=0`。generator成功し、`reports/wbs.md` before/after SHA-256は両方`b18e814162b176a8dc5368bfa046d5cb8bca2725a42e4c6114eb8747ca734106`。tracked WBS一覧の変更なし。
- mapping: 83 columns/773行/773 unique ID、完了642 IDに実Issueなし、未完了131 IDの全実Issue番号/URL/checklist tokenが最新snapshotの実体に一致。未完了task110→115作業単位、group21→21固有受入token。5分割ID、#4部分重複、parent/依存・担当・旧WBS hash参照は維持。
- mapping Git情報: last-touch commit `7c3a7a7ddd9835fa23875dbe25f57fc1e8f694f5`、blob `bd937ca64e46847cf8da1fd3f882c2d76b5729f5`、SHA-256 `ecb411444143b7df307089970cbea8f6643bc3f7f38798d290cc2561688ef879`。
- ledger: 190 rows、38 stable IDs、`intent`/`post-response`/`verified`/`relations-verified`/`mapping-synced`各38行、各IDに各状態1件。last commit `7de95ecedea15b74c6c58d0dd86f591a75b03b53`、blob `3712e6e7f38ca183454ab78bb72b2f8f100133d1`、SHA-256 `8c344ec00cd931002ea24062112be8216c6cc5e7de126d1b5cdde838a04ae521`。どちらも今回変更していない。
- WBS-001-01755はcomplete履歴。原本SHA-256 `a49a2314ead2d3a67340feda5c2043e68b0eedb9143cd9b15bf702e740789f94`。2つの重複heading後半を対応表の単一要約欄が表現しない例外はそのまま記録した。完全一致とは扱わず、原本/mappingは無断修正せず、完了Issue化せず、ユーザー受容とIssue #8監査に引き継ぐ。未完了131 ID漏れではない。

### Issue本文案とHuman条件

- 2026-12-02 snapshot内のbodyを元に#9〜#46の38件と別対象#4を適用案として生成。全件のbefore/after body SHA-256、差分全文、proposed body machine JSONを保存。latest API GETでsnapshot source body/state/updated_at一致、全件comment body/ID一致。
- 38件のmigration ID、WBS IDs、承認WBS SHA、checklist識別子、checkbox数、本文中の担当/Human/evidence、実親・依存記述を維持。#14/#43/#44/#45/#46へROM/Web境界の段落だけを追加。#4は固定ROM・emulator比較・入力UI・iPhone/PC操作・表示比率・音声・license・自動/人の検証要件を維持して開発版表記・provenance・stale run対策を提案。
- #9〜#46のライブ本文は更新なし。Issue #4本文、state、正式親子・依存も更新なし。新ROM配布Issueは本文候補のみで、実Issue/安定ID/親子/依存を登録していない。
- 未完了Human作業14単位、Human関係Issue11件を保持。新しい作曲/試聴/GUI/実機確認を依頼していない。#30変換/ROM組込み、#41再生イベント/機械検証、#31両実装後Human試聴を維持。

### 検証実行結果

- `python3 tools/validate_wbs.py`: PASS、0 errors/0 warnings。
- `python3 tools/generate_wbs_markdown.py`: PASS、tracked `reports/wbs.md` SHA不変。
- `python3 -m unittest discover -s tests`: 387 tests OK、1 skipped（実行時間2.518秒）。test削除・緩和なし。
- 変更Markdown相対link: 42件を走査、missing 0。
- `git diff --check`: report内のbody差分にある原文のMarkdown hard-break spacesを`␠`で可視化した後PASS。
- machine cross-check: mapping→live issue番号/URL/stable ID/checklist token errors 0、ledger全段階一致、773 task manifest一致、official relationship count一致。

### 候補pushとfreeze継続

push前に再取得した唯一のworkflow `.github/workflows/maple-leaf-rag-rom.yml`は`workflow_dispatch`と限定path pushで起動するMaple Leaf Rag比較ROM artifact buildです。今回の変更pathはすべてpaths条件外で、Web/Release deploy workflowではありません。main/work/codex/issue-5-integration、Pages、Release、default branch、branch settingsは変更しません。新candidate push後のWorkflow run 0とGitHub上candidate SHAは、Issue #1/#7の報告commentに記録します。

freezeは継続中です。許可範囲はmain/ROM方針候補の文書化、全件照合、検証、移行管理Issue #1/#7報告、ユーザーレビュー。解除条件はPhase Aユーザーレビュー後の別途明示切替承認、Phase B全反映・全件検証・成立記録確定・実際の再開時刻記録。中断/部分成功/予期しない進捗変更ではWBSを正本のまま維持しfreezeを継続します。

## 24. Phase B1最終修正・正式反映承認待ち（2026-12-02）

### 範囲と承認境界

Phase B1は残存する軽微な記述修正、全件の再照合、本文39件の最終案、検証、candidate branchへの通常commit/push、#1/#7への結果報告までです。新しい候補SHAと差分への明示承認が得られるまではPhase B2へ進みません。B1ではmain/work/live開発Issue本文/Pages/Workflow/Releaseを更新せず、正本切替・成立記録・進捗再開も実施しません。現在の進捗正本はWBSです。

### 作業基準・freeze

- 隔離clone: `/tmp/pocket-sweeper-issue7-cutover`。共有checkout `/workspace/pocket-sweeper` は変更していません。作業開始時のcandidate local HEAD・GitHub実SHAは `fe4525b79a4e0f284315b4f0d857b560966c2682`、branch `codex/issue-7-cutover`、working tree clean。
- 作業開始時のGitHub API ref: `main=ada211e852e33d76a3cce5595a66b4bcbe4c304f`、`work=7de95ecedea15b74c6c58d0dd86f591a75b03b53`、`codex/issue-5-integration=ada211e852e33d76a3cce5595a66b4bcbe4c304f`、`codex/issue-7-cutover=fe4525b79a4e0f284315b4f0d857b560966c2682`。local HEAD、remote-tracking ref、APIのGitHub実SHAを個別に確認した。
- freeze開始記録は[Issue #7のcomment](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7327644842)、日時は `2026-12-01 22:19:44 UTC`。開始日時を変更せず継続中。対象はWBS、開発/研究Issue進捗、実装・仕様・音楽研究、Human結果反映。今回の候補資料、照合、検証と移行管理報告を許可範囲とした。
- 解除条件はB2の承認済み反映、全Issue更新後GET、WBS/関係/Human証跡監査、成立記録確定、進捗再開日時の記録とGET確認が全て成功すること。部分成功、hash不一致、予期しない進捗更新、必須検証失敗では現行正本WBSを維持しfreezeを継続する。

### GitHub Issue snapshot（2026-12-02 02:39 UTC）

2026-12-02 02:39 UTC時点で全state issue APIのページを再取得し、PRを除外して46件を照合した。Issue 46件、Open 42件、Closed 4件、PR 0件。Closedは#2/#3/#5/#6、他42件はOpen。保存snapshotとの比較で本文SHA-256、title、state、assignee、label、parent、dependencyは差分なし。updated_atの差は前回Phase A報告後の許可済み#1/#7報告commentのみ（#1 comment ID 7330895104、#7 comment ID 7330918814）。前回再取得した全46件のcomment履歴、formal Sub-issue/blocked-by/blocking endpointも再照合し、これら二つ以外に予期しない差はなかった。#7 checklistはfreeze項目だけ `[x]`、最終照合/明示承認・正式反映/成立記録・Issue運用開始/再開日時は `[ ]` のまま。開発/研究Issueの親子32辺・必須依存37辺、移行管理を含む親子38辺・全依存40辺を維持している。issue graphはPhase B1で変更していない。

### 01755履歴要約差の承認

ユーザーは本Phase B指示で、WBS-001-01755の履歴要約差に「問題ありません」と回答した。この回答を履歴要約上の例外受容として記録し、同じ判断を再要求しない。固定原本は[承認済みWBS上のWBS-001-01755](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01755.md)、file SHA-256は `a49a2314ead2d3a67340feda5c2043e68b0eedb9143cd9b15bf702e740789f94`。

原本では「作業内容」「入力」の見出しが各2回ある。移行対応表の単一要約欄は各前半のみを保持し、後半2節を再現していない。詳細・確認結果・証跡は固定原本で保持される。対象は完了済み1 IDの履歴要約欄だけで、未完了131 IDの移行漏れではない。WBS原本・mappingは変更せず、完了済み項目を新規Issue化しない。したがって「全件完全一致」とは記録しない。Issue #7のこの報告commentの実permalinkを受容証跡として記録し、Issue #8監査へ引き継ぐ。

### WBS・対応表・登録台帳の固定値

- 承認済みWBS基準SHA: `051282e0a28a69c07f7295579cbee37959c73506`。
- 773 task Markdownのpath+SHA-256 manifest: `ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`。
- 775対象ファイル全体manifest: [`reports/wbs-github-issues-cutover-wbs-manifest.txt`](../reports/wbs-github-issues-cutover-wbs-manifest.txt)、file SHA-256 `b5a2a13940d295e9c939d0d1a17a1463677c01dba01142d6f436d4575af57330`。
- 生成一覧`reports/wbs.md` SHA-256: `b18e814162b176a8dc5368bfa046d5cb8bca2725a42e4c6114eb8747ca734106`。
- 集計: 全773 / 完了642 / 未完了131 / group128 / task645 / 未完了group21 / 未完了task110（Codex100/Human10）/ task作業単位115 / Human作業14 / Human関係Issue11。
- mapping: 83列・773行・一意ID773。commit `7c3a7a7ddd9835fa23875dbe25f57fc1e8f694f5`、blob `bd937ca64e46847cf8da1fd3f882c2d76b5729f5`、SHA-256 `ecb411444143b7df307089970cbea8f6643bc3f7f38798d290cc2561688ef879`。
- ledger: 190行・安定移行ID38件・5段階処理各38行。commit `7de95ecedea15b74c6c58d0dd86f591a75b03b53`、blob `3712e6e7f38ca183454ab78bb72b2f8f100133d1`、SHA-256 `8c344ec00cd931002ea24062112be8216c6cc5e7de126d1b5cdde838a04ae521`。
- WBS tasks、schema、reports/wbs.md、mapping、ledgerはB1の編集対象外。WBS基準とgenerator再実行後の一覧manifestを最終検証後に更新する。分割ID、`WBS-001-01769`〜`01772`、WBS-001-01684、Human条件・既存証跡は従前どおり保持する。

### 運用文書とIssue本文39件

現行運用文書ではbranch上に候補が存在することを適用条件から除いた。共通適用条件は「Issue #7に正本切替成立記録と実際の進捗更新再開日時が記録された時点からGitHub Issuesを唯一の進捗正本、mainを通常開発基準とする。それまではWBS正本とfreezeを維持する」。Phase A検証内容は当時の履歴として残し、後続のB1節が新しい状態を上書きする。

Issue本文案はv1/v2を履歴として保持し、v3を作成した。対象は#4と#9〜#46の39件。v3 JSONは全件の変更前後全文、stable migration ID（#4は該当なし）、before/after SHA-256、unified diff、理由、参照snapshot、生成日時を含む。v3 JSON SHA-256は `ad8206509cff82e697b51240038d84a511c946486b0ac6694f0332e68e2d2032`、before/after hash file SHA-256は `bb5c26de7fc09f1c437cc73f99bb8004e8531cc4f36587f0dc4fe321547865ea`。現行本文のbefore hashはB1開始時に取得したGitHub API全件snapshotと照合した。checkbox・WBS ID・MIG ID・承認済みSHAリンク・担当/Human/evidence・受入条件・formal parent/dependency記述を保持する。#4はWeb開発版要件と未実装/Pages無効の状態を、#14/#43/#44/#45/#46は正式ROMのscope/test/実機/受入/README境界を現行方針として記載。ライブ39件本文は更新していない。

正式ROM配布用Issue案は新規作業 `NEW-ROM-DISTRIBUTION-001` として記録した。親候補#14、必須blocked-by候補#44と#46、#45は#44の先行Issueなので直接依存を重複させない。#45の判断完了と実機確認必須化は別の判断であり、実機要否は承認済みtest plan/ユーザー判断による。この新規作業は旧WBS38件、mapping773 ID、ledger190行、切替成功条件に含めず、Issue番号を推測せず、切替成立後に別途承認を得て登録する。

### main一本化、Web/ROM、work廃止、GitHub設定

Issue #5のwork開発/main公開方針は当時の完了済み承認記録として保持し、今回のユーザー決定により切替後はmainを唯一の恒常的開発基準とする。Issue #5はClosedのままでReopenしない。Web版はPagesの開発版、正式リリース版はGame Boy ROMをGitHub Releasesから明示承認後に配布する案。main pushは正式ROM公開承認ではない。Issue #4とROM releaseは正本切替条件ではない。

workの廃止はmainへの履歴統合確認→承認済み候補のmain反映/正本切替→現行運用上のwork参照解消→Issue #8独立監査→ユーザー明示承認後の削除検討の順とする。今回workを変更・削除しない。

GitHub APIではdefault branch `main`、Pages無効、branch objectは各branch `protected=false`/protection disabled、rulesets `[]`、test用prerelease 2件を確認。正式安定版Releaseは確認されていない。`branches/main/protection` は403 `Resource not accessible by integration`、Actions permissions endpointはconnectorで取得不可、environment approvalsも未確認。403や権限不足を「保護なし」と解釈せず、main反映前に管理者権限で再確認する。既存の唯一のworkflow `.github/workflows/maple-leaf-rag-rom.yml` はMaple Leaf Rag比較ROMのartifact生成用で、push pathは音楽関連に限定される。B1のpath差分は対象外。workflow runがないことをCI成功とはしない。

### テスト・変更範囲・最終結果

B1追加差分は最新Phase A candidate `fe4525b79a4e0f284315b4f0d857b560966c2682`への通常commitに限定する。mainからcandidateへの完全差分にはIssue #6承認済みWBS/移行証跡も含まれるが、B1追加差分にはゲーム実装、詳細仕様、音楽資産、WBS原本、テスト、Makefile、Actions、mapping、ledgerの変更を含めない。main/work双方の履歴と前Phase A candidateを保持し、mainからfast-forward可能なcommit構造を維持する。force push、rebase、amend、reset、clean、main/work更新をしない。

- `python3 tools/validate_wbs.py`: PASS、0 errors/0 warnings.
- `python3 tools/generate_wbs_markdown.py`: PASS。生成後の`reports/wbs.md`はSHA-256 `b18e814162b176a8dc5368bfa046d5cb8bca2725a42e4c6114eb8747ca734106`のまま。
- `python3 -m unittest discover -s tests`: 387 tests OK、1 skipped。testの削除・緩和なし。
- `git diff --check`: PASS。Issue本文差分の末尾空白はdiffレポートで`␠`表示へ変換し、元本文のhashはv3 JSONの生本文で保持。
- 変更文書のrelative link: 9 files/44 linksを検査、missing 0。運用文書のmain/適用条件整合もPASS。
- 775ファイルmanifestは775行、773 task行が各hashと一致。path+NUL+SHA-256 hex+newlineの773 task manifest SHAは `ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`。773 task本文をWBS基準SHA `051282e0a28a69c07f7295579cbee37959c73506` と直接比較し差分0。
- mappingは83 columns/773 rows/773 unique IDs、complete642/incomplete131。ledgerは190 rows、38 IDs、各5段階。file SHAは承認値と一致。
- Issue本文案39件のbefore/after hash、ID token sequence、stable migration ID、checkbox行/状態を機械照合しerrors 0。

Issue graphは全体Sub-issue38辺、全blocked-by40辺（reverse blocking40）、開発/研究分のSub-issue32辺・必須依存37辺で前回全件API照合値と一致し、B1では変更なし。Human作業14単位/関係Issue11件、既存証跡も変更なし。変更ファイルのSHA-256一覧は[`reports/wbs-github-issues-cutover-b1-files-sha256.txt`](../reports/wbs-github-issues-cutover-b1-files-sha256.txt)に保存する（manifest自身のSHAは自己参照を避け、Issue #1/#7報告commentに記録）。B1完了時のcandidate SHA、GitHub上の実SHA、workflow run有無も同commentへ記録し、candidate commit自身に自己SHAを含めない。

### B2承認条件と状態

B2は、ユーザーが候補branchの最終candidate SHA、差分、運用文書、39件すべてのafter hash、WBS固定方式、切替成立・進捗再開条件、復旧方法をレビューし、同じSHAへのmain正式反映と正本切替を明示承認した後だけ開始する。候補・live before hash・main/work SHAが承認後に変われば停止し再承認を得る。main反映後はIssue #4と#9〜#46を一件ずつbefore hash照合→更新→GET→台帳記録し、全件監査、成立記録、再開日時GETまでfreezeを維持する。

B1は正本切替未成立である。#1/#7/#8はOpen、#2/#3/#5/#6はClosedのまま。Issue #7の正式承認・main反映・Issue本文更新・成立記録・進捗再開のcheckboxは未完了のまま維持する。
