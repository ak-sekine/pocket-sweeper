# WBS棚卸し・GitHub Issues移行設計と実施計画（Issue #2/#3）

## Issue #7 Phase A設計時の方針（2026-12-02、履歴）

ユーザーは2026-12-02に、恒常的な開発branchを`main`へ一本化し、Web版を開発版、Game Boy ROMを正式リリース版とする方針を決定した。この決定はPhase A候補・運用設計を更新する承認であり、進捗正本切替、main反映、Pages公開、ROM Release実施の承認ではない。freezeを維持し、正本は切替成立までWBSとする。

- Issue #5で承認された当時の「work通常開発、main公開/release用」方針は、Issue #5を変更・reopenせず、当時の承認記録として保持する。2026-12-02の新方針は切替後の運用案としてそのbranch役割を置き換える。
- 切替成立後の恒常的開発基準はGitHub既定branch `main`のみ。`work`は旧開発branchとして通常利用を終了する方針だが、全成果の統合・依存監査・Issue #8監査とユーザー承認前に削除・停止しない。一時branch/worktreeは許容する。
- Web版は固定ROM同梱の開発・動作確認環境としてGitHub Pagesへ配信する案。GitHub Pagesは現在無効で、Issue #4は未実施。現時点で公開済みとは扱わない。
- 正式リリースはGame Boy ROM。GitHub Releasesを基本案とし、対象commit・version/tag・必要な自動/Human検証・ROM SHA-256・release notesを固定し、ユーザーの明示的公開承認を必要とする。main pushはRelease承認ではない。
- 正本切替はIssue #4のWeb実装・Pages公開やROM Releaseの完了を条件にしない。切替条件は§14以降に従う。
- 承認済みWBS/対応表で既知の要約差がある完了済み`WBS-001-01755`は、WBS原本も対応表も変更しない。全件完全一致とは扱わず、例外受容はPhase B1指示でユーザーが「問題ありません」と承認した。例外対象と証跡は最新のIssue #7検証記録に記載し、Issue #8監査へ引き継ぐ。
- mainへ候補を反映する方法、Web/ROM配布パイプライン、work廃止順序は[`wbs-github-issues-main-rom-policy.md`](wbs-github-issues-main-rom-policy.md)に記録する。


## Issue #7 Phase B1最新状態（2026-12-02）

本節は直前の方針記録以降のユーザー判断とB1照合結果を記録します。main一本化、Web開発版と正式ROM版の区分はIssue #7の切替成立記録と進捗更新再開日時が確定した時点から適用します。それまではWBS正本とfreezeを維持します。Issue #5のwork/main分離は当時の承認履歴として保持し、Issue #5自体はClosedのままです。

WBS-001-01755の履歴要約差は、ユーザーがB1指示で受容しました。固定WBS原本と対応表は変更せず、完了済み項目を新規Issue化しません。全件完全一致とは扱わず、未完了131 IDの移行漏れではない旨をIssue #7のB1記録へ残し、Issue #8へ引き継ぎます。B1では候補文書・本文案の修正と検証までとし、mainへの反映、Issue #4および#9〜#46のライブ本文更新、切替成立、進捗更新再開は行いません。

## Issue #3/#6受入時点の承認済み方針（2026-12-01、履歴）

以下はIssue #3の最終設計受入とIssue #6の実施・全件照合時点の記録であり、Issue #7 Phase A開始時の候補として読まない。Issue #5で承認されたwork/main分離方針は当時は有効だったが、main一本化・配布方針に関しては直前の2026-12-02節が将来方針を優先する。根拠は[Issue #3最終設計受入](https://github.com/ak-sekine/pocket-sweeper/issues/3#issuecomment-7315465008)、[Issue #5最終受入](https://github.com/ak-sekine/pocket-sweeper/issues/5#issuecomment-7318015138)、[Issue #6最終受入](https://github.com/ak-sekine/pocket-sweeper/issues/6#issuecomment-7326801429)、[Issue #6登録・全件照合記録](wbs-github-issues-registration-verification.md)、Issue #7本文とfreeze commentである。

- 現行の登録候補数ではなく、登録済み開発・研究Issueは38件（#9〜#46）。Issue #1〜#8は移行管理等の既存Issueであり、別に数える。
- **当時のbranch方針（現在は更新候補により置換）:** `work`は通常開発・Codex作業・公開候補作成元、`main`は既定・公開/release用。これはIssue #5最終受入時の承認記録であり削除・改変しない。
- 未完了ゲーム開発、新規Human試聴・実機結果、作曲やMaple Leaf Rag研究の完了は移行受入条件ではない。既存Human証跡と未完了Human条件を正確に保持する。
- 切替成立は運用文書を変更しただけでは成立しない。freeze、WBSとIssueの最終全件照合、承認済み文書反映、38 Issue本文の承認済み更新、取得後検証、Issue #7成立記録の確定を完了し、成立後に進捗更新を再開する。
- 正本切替とIssue #1のCloseは別判定。#1は親固有受入とユーザー承認があるまでOpenのままとする。Issue #8は切替後の独立監査とユーザー受入を担う。
- 切替前の障害ではWBSを正本のまま維持する。切替後の重大障害ではIssue状態・本文・コメント・新規作業・証跡を保全して照合・承認済みforward recoveryを行う。過去WBSへの単純な巻戻し、force push、reset、履歴書換えは禁止。

各見出しの「未登録」「ユーザー承認待ち」「予定件数」等は、その設計段階・登録前の履歴として読む。実施後の実番号、関係、件数、現在状態は、Issue #6の登録記録とAPIで再取得した最新状態を使う。本節の追加自体は正本切替を成立させない。


> **現在の状態（Issue #3設計レビュー、2026-12-01）:** Issue #2は承認後Closedで、固定件数条件は更新済みです。移行基準は承認済みwork SHA `051282e0a28a69c07f7295579cbee37959c73506`。前回の初期設計調査SHAはwork `fc1919f850d3f933d314ee880a3d0de0441e2fe6`、今回のレビュー対象・公開時work SHAは `6751bb25821b91db915a7e6b7c3fd383e16992ed` で、承認済み基準からWBS差分はありません。Issue #1/#3はOpen、#4はOpenです。以下のIssue #2棚卸し節とレビュー前のIssue #3設計節は当時の記録として保持し、現在の設計は後段のIssue #3設計レビュー追補に記します。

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

作業開始時のGitHub REST `GET /repos/ak-sekine/pocket-sweeper/issues/1/sub_issues`は空配列で、#2本文にも作成時点で未登録と記載されていた。初回のローカルGitHub CLI認証状態は無効だったが、これはCloud管理API認証とは別だった。CloudのAPI向け認証経路で行った`GET /user`はHTTP 200、GitHub App metadataは`issues=write`を示した。公式REST `POST /repos/ak-sekine/pocket-sweeper/issues/1/sub_issues`（`sub_issue_id: 6245670543`）はHTTP 201を返し、続くGETでIssue #2が一覧に含まれ、`parent_issue_url`がIssue #1を指すことを確認した。Issue #2はOpen。正式Sub-issue登録は完了。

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
7. Issue #2をIssue #1の正式Sub-issueとしてREST APIで登録し、GETで`parent_issue_url`を確認済み。
8. main/workの将来の文書・validator・WBS整合順序。今回はmainへ反映しない。

## Issue #3への引継ぎ

- workの`051282e0a28a69c07f7295579cbee37959c73506`を移行基準として採用済み。Issue #3実施時にWBSが更新されていれば新SHAで再集計し、基準を変更する必要がある場合はユーザー判断を得る。
- CSVの98 Codex task、10 Human task、2 Issue #4重複候補、21 group候補を対象に、目的・完了条件からIssue/checklist/親Issueの粒度を決定する。
- `parent`と`depends_on`をGitHubのSub-issue/依存関係へどう対応させるか決める。`source_wbs`を現在の階層として扱わない。
- WBS-001-01608〜01611のCodex/Human担当不一致と、汎用条件・証跡未登録項目を解決または判断待ちとして維持する。
- 既存Issueとの重複を抑制し、完了WBSは履歴保持する。承認前の大量Issue作成、WBS状態変更、進捗正本切替は行わない。
- Issue #2のSub-issue関係は正式登録済み。Issue #3では残りのWBS親子と依存をGitHub階層へ写すか、本文で記録するかを判断する。

**Issue #3で行う詳細な移行設計は未確定であり、今回は実施していない。**

## GitHub反映状況

GitHub workが作業起点SHA `051282e0a28a69c07f7295579cbee37959c73506`であることを確認し、validator/schema/tests commit `77d60bd640926d59c748ca2e975c57e59e9d4c75`と資料/CSV commit `d20c875c1e917f6322009aea7af76e1b5a7ac611`を別々の通常fast-forward pushで反映した。資料SHA追記commit `2a26ed600f63c43464c88901a3f89b6fed428c82`とGitHub Issue記録更新commit `a19394e39cbaeff1cffc0285d4726a63a909043d`も後続pushし、各時点でremote refを確認した。GitHub Issue記録更新commitまでのrefはmain=`2a5fbcbc396c38c3ced8983751dd93b4f8583897`、work=`a19394e39cbaeff1cffc0285d4726a63a909043d`。main側の旧移行資料・履歴を保持し、mainへの統合・更新はしていない。Issue #1/#2へ資料リンク・集計・validator対応・検証・完了条件評価・修正案・未確定事項をコメントし、Sub-issue登録後の追記も行った。コメントURLとIssue/親子状態は次節に記録する。

### Issueコメント・最終状態

- Issue #1の棚卸し・validator対応コメント: [初回コメント](https://github.com/ak-sekine/pocket-sweeper/issues/1#issuecomment-7310267664)、[Sub-issue登録の追記](https://github.com/ak-sekine/pocket-sweeper/issues/1#issuecomment-7310547795)。
- Issue #2の完了条件評価コメント: [初回コメント](https://github.com/ak-sekine/pocket-sweeper/issues/2#issuecomment-7310289140)、[Sub-issue登録の追記](https://github.com/ak-sekine/pocket-sweeper/issues/2#issuecomment-7310553578)。
- 追記コメント後にIssue #1〜#4を再取得し、4件ともOpenを確認した。コメント数は#1=2、#2=2、#3=0、#4=0。
- Sub-issue追加前の`GET /repos/ak-sekine/pocket-sweeper/issues/1/sub_issues`は空配列。Cloud管理API経由の認証済み`GET /user`はHTTP 200、GitHub App metadataは`issues=write`。公式REST POSTはHTTP 201。追加後のGETはIssue #2を返し、`parent_issue_url`はIssue #1。Sub-issue登録を確認済み。

---

## Issue #3 設計追補（2026-12-01）

> 以下は公開SHA `6751bb25821b91db915a7e6b7c3fd383e16992ed` 時点のレビュー修正前設計記録である。以下に追記する「Issue #3設計レビュー指摘対応」を現在の設計として優先する。旧件数・旧依存・旧切替/復旧案は当時の記録として保持する。

### 現在の状態と基準

Issue #2はユーザー承認により完了・Closedであり、固定件数の完了条件は更新済みである。最終評価コメント（https://github.com/ak-sekine/pocket-sweeper/issues/2#issuecomment-7311018009）で移行基準SHA work=051282e0a28a69c07f7295579cbee37959c73506が承認された。本書のIssue #2棚卸し部分に残る「#2 Open」「固定件数未修正」「workは候補」は当時の記録で、現在の状態ではない。

作業開始時のGitHub SHAはmain=2a5fbcbc396c38c3ced8983751dd93b4f8583897、work=fc1919f850d3f933d314ee880a3d0de0441e2fe6。承認済みSHAからwork先端までwbs/tasks/とreports/wbs.mdに差分はなく、ID/status/actor/type/parent/depends_on/完了条件/Human結果に差はなかった。したがって再承認を要する基準変更はない。調査基準SHAは051282e、最新比較SHAはfc1919f。計画書・候補本文・CSVの初回公開SHAはworkのeba78844f580117526edbcd991a94211094e5710で、WBS基準SHAとは異なる。SHA固定の最新成果物リンクと最終work SHAはIssue #1/#3公開コメントに記録する。main固有2件、work固有8件、共通祖先fdad97ff2d0710b79b627a47fcbda1c883ada27aはIssue #2報告時から変わっていない。main固有の移行資料commitはe43f2917a74f9e650348126b3f569e2781ea499b、2a5fbcbc396c38c3ced8983751dd93b4f8583897。mainの履歴・資料は保持し、今回は統合もmainへの反映もしない。作業treeはcodex/issue-3-designで、起点HEADはGitHub work SHAと一致した。

GitHubから確認したIssue状態は#1 Open、#2 Closed、#3 Open、#4 Open。#1のSub-issue GETで#2と#3を確認し、双方のparent_issue_urlが#1を指す。Issue #3作成時の「親子関係を追加できていない」という本文は当時の記録である。全Issue検索は#1〜#4を返し、それ以外の既存Issueは検索結果になかった。

### WBS基準と件数

| 項目 | main | work（承認基準） |
|---|---:|---:|
| 全件 | 769 | 773 |
| 完了 / 未完了 | 640 / 129 | 642 / 131 |
| group / task | 127 / 642 | 128 / 645 |
| 未完了group / task | 20 / 109 | 21 / 110 |
| 未完了Codex task / Human task | 100 / 9 | 100 / 10 |

workだけの4 IDは01769〜01772で、完了2・未完了2。main固有IDはない。完了642 IDはClosed Issueに変換せず、基準SHAと当時の条件/証跡への履歴参照を残す。未完了131 IDは37 WBS候補Issueとchecklistへ追跡する。taskは一意110 IDだが、4件をCodex支援とHuman作業へ分割するためtask checklist relationは114。group 21件は目的・固有受入を保持する。

Issue #2の517 task（一般的完了条件）、514 task（証跡未登録）、100 task（evidence_required=trueかつ証跡未登録）は全taskの過去集計。workの未完了taskに限定すると110件すべて完了条件が一般文、証跡未登録、evidence_required=trueである。各候補で現行仕様/コード/テストから根拠を取れる範囲を具体化し、未確定な条件は仕様/受入判断待ちとして残す。完了済み項目を証跡不足だけで再開しない。

WBS outputsは未登録が未完了131 ID中129件（taskでは108/110、groupは21/21）。outputs登録のある未完了taskは01768/01771の2件。01768のHuman評価文書は調査SHA時点で未作成。01771のHuman評価文書は存在し、結果は記録済みだが候補双方に未解決の聴感NGが残り、WBS自身もincompleteを維持する記録である。対応表と候補本文にはパス有無・残存確認を記載し、完了状態は変更しない。

### Issue粒度と候補数

登録用本文案はdocs/wbs-github-issues-issue-candidates.md、ID別の主対応表はreports/wbs-github-issues-mapping.csv。本文案に仮ID、タイトル、目的、背景、範囲、対象外、仕様、実装/テスト、成果物、担当、チェックリスト、受入条件、自動検証、Human確認、証跡、旧WBS ID、親、依存、未確定事項、既存ラベル案を含めた。全仮IDは未登録案である。

| 数え方 | 件数 | 含むもの |
|---|---:|---|
| WBS対応候補 | 37 | 親Issue候補9、作業Issue候補28 |
| WBS由来Sub-issue関係 | 32 | 親候補9件配下。5件はroot |
| Issue #1配下の移行実施案 | 4 | ブランチ整合、登録・照合、切替、最終受入。未登録 |
| 将来の候補本文案合計 | 41 | WBS候補37 + 移行実施案4。現時点のIssue新規登録は0 |
| 未完了group受入 | 21 | 親固有の受入、または親本文内のgroupチェックリスト |
| task checklist relation | 114 | 一意task 110 + 4分割による追加関係 |
| Human作業/確認を含む候補Issue | 11 | Human専用とCodex/Human分離を含む |
| Human作業単位 | 14 | 既存Human task 10 + actor不整合のHuman側4単位 |
| 完了WBS履歴 | 642 | 履歴保持し、新規Closed Issueは作らない |
| 既存Issue流用候補 | #4に2 WBS | 01660/01664の一部重複候補。完全包含と確定したIDは0 |

分野別には、初回開封3×3安全領域、UI仕様判断、固定パズル（仕様/データ契約/生成器/問題コンテンツ/ランタイム/自動検証/Human確認）、BGM/SFX資産とゲーム再生、Maple Leaf Rag研究、ArrangementPlan検証、full-song E2E/ROM配置/tempo/16秒試聴、一般テスト/実機判断/READMEを別の成果・受入単位にした。PD曲研究や音楽実験は目的・成果物の違いを残し、1つへ無理に統合していない。5つのroot作業案はIssue #1の移行運営とは別にし、#1をゲーム全体の親Issueとは仮定しない。

現行実装の確認ではsrc/board.asmは初回位置だけを除外し、周囲8マスの安全領域は確認できない。固定パズルのランタイムは現行srcから確認できない。低水準sound処理・ツール・一部テストはあるが、全production BGM/SFX event接続の達成は確認できない。既存テストやbuildの存在だけで未完了WBSをcompleteにしない。仕様判断が必要なUI/固定パズル要件は推測せず先行判断Issueに分けた。

Issue #4は固定ROM Webアプリ、PC/iPhone操作、GitHub Pages自動公開、Web専用テスト・説明を対象とする。01660はWebのブラウザ起動/ROM読込/入力テストの一部だけが重なる可能性があり、ゲーム全体テストは残す。01664はWeb公開のREADME節が一部重なる可能性があるが、README全体は残る。2 IDとも#4へ完全包含とは判定せず、Issue #4の本文変更・実装・Closeはしていない。

### Human/Codex分離、証跡、構造差

WBS-001-01608〜01610は本文がHumanによるhUGETracker曲制作・確定を求めるがactor=codex。Codexの取込・形式/ビルド検査支援とHumanの作曲/確定へ分ける案。01611は人の曲間整合判断としてHuman確認候補。01612はactor=humanだが本文に本体統合とSameBoy試聴があるため、Codex統合とHuman最終試聴に分ける。WBS actor/statusは一切変更していない。人の試聴・実機・GUI・操作感・仕様判断はCodex支援や自動検証と別条件にし、実施者、日時、環境/機器、ROM SHA、手順、結果、未解決事項を保存し本人結果前に完了/Closeしない。assigneeはGitHub上のアカウント責任者、Codex/Humanは本文上の作業区分として分離する。

01519、01684、01734は本文の子作業列挙とfront matter parentに差がある。現行の階層はschemaどおりparentを基準にし、本文固有目的/条件は親受入やchecklistに移す案。source_wbsは流用元専用で親子/依存にしない。work全773件でblocked_byは空、source_wbsも空。

明示depends_onの未完了間5辺は、2辺を同じ候補Issue内のchecklist順、3辺を別候補間のblocked-by候補として保持する。完了済み先行WBSはSHA固定履歴参照。WBSに明記されていない追加の順序20辺は別表にし、ユーザー承認前の正式依存登録をしない。parentとdependencyを区別する。候補グラフは欠落、自己依存、循環がないことを最終検証する。

### GitHub API・権限・運用案

Issue検索/GETと親子取得が成功。GitHub App metadataはissues:writeで、連携にはissue create/update/comment/searchツールがあるが、候補issue作成・更新の書込みはレビュー段階では実行しない。実Issueコメントは公開後#1/#3へ投稿する。現行ラベルGETではbug, documentation, duplicate, enhancement, good first issue, help wanted, invalid, question, wontfixを確認。候補は既存のenhancement/documentation/questionから選び、状態/担当用ラベルを増やさない。

#3のblocked_by/blocking GETは空。Sub-issue POST/GETは#3の#1登録で成功・再取得済み。依存GETは確認したが依存POST権限は未試験。issue作成・ラベル付与も実際の候補を作らず権限の実地書込みを試していない。無関係なIssue/誤った依存関係は作らず、実移行時に公式API・権限を再確認する。参照: https://docs.github.com/en/rest/issues/sub-issues 、https://docs.github.com/en/rest/issues/issue-dependencies 、https://docs.github.com/en/rest/issues/issues 、https://docs.github.com/en/rest/issues/labels

標準依頼を「Issue #NNを実施してください。」とし、着手時にissue本文/全コメント/親子/依存/参照仕様/実装・テスト/現在のGit branch・SHAを再取得する。本文構成は目的、背景、範囲、対象外、仕様、checklist、成果物、受入、自動検証、Human確認、依存、既存Issue/旧WBS ID。Openの中の未着手/作業中はassigneeや作業コメント、依存待ちは正式dependency、仕様判断待ちは必要な場合だけquestion label/comment、レビュー待ちはPR/commitリンク、Human確認待ちは手順と結果待ちコメントで表す。状態ラベルによる二重管理は避ける。

Closeは範囲/受入、自動検証、必要なHuman確認、GitHub反映、証跡、必要なreview/approvalが揃った後。Codex単独で機械判定できる作業のみrepo規則内でClose候補とし、Human確認・仕様判断・公開/branch変更/正本切替・親issueはユーザー承認を得る。親独自受入を子のClosedだけで満たしたことにしない。

### main/work整合案

当面workを移行基準・作業反映先、mainは既存public/default/releaseの役割として別承認まで維持。両branchのbackup refを作り、workを基点とする隔離integration branchで通常mergeする。rebase/force/resetは行わず、main固有資料commitとwork固有4 WBS ID、音楽成果物/文書/テスト、validator修正、Issue #2資料をすべて到達可能に保つ。資料add/addはmain版を消さず、Issue #2の履歴としてSHA参照し、work現行版を現在の資料とする解決案をレビューする。統合後はunique commit、WBS全ID/state/actor/parent/dependency、実装/テスト/CI、validator/generatorを再検査し、main旧validatorの参照エラー5件が統合後に解消することを確認する。main/default/Pages変更は別承認。安全に解けないときはbranch/refを維持して停止し、通常の前進commitで復旧する。今回統合しない。

### 登録、切替、再開手順案

1. Issue #3成果物・候補本文・CSV・Issue #4範囲・未確定事項をユーザーがレビューする。
2. 候補件数/本文/担当分割/仕様判断/親子/依存/main-work方針を承認する。承認前に候補issueを作らない。
3. #1配下に移行実施用Sub-issue案4件を登録し、正式番号と依存をGETで確認する（本Issueでは未登録）。
4. 専用Sub-issueでmain/work整合を行う。WBS基準の変更が必要なら再集計し承認を得る。
5. 短期WBS freeze期間を決め、final SHA・ハッシュ・ID/status/type/actor/parent/depends_on/完了条件/Human記録を保存。承認基準051282eから差分があれば再設計を止め、候補表更新と承認を得る。
6. GitHub全Open/Closed Issueで安定仮IDを検索し、親候補/rootを作成後に子を逐次作成。Issue本文に仮IDと旧WBS IDを含める。
7. 各POST直後に実Issue番号/URLをledgerへ記録してGETする。親子関係はGET後、未登録の場合のみ追加して再GET。グラフ検査と承認後に依存関係を追加。
8. POST応答紛失時は仮IDで再検索し、見つからないと確認するまで再POSTしない。作成成功/CSV更新失敗ならAPI状態から対応表を復旧する。429/Retry-After、通信、401/403、422を区別し、部分成功で中断したら作成済みIssueを残して位置を記録する。
9. GitHubから全候補を再取得し、正式番号、URL、Open/Closed、親/依存を表へ同期。完了642履歴、未完了131、task110、group21、Human、分割/統合、#4重複範囲を照合する。
10. ユーザーが移行結果をレビューする。正本切替承認まではWBSを進捗正本として維持し、二重更新しない。
11. 別のfreezeで最終WBS SHA/hashを固定し、全件照合後にAGENTS/PROJECT/関連文書を更新。WBSはhistory参照可能に保存、docs/*.mdは仕様正本のまま。ツール/CIの廃止は別承認にする。
12. validator/generator/tests/CI/API/リンク/Human証跡監査とユーザー最終受入の後にだけ正本切替成立。Issue #1は親固有受入とユーザー承認後にCloseする。

切替成立にはfinal snapshot固定、773 ID全件追跡、完了642履歴維持、未完了131のGitHub再取得可能性、group/Human/分割/階層/依存突合、対応表同期、全検証成功、Human結果、明示承認、WBS更新停止とIssue運用開始が必要。欠ければ切替延期。途中で失敗したら作成済みIssueを削除/Closeせず、ledgerとGitHubを仮IDで照合し、対応表をサーバー状態から修復する。切替前失敗ならWBSを正本のままにする。切替後に重大障害があればIssue更新を停止し、保存WBS snapshotへ通常commitで一時復帰しユーザー承認を得る。force pushや履歴巻戻しはしない。WBS/tasks、schema、reports/wbs.md、ツール、テスト、CIは本設計では変更/削除/履歴化しない。

### Issue #3の完了条件評価とユーザー判断

| Issue #3条件 | 設計上の結果 | 評価 |
|---|---|---|
| 件数/階層/粒度/順序/切替/運用/検証/中断 | 本書と41候補本文で設計案を記載 | ユーザーレビュー待ち |
| 全WBS IDと分割/統合時の旧ID保持 | 773一意行、完了642履歴、未完了131候補、分割先を主CSVに記録 | 機械検証待ち |
| Sub-issue/依存の操作と権限を記録 | #3親子をGET確認、API/権限/未試験範囲を記載 | 依存書込は未検証 |
| 大量登録前のレビュー可能性 | 全41候補の本文案、CSV、未確定事項を用意、候補issue未作成 | ユーザー承認待ち |
| 計画とCSVの照合、Issue番号/リンク/参照/重複 | 今回の機械検証で照合 | PASS: 773 unique rows、41 unique virtual IDs、親edge32、relation135、実在issue番号#4のみ、仕様参照切れ0 |
| git diff --check | 実行する | PASS（最終差分） |
| Issue #1 Openと正式親子関係の再取得 | #1/#3 Open、#3 parent URL=#1 | 確認済み |

### 最終検証記録（work、調査SHA fc1919f）

- python3 tools/validate_wbs.py: PASS、errors=0、warnings=0。
- python3 tools/generate_wbs_markdown.py: PASS。reports/wbs.mdのSHA-256は生成前後ともb18e814162b176a8dc5368bfa046d5cb8bca2725a42e4c6114eb8747ca734106で、既存生成物に差分なし。
- main既存validator（SHA 2a5fbcbc396c38c3ced8983751dd93b4f8583897）: errors=5/warnings=0。01570の任意local音源2参照と01594の履歴生成ROM3参照。main generatorはvalidation failureで生成を拒否し、WBS一覧は更新されなかった。workのPASSと区別して記録する。
- 標準テスト: 387件PASS、skip 1。fresh worktreeで最初に走らせた際は.gitignore対象obj/の手動生成ASMがなく12件がFileNotFoundErrorとなった。tools/README.mdの既存生成手順で5つのBGM fixtureとSFX ASMをobj/に生成して再実行し全件成功。tests/codeの変更や緩和はしていない。
- git diff --check: PASS。
- 機械突合: WBS 773 ID unique、complete642/incomplete131、group/task128/645、未完了group/task21/110、Codex/Human task100/10。CSVのwork/main状態・種別・担当・parent・depends_onは対応する基準SHA snapshotと一致。main-only ID 0、work-only 4。仕様参照切れ0。
- 候補・関係検査: 仮ID41件一意、WBS対応候補37件、正式親子案32辺、自己依存/欠落参照/親子循環/依存循環0、未完了131全件に移行候補、完了642全件は履歴で候補なし。candidate linkに実在しない新規Issue番号なし。
- CSV内のmain/work WBS source/completion/evidence固定URL 4,626件は正しいブランチ基準SHAと一致し、ファイル・行anchor範囲が存在することを確認。仕様参照切れ0。関連ファイル不在は01570の任意音源2件、01594の履歴ROM3件。
- 関連ファイルの不存在5件は未解決の実行障害ではなく、Issue #2の記録と同じ任意local音源2参照およびGit管理外の履歴ROM3件（01594）。その一方でspec参照切れは0。
- wbs/tasks、reports/wbs.md、src/、ゲーム詳細仕様docs、validator/generator、AGENTS.md、PROJECT.mdに変更なし。

設計上の未決事項と実作業/通信失敗は区別する。レビュー・承認待ちは設計成果の失敗ではない。

ユーザー承認事項は、37 WBS候補+4移行実施候補の件数/本文、01608〜01612の担当分離、固定パズル製品判断、#4の部分重複範囲、5件の未完了WBS依存と20件の追加順序案、候補ラベル/assignee/close方針、main/work通常merge時期、WBS freeze window/新SHA時の再承認、正本切替・WBS履歴方式・AGENTS/PROJECT/validator/CI変更。Issue #3では候補登録・ゲーム/仕様/WBS変更・ブランチ統合・正本切替・Issue #4変更をしない。#1/#3 Open、#2 Closedを維持する。

## Issue #3設計レビュー指摘対応（2026-12-01）

### 対象・現在状態

本節は、前回設計公開SHA work=`6751bb25821b91db915a7e6b7c3fd383e16992ed` へのレビュー7項目を部分修正した現在の設計であり、Issue #2の棚卸し履歴と前回Issue #3設計は上記のとおり保持する。作業基準・反映先はwork。承認済みWBS基準SHAは`051282e0a28a69c07f7295579cbee37959c73506`。Issue #2はClosed、Issue #1/#3はOpen、#4はOpen。公式REST `GET /repos/ak-sekine/pocket-sweeper/issues/1/sub_issues` を再取得し、#2（Closed）と#3（Open）の双方で`parent_issue_url`がIssue #1を指すことを確認した。レビュー開始時のwork/main refはそれぞれ`6751bb25821b91db915a7e6b7c3fd383e16992ed` / `2a5fbcbc396c38c3ced8983751dd93b4f8583897`。WBS正本は変更しない。最新refへの変更有無はpush直前に再取得する。

移行対象は773 ID（complete642/incomplete131、group128/task645、未完了group21/task110、未完了Codex task100/Human task10）。642件と既存Human証跡は履歴保持、未完了Human作業は実施結果を要求せず未完了のまま条件・担当・証跡手順を移す。移行受入とゲーム開発/リリース受入は別判定である。

### 7項目の設計変更

1. **BGM実装重複**: `MIG-BGM-CODEX-INTEGRATE-001` はHuman作曲済み曲データの変換・配置・ROM組込みだけを担当する。`MIG-SOUND-RUNTIME-BGM-001` はtitle/game/clear等のゲーム状態から既存再生routineを呼ぶevent routingだけを担当し、曲データ変換・配置をしない。Human final listenは両方が受入済みの同じROMを確認する。WBS-001-01611の曲間品質判断は作曲後かつ組込み前、Human final listenは統合・runtime後。WBS-001-01612はCodex統合とHuman最終試聴に分割し、01643/01648/01649/01650はruntime側に一意に置く。
2. **研究とproduction**: `MIG-MUSIC-RESEARCH-001` を独立rootとする。WBS-001-01684本文はproduction BGM完成が目的でないと明記しており、production BGMを研究に依存させる仕様根拠は見つからない。元WBS `parent=WBS-001-01441` はCSVのsource fieldに保持するが現行Issue親子へ転用しない。`MIG-BGM-001`とはrelated linkのみで、blocking/sub-issue関係は作らない。01684やMaple Leaf Rag研究の未完了はBGM/ゲームreleaseをblockしない。
3. **依存関係**: WBS由来の3つの未完了間関係を対応先へ保持し、01754の親group依存は実作業childにも直接設定するためGitHub上は4 target blocker assignmentsを提案する（親からchildへの自動継承は仮定しない）。同一Issue内の01757→01758→01759はchecklist順序、完了WBS prerequisiteは固定履歴参照。追加順序案37関係（必須36、推奨1）を候補文書に列挙し、先行/後続・理由・未完了時の影響を記載した。BGM曲作成→ROM統合、曲作成→Human曲間review、Codex入力確認/ Human review→統合、統合とruntime→Human listenを区別する。runtimeのevent hook実装は統合と並行可能だが、実asset end-to-end確認は後。ROM layout実作業childにE2E prerequisiteを直接設定。テスト計画は先行して作り、最終テスト実行はユーザー承認済みrelease scopeに含める対象機能/Human gate後に行い、READMEは最終テスト結果反映後に完了する。
4. **移行受入条件**: 移行登録・照合・cutover・post-cutover受入で必要なのは完了642件の履歴と既存Human証跡の保持、未完了131件の作業/担当/条件/証跡の正確な対応、未完了Human作業が未完了として記録されること、全件・関係照合、ユーザーの移行承認。BGM制作/試聴、未実装機能の実機確認、研究、ゲームreleaseは移行完了条件から除外する。既存のHuman証跡は改変せず参照可能にし、移行後Human実施が必要な項目は未完了issueに残す。
5. **正本切替**: 候補文書と本計画にA-Eを明記。A準備ではWBSのみ進捗正本、登録済みIssueは準備状態。B freezeではWBSとゲームIssueの双方の進捗を停止し、WBS最終SHA/blob/hash・対応表hash・全Issue Open/Closedの本文/コメント/assignee/親子/依存・ページ総数を固定する。freeze中の更新はfreezeを無効化し、差分反映・全検証・影響時のユーザー再承認後に新freezeを開始。移行運営Issueの監査報告はゲーム進捗更新と分離。Cでは全件/関係/Human証跡/未完了Human条件・運用文書/検証を確認してユーザーの明示cutover承認を得る。Dで承認済み運用文書を通常commit反映し、UTC成立日時、branch/commit、WBS最終SHA・総SHA-256、mapping SHA/blob/総SHA-256、GitHub API取得日時/総件数/Open/Closed/関係監査、既存/未完了Human条件、承認permalink、進捗再開時刻を記録する。全項目が揃うまで切替不成立かつゲーム進捗更新を再開しない。EではIssues唯一の進捗正本で監査開始し、WBSを変更不能な履歴として参照する。切替成立とIssue #1 closeは別判定。
6. **rollback**: 過去WBS snapshotへの単純巻戻しを禁止する。順序は、(1) Issue進捗更新停止、(2) 全Open/Closed Issueの本文/全comments/state/assignee/labels/親子/依存をページ取得し保全、(3) cutover後の進捗/新規作業/条件・担当変更/Human証跡を抽出、(4) WBS/CSV snapshotとID別diff、(5) Issue分割/統合によりWBSへ戻せない情報を特定、(6) 情報を失わない復旧案と正本案、(7) ユーザー承認、(8) 通常commitで前進復旧、(9) 正本/全対応・関係を再検証、(10)承認後のみ更新停止解除。安全に復元できない情報があれば旧WBSへ強制復帰せずGitHub Issue状態とsnapshotを保全して判断待ちにする。rebase/force push/history rewriteなし。
7. **登録二重防止**: 安定MIG ID + 旧WBS ID list + scope/body SHAを照合キーにする。将来のappend-only ledger案`reports/wbs-github-issues-migration-ledger.csv`へ、POST前intent、仮ID/WBS IDs/body hash/親/依存、試行時刻、response/issue number/URL、GET確認、関係確認、CSV commit、cursor/page情報を保存し、POSTごとに通常commitで永続化する。単一registrar/lockで並列POSTを防止。応答紛失時は仮ID検索に加えてGitHubのOpen/Closed issue list API全ページをpaginationして取得し、仮ID・WBS IDs・作業範囲を確認する。一致が見つかればIssueを再GETしledger/CSVを復旧して再POSTしない。検索非該当だけでは再POSTしない。全ページ成功・最新状態が完全に照合されても判断が曖昧なら停止してユーザー判断を得る。レート制限/部分応答/通信/認証/権限/validation error時はPOST再試行せず状態を保全する。台帳とCSVがずれたときはGitHubを再取得し既存番号を復元してから続行する。

### 候補件数・階層・作業単位の公開時比較

| 項目 | 公開設計時（6751bb2） | レビュー後 | 理由 |
|---|---:|---:|---|
| WBS対応候補Issue | 37（parent9/work28） | 38（parent9/work29） | 01660のtest planとfinal executionを分離。 |
| 移行運営Issue案 | 4 | 4 | 変更なし、未登録。 |
| 仮Issue本文総数 | 41 | 42 | 1 test plan案を追加。全てdraft。 |
| WBS候補親子辺/root | 32/5 | 32/6 | test planをrelease parentへ追加した後、01684研究をBGM parentから外し独立rootにする。net edgeは同じでrootが1増加。 |
| Issue #1配下の移行Issue parent edges | 4 | 4 | Phase案4件を維持（未登録）。 |
| task checklist work units | 114 | 115 | 01660 plan/execution分割を追加。unique incomplete task110件は不変。5 split IDs: 01608/9/10/12/01660。 |
| group acceptance units | 21 | 21 | 未完了groupの固有目的/条件を維持。 |
| Human関係candidate / Human work units | 11/14 | 11/14 | 責務変更なし。 |
| WBS由来のformal blocker assignments | 3 | 4 | 01754 parent dependencyをROM-layout implementation childにも直接設定。underlying WBS edgesは同じ。 |
| WBS外の追加順序関係 | 20 | 37（mandatory36/recommended1） | BGM、release test/README、最終検証対象group固有受入の先行条件を追加。不要なhuman-create→Codex-support blockerは設けず、human-create→integrationを必須化。 |

完了済み642 IDは履歴のみ、未完了131 IDは全件追跡する。38 WBS候補の親子edge32/root6にPhase案4件の#1 parent edgeを加えた将来提案は合計36 edge。実Issue作成は0件。WBS-001-01660の主CSV行は1件のまま複数移行先とchecklist識別子を持つ。

### 更新されたファイルとCSVの要点

- `docs/wbs-github-issues-issue-candidates.md`: 42件の具体的本文案、責務別Issue、親子/依存、A-E切替、rollback、idempotent ledger案、Phase案の受入条件をレビュー後設計として反映。
- `reports/wbs-github-issues-mapping.csv`: 773一意WBS ID行を維持。01608-01610はHuman作曲とCodex入力追跡を区別、integrationはHuman create/Codex support/Human review後、Human listenerはintegration/runtime後。01684は元WBS親01441をsource fieldに保持し、Issue parentなしでBGM関連linkを設定。01660はplan/test両案と別checklist識別子、READMEはfinal test後。
- Issue #2および設計前のIssue #3検証結果・件数・コメントを削除していない。旧記述は当時のスナップショットであり、本節を現行設計とする。

### 承認待ち・この変更で行わないこと

レビュー案はまだユーザー承認前。候補Issue作成、依存の一括登録、正本切替、WBS状態/担当変更、ゲーム実装/仕様変更、Issue #4更新、main/work統合は行わない。Issue #3をOpenのまま維持し、候補構成・未確定要件・運用方針・切替/rollback/登録プロトコルへのユーザー承認を待つ。

## Issue #6 登録用freeze・実施記録（2026-12-01）

Issue #6の明示的な実行承認とIssue #3の最終設計受入に基づく登録用freezeを`2026-12-01 16:52:33 UTC`に開始した。対象はWBS正本 `wbs/tasks/*.md` とその進捗フィールド、移行対象ゲームIssueの開発進捗、Human試聴/実機確認結果、移行候補内容。Issue #1/#6への登録監査報告、逐次Issue登録と公式親子/依存API操作、台帳・対応表の照合は許容。WBS正本の進捗正本はfreeze中も維持し、正本切替用freezeはIssue #7で別途行う。

- 承認済みWBS基準SHA: `051282e0a28a69c07f7295579cbee37959c73506`
- 登録開始時にGitHub APIで取得したwork SHA: `ada211e852e33d76a3cce5595a66b4bcbe4c304f`（mainと統合候補branchも同SHA）
- WBS task 773 path + NUL + file SHA-256 + newline manifest: `ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`
- 登録前対応表SHA-256: `c1a8058934bd2070ef53552ac0b5b418c5baa985cb828893eb1f76f479b1fcc4`
- 承認済み候補本文（5a610…時点）SHA-256: `b8a2f2dccbfd19bdc4e4f453336df8334e55a8c3a5f47138f7426983ef025ba4`
- freeze開始時の候補・対応表・計画書のhashを保存し、承認済みBGM受入境界の明示、#4部分重複範囲の明確化、本登録に伴う状態追補だけを行う。freeze中に第三者がWBS・ゲームIssue進捗・候補を変更した場合はfreezeを無効とし、追加済みIssueを削除/closeせず差分照合後に再開条件を提示する。

### 登録直前の既存Issue一覧（GitHub公式`issues?state=all&per_page=100`）

取得日時: `2026-12-01 16:52:33 UTC`。page 1は8件、page 2は0件（合計1非空ページ、全8 Issue、Pull Request 0）。既存Issueは下記8件だけで、#1→#2/#3/#5/#6/#7/#8の正式な親子関係を維持。依存は#6 blocked-by #5、#7 blocked-by #6、#8 blocked-by #7で、両方向GETで確認した。

| # | タイトル | 状態 | コメント数 |
|---:|---|---|---:|
| 1 | WBSによる進捗管理をGitHub Issuesへ移行する | Open | 7 |
| 2 | WBS棚卸しと移行対応表の作成（Issue #1） | Closed | 3 |
| 3 | GitHub Issuesへの移行設計と実施計画の策定（Issue #1） | Closed | 3 |
| 4 | [Web] 固定ROM同梱のGBエミュレータWebアプリをGitHub Pagesへ自動公開する | Open | 0 |
| 5 | main/workの変更を保全して作業基準ブランチを整える | Closed | 3 |
| 6 | 承認済み移行計画からIssueを登録して全件照合する | Open | 0 |
| 7 | GitHub Issues正本への切替とWBS履歴化を実施する | Open | 0 |
| 8 | 移行結果の最終検証・ユーザー受入を完了する | Open | 0 |

Issue #1–#8それぞれの本文・状態・全コメントを再取得した。#3の最終設計受入はcomment 7315465008、#5の最終受入はcomment 7318015138。Issue #4の本文はWeb固有スコープとして確認し、作業範囲・受入・依存・状態は変更しない。詳細な登録・照合結果は [Issue #6 registration verification](wbs-github-issues-registration-verification.md) と append-only台帳を参照。


## Issue #6 登録実施結果（2026-12-01）

Issue #3の承認後、「未登録」「ユーザー承認待ち」と記した設計時点の状態は履歴として保持する。Issue #6の実施承認を受け、WBS候補38件をGitHubへ逐次登録し、全件GET・正式関係・773行対応表を照合した。最新の実番号一覧と検証結果は[`docs/wbs-github-issues-registration-verification.md`](wbs-github-issues-registration-verification.md)、append-only操作記録は[`reports/wbs-github-issues-migration-ledger.csv`](../reports/wbs-github-issues-migration-ledger.csv)。

- 38/38新規WBS IssueはOpen。labelは既存9種類から選択、assigneeは全件未設定。移行実施Issue #5〜#8は再作成していない。
- 正式なSub-issueは32辺、root6、親候補9。Issue #1既存の#2/#3/#5/#6/#7/#8との関係を保持し、開発Issueを一括で#1配下にしない。
- 必須blocked-byを37辺登録。WBS明示4辺+重複排除後の追加順序必須33辺。推奨順序1件は本文記載のみ。既存phase依存3辺は登録し直していない。
- 主対応表は773 IDの一意行と従来のsnapshot値を保持し、実番号/URL/checkbox/親/依存/担当/結果/部分重複/分割情報を追加。complete642はSHA固定履歴参照だけで新規Issueなし。incomplete131はgroup21、task110/115 work unitsを対応。
- BGM responsibilities: #30 Codex曲データ統合、#41 Codex runtime、#31 Human SameBoy最終試聴。#30/#41開発は並行可、実資産確認は両実装後。Human試聴条件は消さず後続Human Issueへ集約。
- #4はWeb固有起動・読込・ブラウザ・Pages・Web説明/検証を保持。01660のゲーム全体test #43/#44と01664のゲーム全体README #46は新規候補に残し、#4へ完全移行しない。Issue #4は更新していない。
- Issue #1/#6はOpenを維持。Issue #6の自動登録/関係/照合チェックは完了扱い、最終ユーザーレビューは未完了のまま。Issue #7の正本切替は未着手。
