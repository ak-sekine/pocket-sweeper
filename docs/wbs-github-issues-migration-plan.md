# WBS棚卸しとGitHub Issues移行対応表（Issue #2レビュー用）

## 状態と調査基準

- 調査日: 2026-12-01 (UTC)
- 対象リポジトリ: `ak-sekine/pocket-sweeper`
- main: `2a5fbcbc396c38c3ced8983751dd93b4f8583897`
- work: `051282e0a28a69c07f7295579cbee37959c73506`（今回の移行基準SHAとして採用）
- 成果物の反映先: GitHub `work`。validator専用commit SHA: `77d60bd640926d59c748ca2e975c57e59e9d4c75`。計画書・CSVの初回公開commit SHA: `d20c875c1e917f6322009aea7af76e1b5a7ac611`（[初回公開snapshot](https://github.com/ak-sekine/pocket-sweeper/tree/d20c875c1e917f6322009aea7af76e1b5a7ac611)）。これは移行基準SHA `051282e0a28a69c07f7295579cbee37959c73506`と別の成果物公開SHAである。初回push後に計画書参照を追記したcommit `2a26ed600f63c43464c88901a3f89b6fed428c82`もGitHub workで確認済み。main refは`2a5fbcbc396c38c3ced8983751dd93b4f8583897`のまま。
- 共通祖先: `fdad97ff2d0710b79b627a47fcbda1c883ada27a`
- GitHubの`git ls-remote`で両ブランチのSHAを再確認した。ローカル`origin/main`はmainの最新と同期済み。`origin/work`も明示refspecで取得してworkの最新と同期した。
- Issue #1〜#4を作業開始時に再取得した。Open 4件、Closed 0件。開始時点のコメントは全4件0件。投稿後も全件Openであることを再取得した。
- 作業開始時、既存workspaceの未コミット成果物2件を保全しSHA-256を記録した。計画書は`2073ef63724c78539e7b6ded931823b15900c94a36c6b45a488dbdfe1ab340ba`、対応表は`7cc2212622c6e096197d64083e7d9db273af7247fd111577f71544f25c001cc1`。既存workspaceはbranch名`work`だがHEADはmain SHA `2a5fbcbc396c38c3ced8983751dd93b4f8583897`で、2件とも未コミットの変更として残した。作業は別worktreeの`codex/issue-2-work`（起点`051282…`）で進める。
- main/workの全WBS詳細ファイルをPyYAMLで解析した。`reports/wbs.md`だけを根拠にしていない。

## ブランチ構成と差異

両ブランチは分岐している。共通祖先からmainに固有のコミットが2件、workに固有のコミットが8件ある。GitHubの既定ブランチはmainだが、今回の移行元基準・成果反映先にはユーザー指定によりworkを採用した。ローカルの既存branch名だけで反映先を判断せず、`origin/work`のSHAから独立worktreeとbranchを作成した。

main固有コミットは`e43f291 Add WBS GitHub issues migration plan`、`2a5fbcb Clarify WBS migration source references`。work固有コミットは`166fcda Convert approved Maple Leaf Rag melody to GB BGM`、`dd875eb Articulate repeated Maple Leaf Rag melody notes`、`2144358 Record Maple Leaf Rag articulation artifact`、`ab2783e Merge remote-tracking branch 'origin/work' into work`、`b6b361c Diagnose Maple Leaf Rag bridge pitch and add comparison ROM`、`333e391 Record bridge comparison ROM workflow artifact`、`42b69ff Record bridge listening and stabilize WBS validation`、`051282e Validate optional music corpus references consistently`。

work固有の仕様・実装・検証差分は、`docs/json-format.md`、`docs/uge-corpus-test-usage-policy.md`、Maple Leaf Rag関連文書3件、`tools/json_to_uge.py`、`tests/test_json_to_uge.py`、`tests/test_validate_wbs.py`、Maple Leaf Rag関連テスト2件、音楽資産6件、WBS schemaとWBS-001-01684/01769〜01772。`src/`と`Makefile`にbranch間差分はない。Actionsはworkに`.github/workflows/maple-leaf-rag-rom.yml`が1件あり、比較用ROMをartifactとして保存する。GitHub Pagesをdeployするworkflowではなく、Issue #4の実装とも確認されていない。mainには旧版Issue #2計画・CSVが固有コミットに残る。今回のwork成果物はwork基準SHAから別branch上で作成し、CSV内にmain/work両方のスナップショットを保持する。main側ファイル・履歴は変更しない。

| 観点 | main | work |
| --- | --- | --- |
| 実SHA | `2a5fbcbc396c38c3ced8983751dd93b4f8583897` | `051282e0a28a69c07f7295579cbee37959c73506` |
| WBSファイル/ID | 769 | 773 |
| main固有の変更 | Issue #2移行計画・対応表、および対応表の参照記述を明確化 | — |
| work固有の変更 | — | Maple Leaf Rag作業4項目追加、WBS一覧・親group更新、optional音源参照に対するvalidator/schema変更、`docs/json-format.md`と`docs/uge-corpus-test-usage-policy.md`およびMaple Leaf Rag設計文書、`tools/json_to_uge.py`、関連テストと音楽資産、ROM成果物Workflowなど |
| `AGENTS.md`, `PROJECT.md` | 共通祖先から差分なし | 共通祖先から差分なし |

WBS IDの差は、workにだけ存在する次の4件で、mainのみのWBS IDはない。

- `WBS-001-01769`: incomplete group（承認済み16秒単旋律の変換・試聴）
- `WBS-001-01770`: complete task / codex
- `WBS-001-01771`: incomplete task / human（SameBoy試聴）
- `WBS-001-01772`: complete task / codex（bridge pitch診断・比較ROM）

両ブランチに共通する769 IDでは`status`、`type`、担当、親、依存、仕様参照、関連ファイル、完了条件、証跡条件に差はない。`WBS-001-01684`のgroup本文だけがworkで更新され、01769を子作業説明へ追加している。削除ID、共通IDの状態変更はない。work側で追加された2件がcomplete、2件がincompleteのため、mainとの差は全件+4、完了+2、未完了+2、group+1、task+3となる。

### 移行対象ブランチ

移行元の基準にはユーザー指定どおりwork（`051282e0a28a69c07f7295579cbee37959c73506`）を採用する。mainの769 IDをすべて含み、work固有の4件も含む。main側の旧移行資料とコミット履歴はmainに残し、ブランチ統合は行わない。今回の対応表にはmain/work両方のsource SHAと差異を保持する。

## WBS集計

`wbs/tasks/*.md`各件のYAML front matterから集計した。groupとtaskは重複する階層項目であり、合計は全ID数。

| 項目 | main | work |
| --- | ---: | ---: |
| 全件 | 769 | 773 |
| complete | 640 | 642 |
| incomplete | 129 | 131 |
| group | 127 | 128 |
| task | 642 | 645 |
| complete group / task | 107 / 533 | 107 / 535 |
| incomplete group / task | 20 / 109 | 21 / 110 |
| incomplete Codex task | 100 | 100 |
| incomplete Human task | 9 | 10 |
| incomplete group (`actor: none`) | 20 | 21 |
| `actor_review_required: true` | 0 | 0 |
| `actor_review_required`キー記載済み | 0 | 0 |
| `depends_on`を持つ項目 | 118 | 120 |
| `blocked_by`を持つ項目 | 0 | 0 |
| `source_wbs`を持つ項目 | 0 | 0 |

`actor_review_required`の未記載を`false`とは解釈していない。両ブランチとも全項目で未記載。`source_wbs`は現行parent/depends_onへ読み替えず、両ブランチとも値なし。

### Issue #1/#2の過去値との差

Issue #1/#2本文の769 / 640 / 129 / 127 / 642はmainの現行内容と一致する。これは2026-11-07のmainスナップショット由来で、workに追加された4件を含まない。workでは4件追加により773 / 642 / 131 / 128 / 645となった。過去値に合わせてWBSを変更していない。

Issue #2の固定件数769はmain側の旧値であり、今回採用したwork基準773 IDと一致しない。対応表は基準SHA workの全773 IDを一度ずつ記録し、main側769 IDとの対応・差異も保持する。Issue本文は変更せず、次の完了条件修正案を提示する。

> 移行基準SHAに存在する全WBS IDが対応表に一度ずつ存在し、状態・種別・担当の集計がWBS正本と一致する。2026-12-01時点の基準候補はworkの773 IDであり、main側の769 IDとの対応・差異も追跡可能である。

この案は最新集計（work 773/642/131、128/645、未完了group/task 21/110、Codex/Human task 100/10）に基づく。Issue本文は変更していない。

## WBS整合性・証跡確認

- ID欠落・重複: 両branch内で0。形式・ファイル名との一致もvalidator上エラーなし。和集合CSVは773個の一意ID。
- 親子: 欠落親0、非group親0、root項目8。親グラフ循環0。
- 依存: 欠落依存0、complete項目からincomplete依存への辺0、依存グラフ循環0。`blocked_by`なし。
- group集約状態: validatorが検出するgroup状態と子孫状態の矛盾0。
- 仕様・関連ファイル: `specs`の参照切れ0。`related_files`には後述のvalidatorエラーがある。`outputs`は将来成果物・出力先を含むため、現存要件とは分けて記録した。
- `source_wbs`は流用元専用で、親子・依存の関係として扱っていない。
- `actor`型の規則違反はvalidator上0。本文上はWBS-001-01608〜01611が「人が作成・確定」「人が確認」と明記する一方、`actor: codex`で未完了。担当の実質的な不整合候補として記録した。担当や状態は変更していない。
- すべてのtaskで完了条件の文面が具体的とは限らない。両branchに共通して517 taskの完了条件が「既存項目の作業を完了し、必要な証跡を記録する。」という一般文、514 taskの証跡欄が「未登録。」、100 taskは`evidence_required: true`だが証跡欄が未登録。移行Issueで補う要件はIssue #3で判断する。
- groupの「配下の作業」に列挙された直接子IDと`parent`から得る直接子集合が異なるgroupを3件確認した: WBS-001-01519、01684、01734。本文一覧の用途や更新要否は未確定として記録した。これは機械的なparentグラフの破損や状態矛盾ではなく、本文の子一覧とfront matterの差である。
- Human確認を要するものは本人結果がない限り完了扱いしない方針を維持する。未完了Human taskはmain 9、work 10。新規workのWBS-001-01771はSameBoy試聴が残る。

### Validatorエラーの原因と恒久対策

#### WBS-001-01570: 任意音源コーパス

workの`tools/validate_wbs.py`と`wbs/schema.md`には、`local/music-source-candidates/`のroot directoryが存在しない場合に限り、Git管理外の任意コーパス参照を許容する既存修正がある。rootが存在する場合は参照ファイルを通常どおり検証する。関連する2つのテスト（rootなしは許容、rootありで欠落ファイルはerror）も維持されており、追加修正は行わなかった。mainは旧validatorのため同じローカル2参照がエラーになる。将来のブランチ整合時の確認事項とする。

#### WBS-001-01594: 完了済み生成ROMの履歴参照

3 ROMは`build/`配下で`.gitignore`対象。`docs/generated-song-candidates.md`には候補ID・seed・過去ROM SHA-256とHuman SameBoy試聴結果が保存されている。WBS-001-01594はcompleteであり、その状態と人の結果は変更しない。

| 案 | 再現性 | 検証の厳密性 | WBS不変性 | 保守性・判断 |
| --- | --- | --- | --- | --- |
| A. validatorで履歴生成物を厳密に識別 | clean cloneで再生成不要 | 3 pathとWBS-001-01594/complete/追跡文書spec参照だけ許容。その他build/・通常related_files/specsは必須 | 変更なし | 採用。対象限定テストで例外の境界を固定 |
| B. WBSのrelated_filesを追跡文書・generatorへ置換 | clean cloneで再生成不要 | 最も素直に全実在参照を厳格化できる | WBS正本の変更が必要。作業条件により今回は実施しない | 長期的な意味整理として将来レビュー可能。今回の検証障害を直すのに必須ではない |
| C. ROMを再生成してbuild pathを満たす | 同じseed/profileで生成可能 | 実在は確かめられるが、clean cloneのたびにROM生成をvalidator前に必須化する必要 | 生成物は未追跡でWBS不変 | 今回生成したRGBDS v1.0.4 / generator 0.2.0のROM hashはHuman試聴記録の旧hashと3件すべて不一致。履歴pathを新ROMで置換するとHuman結果と紐づかなくなるため不採用 |

Aは`tools/validate_wbs.py`にWBS ID・status・正確な3 path・`docs/generated-song-candidates.md`のspec参照に限るallowlistを追加した。missing pathのみ例外になり、fileが存在する場合は従来どおり検証する。WBS-001-01594以外の同じpath、未完了状態、specに証跡文書がない場合、他の`build/`参照は引き続きerror。`wbs/schema.md`に例外の範囲を記録した。

C案の既存手順（`tools/generate_bgm_test_rom.py`、profile、seed 1/5/7）は実行でき、ROMは生成された。しかし現在のRGBDSはv1.0.4、当時の文書記録は`v1.0.1-157-gdecc5f71`であり、生成結果が旧hashと異なる。今回のROM SHAはcandidate-01 `22f08e9e3c330a9c57282cddc1eee011e76d7aaa387a240ebbf573499b916be4`、candidate-02 `b8e8f9ec725339567421f50931bd183d0417c55466ec5aae5f96e93ef00786e2`、candidate-03 `dae6bdc03b2545130411b24b919443170319342339cdb770bc55a9b6c3286dc7`。docsに残るHumanが試聴した旧hashはそれぞれ`18ddf091…`、`46cfe8b5…`、`9cb2cf21…`。新ROMは一時領域に保存し、歴史pathには配置していない。生成ROMをGitに追加していない。

#### 回帰テスト

`tests/test_validate_wbs.py`に、履歴path欠落の許容範囲、同一build配下の通常missing file、別WBS ID、incomplete状態、証跡spec欠落の検証を追加した。通常missing `related_files`・missing `specs`、不正ID、missing/self/cyclic parent/dependency、group状態矛盾、optional local corpusの既存ケースも維持した。

| 検証環境 | `validate_wbs.py` | `generate_wbs_markdown.py` |
| --- | --- | --- |
| work基準、修正後 | PASS: errors=0, warnings=0 | PASS |
| clean source archive + validator修正`77d60bd640926d59c748ca2e975c57e59e9d4c75` | PASS: errors=0, warnings=0。`build/`と`obj/`なし | PASS |
| main既存、未修正 | 5 errors / 0 warnings | validator errorで停止 |

mainの5件は、WBS-001-01570のGit管理外任意音源2参照とWBS-001-01594の履歴ROM3参照。mainのgeneratorは検証失敗で生成を止めた。修正はwork基準だけに入れ、mainを更新・統合していない。Validator/schema/test専用commitは`77d60bd640926d59c748ca2e975c57e59e9d4c75`（`Allow missing historical candidate ROM references`）。

## GitHub Issueとの照合

2026-12-01にOpen/Closedを両方検索し、#1〜#4の本文・状態・コメントを個別に再取得した。Open #1〜#4、Closedなし、コメントなし。他にIssueは検索結果にない。

- #1: WBS進捗移行全体の親Issue。WBS個別作業と同一ではない。
- #2: 今回の棚卸し用Issue。現在のWBS作業とは重複しない。
- #3: 詳細な移行設計用Issue。今回の棚卸しと関連する後続作業だが、詳細設計は未実施。
- #4: 固定ROM同梱Webアプリ・Pages公開。既存WBS全体と同一作業ではない。受入条件の自動テストはWBS-001-01660「テスト」、文書化条件はWBS-001-01664「README最終版作成」と一部重なる可能性がある。両WBSは範囲記述が粗く、#4本文の固定ROM自動起動、Pages、スマートフォン操作等を既存WBSが包含する証拠はない。同一作業とは断定せず、CSVでは一部重複候補としている。WBS-001-01659/01662のgroup全体が#4に包含されるとは扱わない。

### Issue #2の正式な親子関係

GitHub REST `GET /repos/ak-sekine/pocket-sweeper/issues/1/sub_issues`を再取得し、空配列を確認した。Issue #2本文にも作成時点で未登録とある。GitHubコメント応答のApp metadataは`issues=write`を報告し、#1/#2へのコメント書き込みは成功した。一方、利用可能なconnectorのSub-issue取得はGET専用で、Sub-issue追加のPOST操作は公開されていない。ローカル`gh auth status`は`GH_TOKEN`無効を報告し、ローカルからのAPI認証にも使えない。したがって、通信障害や明示的なGitHub権限拒否ではなく、現セッションにSub-issue POSTを呼べる操作手段がないため未登録である。Issue #2を#1の正式Sub-issueとして登録できていない。親Issue #1を開き、Sub-issues欄の`Add sub-issue`から既存Issue #2を選択して追加し、その後REST `GET .../issues/1/sub_issues`で再取得して確認する手順が必要。Issue本文リンクやコメントを正式な親子関係と誤認しない。

## 対応表の構成・利用方法

[`reports/wbs-github-issues-mapping.csv`](../reports/wbs-github-issues-mapping.csv)はmain/workのID和集合773行を収録する。workを移行基準としてCSVの`タイトル`列はwork側タイトル、branch別タイトル・YAML全フィールド・本文の目的/作業/完了条件/完了禁止条件/確認結果/証跡はbranch別列に置く。仕様/関連ファイル、完了条件・証跡条件へのSHA固定リンクも持つ。存在しないbranchの値は空欄、`actor_review_required`未記載は「未記載」とする。内容が異なるbranch値を上書きしていない。

移行区分は次のとおり。完了済み項目は新規Closed Issueにせず履歴として残す。移行先粒度は候補であり、詳細確定はIssue #3の範囲。

| 候補区分 | ID数 | 対応 |
| --- | ---: | --- |
| 完了済み・履歴保持 | 642 | 新規Issueへ変換せず、branch別の旧WBS履歴とCSV参照を保持 |
| 親Issue候補 | 2 | WBS-001-01659、01684。独立した成果・受入条件の有無をIssue #3で判断 |
| チェックリスト化候補 | 19 | 未完了group。子taskと合わせた集約用。独立Issue化は未決 |
| 新規Issue候補 | 98 | 未完了Codex taskのうち、既存Issueとの重複候補がないもの |
| 既存Issueへの対応付け候補 | 2 | WBS-001-01660、01664。#4との一部重複候補に限る |
| Human確認候補 | 10 | 未完了Human task。本人確認結果が必要 |

和集合の未完了131 IDは、group 21（親Issue候補2 + checklist候補19）とtask 110（Codex新規Issue候補98 + #4対応付け候補2 + Human確認候補10）で全件を分類した。移行先Issueの作成・最終的な結び付けは行っていない。

## Issue #2の作業内容・完了条件・検証項目の評価

### 作業内容

| Issue #2の作業 | 評価 | 結果 |
| --- | --- | --- |
| WBS全件の状態・種別・担当・関係・仕様・関連ファイル・条件・証跡を照合 | 実施 | main 769件、work 773件をfront matterと本文から解析。問題は上記整合性節に記録 |
| 既存Issueとの重複を再確認 | 実施 | 全Issue #1〜#4を確認。#4との一部重複候補2件、同一作業とは未確定 |
| 完了履歴・未完了移行候補を全ID対応表に記録 | 実施 | 完了642件を履歴保持、未完了131件を候補分類。対応表は773一意ID |
| 担当不整合・未確定・参照切れを記録 | 実施 | actor、未登録条件/証跡、本文の子一覧差、参照エラーを記録 |
| 大量Issue登録やWBS状態変更をしない | 実施 | いずれも未実施。Issue #1〜#3はOpenのまま |

### 完了条件

| Issue #2の条件 | 評価 | 理由 |
| --- | --- | --- |
| 全WBS ID 769件が一度ずつ、完了640/未完了129、group127/task642 | 件数固定の現行文面には未達。作業内容は実施 | mainの769件は正本と一致し、work基準で必要な全773 IDをCSVへ一度ずつ収録。work集計は642/131、group128/task645。769固定ではwork-only 4 IDを数えられないため、下記の修正案をIssue #2の判断事項として提示。Issue本文は変更していない |
| 既存Issue重複、階層、担当、仕様、条件、証跡を追跡 | 成果物上達成 | main/work列とsource link、差異欄を提供。#4は2件だけ一部重複候補、その他は重複なし |
| 未完了方針・未確定事項が明示されレビュー可能 | 成果物上達成 | 6候補区分とユーザー判断・Issue #3引継を記録。最終粒度は未決と明記 |
| WBS正本・状態を変更しない | 達成 | `wbs/tasks/*.md`および完了状態、担当、親子・依存、条件、確認結果、証跡は不変。validator恒久対策のため`tools/validate_wbs.py`、`wbs/schema.md`とテストだけを変更。生成済み`reports/wbs.md`は再生成後も差分なし |

### 必要な検証

| Issue #2の検証 | 結果 |
| --- | --- |
| CSV ID欠落・重複、状態、ファイル件数 | PASS。773行/773一意ID、main 769/work 773のID和集合・全branch別metadata・本文セクションを機械照合。work基準タイトル・移行区分も照合 |
| 参照リンク/ファイルを検査、未解決を明示 | 実施。CSVのSHA固定source/完了条件/証跡リンクとローカル参照を検査。workの01594の3 ROMは完了記録を根拠とする限定例外、mainの旧validatorでは5参照エラーとなることを記録 |
| `git diff --check` | PASS。CSVはLF改行。validator commit前の全差分で成功 |
| 既存Issueを再取得して重複照合 | 実施。Open/Closed全件再検索、#1〜#4本文を再取得。#4の部分重複候補を記録 |

work基準のvalidator/generatorと回帰テストは成功した（標準suite 387件、skip 1件）。mainの旧validatorは既存5件の参照エラーを返し、結果を分けて記録した。WBS stateやWBS taskファイルを変更せず、生成一覧も手修正していない。validatorの限定例外を加えたためmainの既存エラーはこのbranchへ混入していない。

## 未確定事項と発見した問題

1. Issue #2の固定件数完了条件を、下記の修正案へ更新するか。
2. WBS-001-01608〜01611をHumanへ移すか、Codex支援と人の作業に分けるか。担当は変更していない。
3. mainへ将来整合するとき、WBS-001-01570のoptional local corpus対応を反映するか。main側の同種エラーは未修正。
4. 517 taskに一般的な完了条件、514 taskに未登録の証跡がある。Issue本文のどこまでをIssue #3で具体化するか。
5. 3 groupの本文子一覧と`parent`の差を更新するか。`parent` front matterを現行階層の基準とする。
6. WBS-001-01660/01664とIssue #4の重複範囲をどのように扱うか。
7. Issue #2は未登録。GitHub Appはissues writeを持つが、現在のconnectorにSub-issue追加API操作がないため、Issue #1のSub-issues欄から既存Issue #2をユーザーUIで追加し、RESTで確認する必要がある。
8. main/workの将来の文書・validator・WBS整合順序。今回はmainへ反映しない。

## Issue #3への引継ぎ

- workの`051282e0a28a69c07f7295579cbee37959c73506`を移行基準として採用済み。Issue #3実施時にWBSが更新されていれば新SHAで再集計し、基準を変更する必要がある場合はユーザー判断を得る。
- CSVの98 Codex task、10 Human task、2 Issue #4重複候補、21 group候補を対象に、目的・完了条件からIssue/checklist/親Issueの粒度を決定する。
- `parent`と`depends_on`をGitHubのSub-issue/依存関係へどう対応させるか決める。`source_wbs`を現在の階層として扱わない。
- WBS-001-01608〜01611のCodex/Human担当不一致と、汎用条件・証跡未登録項目を解決または判断待ちとして維持する。
- 既存Issueとの重複を抑制し、完了WBSは履歴保持する。承認前の大量Issue作成、WBS状態変更、進捗正本切替は行わない。
- #2のSub-issue関係は現在未登録。利用可能なGitHub Appのissues write permissionと操作手段を再確認し、UI追加後に親子関係をRESTで再取得して確認する。

**Issue #3で行う詳細な移行設計は未確定であり、今回は実施していない。**

## GitHub反映状況

GitHub workが作業起点SHA `051282e0a28a69c07f7295579cbee37959c73506`であることを確認し、validator/schema/tests commit `77d60bd640926d59c748ca2e975c57e59e9d4c75`と資料/CSV commit `d20c875c1e917f6322009aea7af76e1b5a7ac611`を別々の通常fast-forward pushで反映した。資料SHA追記commit `2a26ed600f63c43464c88901a3f89b6fed428c82`も後続pushし、その時点のGitHub refはmain=`2a5fbcbc396c38c3ced8983751dd93b4f8583897`、work=`2a26ed600f63c43464c88901a3f89b6fed428c82`と確認した。main側の旧移行資料・履歴を保持し、mainへの統合・更新はしていない。Issue #1/#2へ資料リンク・集計・validator対応・検証・完了条件評価・修正案・未確定事項をコメント済み。#1 comment: https://github.com/ak-sekine/pocket-sweeper/issues/1#issuecomment-7310267664、#2 comment: https://github.com/ak-sekine/pocket-sweeper/issues/2#issuecomment-7310289140。コメント後に#1〜#4がOpenであることを再取得した。コメントID、未登録Sub-issueの状態、権限と操作手段の制約は次節に記録する。

### Issueコメント・最終状態

- Issue #1の進捗コメント: [棚卸し・検証障害対応](https://github.com/ak-sekine/pocket-sweeper/issues/1#issuecomment-7310267664)
- Issue #2の完了条件評価・修正案・未確定事項: [棚卸し結果](https://github.com/ak-sekine/pocket-sweeper/issues/2#issuecomment-7310289140)
- コメント後にIssue #1〜#4を再取得し、4件ともOpenであることを確認した。コメント数は#1=1、#2=1、#3=0、#4=0。
- `GET /repos/ak-sekine/pocket-sweeper/issues/1/sub_issues`は空配列。GitHub Appのコメント応答metadataでは`issues=write`だが、利用可能なGitHub connectorにはSub-issueを追加するPOST操作がなく、`github_fetch`はGET専用。ローカル`gh auth status`では`GH_TOKEN`無効。通信は成功し、Appのissues write permissionもコメント応答で確認したが、Sub-issue登録用の呼出手段がないため未登録である。
- GitHub UIのIssue #1を開き、Sub-issues欄の`Add sub-issue`で既存Issue #2を選択する。その後、REST `GET /repos/ak-sekine/pocket-sweeper/issues/1/sub_issues`で登録を確認する。
