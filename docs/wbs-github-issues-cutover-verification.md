# Issue #7 Phase A: 正本切替準備・全件照合記録（候補）

> **Phase A候補・切替未成立。** この記録、AGENTS.md等の候補、WBS履歴案内は `codex/issue-7-cutover` だけにあります。ユーザーの明示切替承認、正式反映、Issue本文38件の更新、切替成立記録の確定、進捗更新再開はいずれも未実施です。作成時点の進捗正本はWBSです。Issue #6受入を切替承認とは扱いません。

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

## 10. main/workの運用整合案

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

## 13. Issue #9〜#46本文38件の変更案とPhase B安全手順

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

## 14. 正式切替プロトコル（Phase B候補）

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

## 19. 残存リスク・ユーザー承認事項

1. この候補はPhase Aであり、切替成立ではない。
2. mainはdefaultで、旧運用文書が残る。推奨Bのmain運用文書反映は公開影響・branch protectionを再確認し、別途承認を得るまで実施しない。
3. main protection/Actions permissionの状態はAPI権限により未確認。Phase B直前に確認する。
4. Issue本文の直接permalinkは切替成立コメントの作成後に確定する。Phase A差分には安定Issue #7 threadを記載。
5. GitHubのGit ref更新と38 Issue本文変更はatomicでなく、逐次GET・freeze・中断台帳が必要。
6. WBS、mapping、registration ledgerの履歴を現行進捗と同期しない。

ユーザーが決める項目: 運用文書変更候補SHA、最終WBS SHA/manifest、mapping/ledger hash、同pathでのWBS履歴化、38件body diff、main/work役割とmain反映の別承認、成立条件、issue updateの一件ずつの反映方法、復旧計画、正式切替を進めるか。Phase Bの前に、完了済み`WBS-001-01755`で対応表の単一欄が重複した二つ目の節を表現していない既存差分を、履歴要約の例外として受容するか、別監査・再承認を先に行うか判断する。承認なくWBSや対応表を推測で修正しない。
