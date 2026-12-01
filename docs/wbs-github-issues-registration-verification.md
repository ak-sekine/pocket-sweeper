# Issue #6 移行登録・全件照合記録

## 基準・承認・作業環境

- 作業日: 2026-12-01 UTC
- 承認済みWBS基準: `051282e0a28a69c07f7295579cbee37959c73506`
- 承認済み移行設計: `5a610acc9346b06762656e098e521a5d41bb16cb`
- Issue #3 最終設計受入: [comment 7315465008](https://github.com/ak-sekine/pocket-sweeper/issues/3#issuecomment-7315465008)
- Issue #5 最終受入: [comment 7318015138](https://github.com/ak-sekine/pocket-sweeper/issues/5#issuecomment-7318015138)
- GitHub上の登録開始work SHA: `ada211e852e33d76a3cce5595a66b4bcbe4c304f`
- mainと`codex/issue-5-integration`の登録開始SHA: 同じく `ada211e852e33d76a3cce5595a66b4bcbe4c304f`
- 元workspace: `/workspace/pocket-sweeper` のローカル`work` HEAD `2a5fbcbc396c38c3ced8983751dd93b4f8583897`、未コミット変更なし。これを作業基準とはせず保持。
- 隔離worktree: `/workspace/pocket-sweeper-issue6`、`ada211e…`から作成した`codex/issue-6-registration`。GitHub上の実際のbranch SHA、local HEAD、remote-tracking refを区別して記録する。

## 登録用freeze

- 開始: `2026-12-01 16:52:33 UTC`
- 範囲: `wbs/tasks/*.md`と進捗値、移行対象ゲームIssueの開発進捗、Human試聴/実機確認の進捗反映、候補本文・対応表に対する別作業者の更新。
- 許可: Issue #1/#6への移行報告、逐次Issue作成、親子/依存API操作、対応表・台帳・検証記録の更新。
- WBS正本は`wbs/tasks/*.md`のまま。GitHub IssuesはIssue #7による別途正本切替が成立するまでゲーム進捗更新に使わない。
- WBS task path+SHA-256 manifest（path + NUL + raw file SHA-256 + newline）: 773 files, `ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`。
- 登録開始直前のmapping SHA-256: `c1a8058934bd2070ef53552ac0b5b418c5baa985cb828893eb1f76f479b1fcc4`。
- 候補本文のfreeze直前hash: `dca3c5820e16e2e9e07826eb11ae266f6acc1e085d16f54e2bb0cec6f637c540`。承認済みsource本文（設計SHA `5a610acc…`）の初期hashは `b8a2f2dccbfd19bdc4e4f453336df8334e55a8c3a5f47138f7426983ef025ba4`。
- freeze中に他の作業者がWBS・ゲーム進捗・候補を変更した場合はfreezeを無効とし登録を止める。作成済みIssueは削除/closeせず、差分照合と再開条件を提示する。

## 登録前GitHub全件取得・重複検査

2026-12-01 16:52:33 UTCに公式REST `GET /repos/ak-sekine/pocket-sweeper/issues?state=all&per_page=100&page=N`をページ取得。非空1ページ、2ページ目0件、全Issue 8件、Pull Request 0件。全8 Issueの本文・状態・全コメントを再取得した。Issue #1～#8の番号/タイトル/状態/コメント数は移行計画書のfreeze表を参照。

既存正式関係は#1→#2/#3/#5/#6/#7/#8。#5 blocked-byなし、#6 blocked-by #5、#7 blocked-by #6、#8 blocked-by #7。各blocked_byとblockingをGET。Issue #1のSub-issues GETにも既存6件を確認した。Issue #5～#8のSub-issues GETは空。既存ラベルは`bug`, `documentation`, `duplicate`, `enhancement`, `good first issue`, `help wanted`, `invalid`, `question`, `wontfix`。assigneeは新規Issueに設定しない。

### Issue #4の重複境界

Issue #4はWeb版固有の固定ROM起動/読込、ブラウザ入力、GitHub Pages公開、公開artifact/settings、Web構成・公開URL・ライセンス・更新説明、およびWeb固有自動/ブラウザ検証を扱う。WBS-001-01660はGBゲーム全体の事前テスト計画と最終実行、WBS-001-01664はゲーム全体のREADME最終版を保持する。Web固有作業のみ#4に残し、両WBSを#4へ完全移行しない。Issue #4の範囲・受入・依存・状態は変更しない。

## BGM最終設計修正

Issue #3最終受入コメントの引継ぎにより、BGM統合（承認済み曲データ変換・ROM配置/組込み・機械/build検証・入力/生成物/ROM SHA記録）、runtime（状態イベント接続、routine呼出、遷移/再開/停止の機械検証・RGBDS build・自動test）、Human最終試聴（両実装後の統合ROMをSameBoyで確認し、音質/音量/切替/音切れ/重複再生、実施者/環境/ROM SHA/結果を記録）を分離した。曲統合とruntimeは並行可能。実資産end-to-end検証とHuman試聴は両方の実装後。runtime完了に後続Human試聴完了を要求しない。WBS-001-01612、01643、01648～01650は保持。Human関係候補の集計は11 Issue/14 work unitsのまま。

## 登録開始前に固定した予定値（履歴）

以下は登録開始直前に記録した予定値である。未開始という表現は登録前の時点を示し、現在の実績は本書末尾の「登録実績・全件照合」に記録する。

- 登録予定: WBS対応38件（parent9、root6、作業29）。移行用Issue #5～#8は再登録しない。完了済みWBS642件を新規Issueにしない。
- WBS対応Issueの親子: 32 edges。WBS対応Issue間の依存見込みはWBS由来4 blocker assignments + 追加順序の重複排除後33必須辺 = 37新規必須辺。追加順序の推奨1辺はblocked-by登録せず本文に保持。既存phase依存3辺は再登録しない。
- WBS照合: 773 rows/773 unique IDs、complete642/incomplete131, group128/task645, incomplete group21/task110, incomplete Codex task100/Human task10。分割5 IDを含む未完了task110 ID→115 work unitsを照合予定。
- 例外、試行、API応答、投稿後GET、Issue番号/URL、正式関係、対応表同期、最終SHA、テスト、freeze終了時刻、Issue #7引継ぎ: 登録後に追記。

逐次登録台帳: [reports/wbs-github-issues-migration-ledger.csv](../reports/wbs-github-issues-migration-ledger.csv)。初期状態: header only、POST試行なし。

## 登録前検証

- `python3 tools/validate_wbs.py`: PASS、errors 0 / warnings 0。
- `python3 tools/generate_wbs_markdown.py`: PASS。`reports/wbs.md` SHA-256は`b18e814162b176a8dc5368bfa046d5cb8bca2725a42e4c6114eb8747ca734106`のまま。
- 標準テスト初回はfresh worktreeの`obj/`生成ASM不足により12件がFileNotFoundError。`tools/README.md`の既存JSON→ASM/SFX生成手順で5 BGM fixtureとSFX fixtureを生成後、標準`python3 -m unittest discover -s tests`は387 passed / 1 skipped。
- `git diff --check`: PASS。
- WBS source manifestは773 filesで承認済み値と一致。WBS正本、`reports/wbs.md`、AGENTS.md、PROJECT.md、仕様/実装/assets/tests/CIに差分なし。
- freeze開始時の候補本文hash `dca3c582…`（上記承認済みBGM境界と#4部分重複の最小明確化を含む）、対応表hash `c1a80589…`。登録済み候補としての最終候補本文はcommit `7d11c8a`でworkへpush済み。Issue POSTはこれから逐次実施する。

## 検索による重複確認・開始時snapshot

38個すべての仮IDでGitHub issue search（`repo:ak-sekine/pocket-sweeper is:issue <stable-id>`）を実施。検索に現れた17件は移行管理Issue #1/#3/#6の承認済み設計・実施本文/コメント中の参照で、独立したゲーム作業Issueの実体ではない。該当仮ID/参照先は次のとおり。

| 検索仮ID | 管理Issue参照 |
|---|---|
| MIG-SOUND-001 | #3, #6 |
| MIG-BGM-001 | #1, #3, #6 |
| MIG-BGM-HUMAN-CREATE-001 | #6 |
| MIG-BGM-CODEX-INTEGRATE-001 | #1 |
| MIG-BGM-HUMAN-LISTEN-001 | #3, #6 |
| MIG-SOUND-RUNTIME-001 | #3, #6 |
| MIG-SOUND-RUNTIME-BGM-001 | #3, #6 |
| MIG-RELEASE-001 | #1, #6 |
| MIG-RELEASE-TEST-001 | #1 |
| MIG-RELEASE-README-001 | #1 |

他の28仮IDはsearch hitなし。全8 Issue本文/全16コメント、state=allの全Issue inventoryも照合し、同じゲーム作業範囲・受入条件を持つ実体は見つからなかった。#4のみ上記Web固有範囲に対する部分重複候補。#1/#3/#6の文書・コメント上の参照は既存Issue重複と数えず、同一Issueを作り直す対象にもしていない。

登録直前の監視snapshotはGitHub上work=`68e30fd91e8148355b23db2ca2130aba8691f546`、main=`ada211e852e33d76a3cce5595a66b4bcbe4c304f`、`codex/issue-5-integration`=`ada211e852e33d76a3cce5595a66b4bcbe4c304f`で、全Issue1ページ8件/コメント合計16件。既存8 Issueごとに本文、状態、ラベル、assignee、親子、両方向依存、全コメントを含む正規化snapshot hashを作成した（freeze監視baseline SHA-256 `f3d602513662d3d1e11dd6402ca432599517b91313c940948c76886c9267d43f`）。各Issue snapshot hash: #1 `d17e39f2…`, #2 `0a679758…`, #3 `001ea084…`, #4 `c448e88a…`, #5 `77727d1c…`, #6 `9663ec7e…`, #7 `151bf6ab…`, #8 `85ddd631…`。登録中は旧8 Issueの状態変化をこのbaselineと比較する。


## 登録実績・全件照合（2026-12-01）

### 完了状態とfreeze

- 承認されたWBS対応Issue 38/38件を、親候補を先にする逐次single-registrarで作成。全IssueはOpen。新規Issueでassignee設定なし、既存ラベルのみ使用。
- 登録用freeze開始: `2026-12-01 16:52:33 UTC`。範囲は`wbs/tasks/*.md`・WBS進捗、対象ゲームIssueの開発進捗、Human試聴/実機結果、候補/対応表の別作業者変更。管理Issueへの報告、今回の登録・関係・照合は許可。
- 登録開始時点のGitHub work SHA `ada211e852e33d76a3cce5595a66b4bcbe4c304f`。初回のGitHub作業前に開始snapshotはlocal workspace `work` HEAD `2a5fbcbc396c38c3ced8983751dd93b4f8583897`と分けて取得。元workspaceは変更せず、承認SHA起点の隔離worktree `/workspace/pocket-sweeper-issue6` を使った。
- Issue作成と関係/body同期を終えたwork SHA: `bf5c7dca6924bb55d2fe4dc508af9df31b3c7d89`。mapping/candidate/plan/verificationの初回成果commit `7c3a7a7ddd9835fa23875dbe25f57fc1e8f694f5` はGitHub `work`で確認済み。mapping-synced台帳行と本記録のfreeze終了追補を含む最終commitはworkへのpush後、Issue #1/#6報告コメントと最終実行記録に記載する。
- `main`と`codex/issue-5-integration`は開始SHA `ada211e852e33d76a3cce5595a66b4bcbe4c304f`を維持する。default branch `main`。Issue #1–#8は開始時8件/PR 0。REST state=allで1ページ8件、次ページは0件。開始時の総comments 16。
- 登録開始時のWBS manifestは773 task Markdown、SHA-256 `ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`（値は承認済み`ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`と一致）。登録開始mapping SHA `c1a8058934bd2070ef53552ac0b5b418c5baa985cb828893eb1f76f479b1fcc4`。candidate freeze SHA-256 `dca3c5820e16e2e9e07826eb11ae266f6acc1e085d16f54e2bb0cec6f637c540`。
- 既存8 Issueの本文/状態/コメント/labels/assignee/親子/両方向依存 snapshot SHA-256は`f3d602513662d3d1e11dd6402ca432599517b91313c940948c76886c9267d43f`。登録途中に開始時Issue 1–8のゲーム作業範囲、開発状態、コメントの予期しない変更なし。Issue #4はOpenのまま、範囲・受入・依存変更なし。

### 登録前調査、重複検査、修正差分

- 公式`GET /issues?state=all`全ページ: 開始時8 Issue、PR 0。stable仮ID38件すべてをGitHub Issue searchで照合。28件hitなし。残る17件のhitは承認済み移行の文章参照で、既存ゲーム作業Issueとの重複でない。Issue #4だけWeb固有作業と部分重複し、#4のscopeは変更していない。
- WBS baseline SHA `051282e0a28a69c07f7295579cbee37959c73506` は承認値のまま。migration document source SHA `5a610acc9346b06762656e098e521a5d41bb16cb` はIssue #3承認済み設計のまま。Issue #2/#3/#5のClosed/completed状態と最終受入コメントは開始時に確認し、履歴を保持。Issue #6は#5にblocked-by、#7は#6、#8は#7。#1の既存Sub-issuesは#2/#3/#5/#6/#7/#8。これらの関係を保持し、38ゲームIssueを#1へ追加していない。
- Issue #4部分重複: `WBS-001-01660`の#43計画/#44ゲーム全体testと`WBS-001-01664`の#46ゲーム全体READMEを維持。#4はWeb版起動/ROM読込/ブラウザ入力/Pages公開/公開説明文書/Web検証のみ。#4への全移行、#4を必須依存にすること、#4 body/状態変更はいずれもなし。
- BGM差分根拠はIssue #3最終受入コメント（`7315465008`）の引継ぎ。変更前はruntime候補にもSameBoy Human試聴が入り、統合とruntimeの責務・順序が曖昧だった。変更後は#30 Codexが曲データ変換/ROM配置/機械・build検証/入力・生成物・ROM SHA記録、#41 Codexが状態イベント/routine/遷移/再開/停止の機械検証/RGBDS build、自動test、#31 Humanが両者完了後のSameBoy実音試聴と実施証跡を担当。runtime完了はHuman試聴を待たず、曲統合/runtime開発は並行、実資産end-to-end検証は両実装後。WBS-001-01612/01643/01648–01650は保持。Human tallyは11 Issue/14 work unitsで変化なし。

### 新規Issue実番号一覧

`reports/wbs-github-issues-migration-ledger.csv`にはintent/post-response/verified/relations-verified、各日時・応答・hash・GET確認をappend-only記録。Issue本文には実番号による親子/必須依存を追記し、追記前後のhashを分けた。

| 仮ID | 実Issue | タイトル | 担当区分 | 旧WBS数 | 実親Issue | 必須blocked-by | label |
|---|---:|---|---|---:|---|---|---|
| `MIG-GAME-BOARD-001` | [#9](https://github.com/ak-sekine/pocket-sweeper/issues/9) | 初回開封3×3安全領域を実装・検証する | Codex | 14 | root | なし | enhancement |
| `MIG-UI-001` | [#10](https://github.com/ak-sekine/pocket-sweeper/issues/10) | 入力リピート・SELECTの役割・未確定UI表示を整理する | Codex（仕様判断項目あり） | 4 | root | なし | question |
| `MIG-PUZZLE-001` | [#11](https://github.com/ak-sekine/pocket-sweeper/issues/11) | 固定パズルモードを完了する | none（親Issue） | 1 | root | なし | enhancement |
| `MIG-SOUND-001` | [#12](https://github.com/ak-sekine/pocket-sweeper/issues/12) | ゲームサウンドを完成する | none（親Issue） | 1 | root | なし | enhancement |
| `MIG-MUSIC-RESEARCH-001` | [#13](https://github.com/ak-sekine/pocket-sweeper/issues/13) | PD曲のGame Boy自動編曲方式を段階的に検証する | none（親Issue） | 1 | root | なし | enhancement |
| `MIG-RELEASE-001` | [#14](https://github.com/ak-sekine/pocket-sweeper/issues/14) | ゲームの最終検証・公開準備を完了する | none（親Issue） | 1 | root | なし | enhancement |
| `MIG-PUZZLE-VERIFY-001` | [#15](https://github.com/ak-sekine/pocket-sweeper/issues/15) | 固定パズルモード全体の受入検証を管理する | none（親Issue） | 1 | #11 `MIG-PUZZLE-001` | #24 `MIG-PUZZLE-RUNTIME-001` | enhancement |
| `MIG-BGM-001` | [#16](https://github.com/ak-sekine/pocket-sweeper/issues/16) | 初版BGMの制作・統合を完了する | none（親Issue） | 1 | #12 `MIG-SOUND-001` | なし | enhancement |
| `MIG-MUSIC-ARRANGEMENT-001` | [#17](https://github.com/ak-sekine/pocket-sweeper/issues/17) | NormalizedScoreからArrangementPlanを説明可能に検証する | none（親Issue） | 1 | #13 `MIG-MUSIC-RESEARCH-001` | なし | enhancement |
| `MIG-MUSIC-ROM-LAYOUT-001` | [#18](https://github.com/ak-sekine/pocket-sweeper/issues/18) | full-song ROMのsong data配置を解決する | none（親Issue） | 1 | #17 `MIG-MUSIC-ARRANGEMENT-001` | #34 `MIG-MUSIC-FULLSONG-E2E-001` | enhancement |
| `MIG-SOUND-RUNTIME-001` | [#19](https://github.com/ak-sekine/pocket-sweeper/issues/19) | BGM/SFXのゲーム内再生を完了する | none（親Issue） | 1 | #12 `MIG-SOUND-001` | なし | enhancement |
| `MIG-PUZZLE-MODE-SPEC-001` | [#20](https://github.com/ak-sekine/pocket-sweeper/issues/20) | 固定パズルのモード・画面遷移仕様を決める | Codex（製品判断待ちを含む） | 9 | #11 `MIG-PUZZLE-001` | なし | question |
| `MIG-PUZZLE-DATA-SPEC-001` | [#21](https://github.com/ak-sekine/pocket-sweeper/issues/21) | 固定パズル問題データとROM形式を決める | Codex（形式判断待ちあり） | 7 | #11 `MIG-PUZZLE-001` | #20 `MIG-PUZZLE-MODE-SPEC-001` | question |
| `MIG-PUZZLE-GEN-001` | [#22](https://github.com/ak-sekine/pocket-sweeper/issues/22) | 固定パズルデータ生成・検証ツールを作成する | Codex | 16 | #11 `MIG-PUZZLE-001` | #21 `MIG-PUZZLE-DATA-SPEC-001` | enhancement |
| `MIG-PUZZLE-CONTENT-001` | [#23](https://github.com/ak-sekine/pocket-sweeper/issues/23) | 承認済み固定パズル問題を制作・検証する | Codex（収録方針の判断あり） | 10 | #11 `MIG-PUZZLE-001` | #21 `MIG-PUZZLE-DATA-SPEC-001`、#22 `MIG-PUZZLE-GEN-001` | enhancement |
| `MIG-PUZZLE-RUNTIME-001` | [#24](https://github.com/ak-sekine/pocket-sweeper/issues/24) | 固定パズルのゲームフローを実装する | Codex | 13 | #11 `MIG-PUZZLE-001` | #20 `MIG-PUZZLE-MODE-SPEC-001`、#21 `MIG-PUZZLE-DATA-SPEC-001`、#22 `MIG-PUZZLE-GEN-001`、#23 `MIG-PUZZLE-CONTENT-001` | enhancement |
| `MIG-PUZZLE-VERIFY-CODEX-001` | [#25](https://github.com/ak-sekine/pocket-sweeper/issues/25) | 固定パズルの自動・機械検証を行う | Codex | 5 | #15 `MIG-PUZZLE-VERIFY-001` | #24 `MIG-PUZZLE-RUNTIME-001` | enhancement |
| `MIG-PUZZLE-VERIFY-HUMAN-001` | [#26](https://github.com/ak-sekine/pocket-sweeper/issues/26) | SameBoy・必要時の実機で固定パズルを確認する | Human | 2 | #15 `MIG-PUZZLE-VERIFY-001` | #25 `MIG-PUZZLE-VERIFY-CODEX-001` | enhancement |
| `MIG-BGM-CODEX-SUPPORT-001` | [#27](https://github.com/ak-sekine/pocket-sweeper/issues/27) | 人が作る初版BGM資産の機械的な追跡・入力確認を整える | Codex | 3 | #16 `MIG-BGM-001` | なし | enhancement |
| `MIG-BGM-HUMAN-CREATE-001` | [#28](https://github.com/ak-sekine/pocket-sweeper/issues/28) | 初版3曲をhUGETrackerで作曲・確定する | Human | 3 | #16 `MIG-BGM-001` | なし | enhancement |
| `MIG-BGM-HUMAN-REVIEW-001` | [#29](https://github.com/ak-sekine/pocket-sweeper/issues/29) | 初版3曲の音色・音量・チャンネル構成を人が比較する | Human | 1 | #16 `MIG-BGM-001` | #28 `MIG-BGM-HUMAN-CREATE-001` | enhancement |
| `MIG-BGM-CODEX-INTEGRATE-001` | [#30](https://github.com/ak-sekine/pocket-sweeper/issues/30) | 初版BGMの曲データを変換・配置してROMへ組み込む | Codex | 1 | #16 `MIG-BGM-001` | #28 `MIG-BGM-HUMAN-CREATE-001`、#27 `MIG-BGM-CODEX-SUPPORT-001`、#29 `MIG-BGM-HUMAN-REVIEW-001` | enhancement |
| `MIG-BGM-HUMAN-LISTEN-001` | [#31](https://github.com/ak-sekine/pocket-sweeper/issues/31) | 統合・再生処理済み初版BGMをSameBoyで最終確認する | Human | 1 | #16 `MIG-BGM-001` | #30 `MIG-BGM-CODEX-INTEGRATE-001`、#41 `MIG-SOUND-RUNTIME-BGM-001` | enhancement |
| `MIG-MUSIC-ARRANGEMENT-LISTEN-001` | [#32](https://github.com/ak-sekine/pocket-sweeper/issues/32) | 新ArrangementPlan ROMを人がSameBoyで試聴する | Human | 1 | #17 `MIG-MUSIC-ARRANGEMENT-001` | なし | enhancement |
| `MIG-MUSIC-STRUCTURE-LISTEN-001` | [#33](https://github.com/ak-sekine/pocket-sweeper/issues/33) | Structure-aware ArrangementPlan ROMを人がSameBoyで試聴する | Human | 1 | #17 `MIG-MUSIC-ARRANGEMENT-001` | なし | enhancement |
| `MIG-MUSIC-FULLSONG-E2E-001` | [#34](https://github.com/ak-sekine/pocket-sweeper/issues/34) | full-song JSONからUGE・ASM・ROMまでを機械検証する | Codex | 1 | #17 `MIG-MUSIC-ARRANGEMENT-001` | なし | enhancement |
| `MIG-MUSIC-FULLSONG-LISTEN-001` | [#35](https://github.com/ak-sekine/pocket-sweeper/issues/35) | full-song ROMを人がSameBoyで試聴する | Human | 1 | #17 `MIG-MUSIC-ARRANGEMENT-001` | #34 `MIG-MUSIC-FULLSONG-E2E-001` | enhancement |
| `MIG-MUSIC-ROM-LAYOUT-CODEX-001` | [#36](https://github.com/ak-sekine/pocket-sweeper/issues/36) | full-song song dataの配置を実装・機械検証する | Codex | 3 | #18 `MIG-MUSIC-ROM-LAYOUT-001` | #34 `MIG-MUSIC-FULLSONG-E2E-001` | enhancement |
| `MIG-MUSIC-ROM-LAYOUT-LISTEN-001` | [#37](https://github.com/ak-sekine/pocket-sweeper/issues/37) | full-song layout ROMを人がSameBoyで試聴する | Human | 1 | #18 `MIG-MUSIC-ROM-LAYOUT-001` | #36 `MIG-MUSIC-ROM-LAYOUT-CODEX-001` | enhancement |
| `MIG-MUSIC-TEMPO-RETEST-001` | [#38](https://github.com/ak-sekine/pocket-sweeper/issues/38) | tempo修正版抜粋ROMを人が再試聴する | Human | 2 | #17 `MIG-MUSIC-ARRANGEMENT-001` | なし | enhancement |
| `MIG-MUSIC-16SEC-LISTEN-001` | [#39](https://github.com/ak-sekine/pocket-sweeper/issues/39) | 承認済み16秒Maple Leaf Rag単旋律ROMを人が試聴する | Human | 2 | #13 `MIG-MUSIC-RESEARCH-001` | なし | enhancement |
| `MIG-SFX-001` | [#40](https://github.com/ak-sekine/pocket-sweeper/issues/40) | 初版ゲーム効果音のJSON資産を作成する | Codex | 9 | #12 `MIG-SOUND-001` | なし | enhancement |
| `MIG-SOUND-RUNTIME-BGM-001` | [#41](https://github.com/ak-sekine/pocket-sweeper/issues/41) | タイトル・プレイ・クリア時のBGMを再生する | Codex | 4 | #19 `MIG-SOUND-RUNTIME-001` | なし | enhancement |
| `MIG-SOUND-RUNTIME-SFX-001` | [#42](https://github.com/ak-sekine/pocket-sweeper/issues/42) | ゲーム操作イベントへ決定/キャンセル/マス/SFXを接続する | Codex | 8 | #19 `MIG-SOUND-RUNTIME-001` | #40 `MIG-SFX-001` | enhancement |
| `MIG-RELEASE-TEST-PLAN-001` | [#43](https://github.com/ak-sekine/pocket-sweeper/issues/43) | ゲーム全体の最終テスト計画・受入マトリクスを作成する | Codexが既存仕様/実装/テストから計画案を作成し、テスト範囲はユーザーが承認。GitHub assigneeは未設定。 | 1 | #14 `MIG-RELEASE-001` | なし | question |
| `MIG-RELEASE-TEST-001` | [#44](https://github.com/ak-sekine/pocket-sweeper/issues/44) | ゲーム本体の最終検証を実施して受入結果を記録する | Codex（範囲要判断） | 1 | #14 `MIG-RELEASE-001` | #43 `MIG-RELEASE-TEST-PLAN-001`、#11 `MIG-PUZZLE-001`、#12 `MIG-SOUND-001`、#16 `MIG-BGM-001`、#9 `MIG-GAME-BOARD-001`、#10 `MIG-UI-001`、#24 `MIG-PUZZLE-RUNTIME-001`、#15 `MIG-PUZZLE-VERIFY-001`、#26 `MIG-PUZZLE-VERIFY-HUMAN-001`、#19 `MIG-SOUND-RUNTIME-001`、#41 `MIG-SOUND-RUNTIME-BGM-001`、#42 `MIG-SOUND-RUNTIME-SFX-001`、#31 `MIG-BGM-HUMAN-LISTEN-001`、#45 `MIG-RELEASE-FLASHCART-001` | question |
| `MIG-RELEASE-FLASHCART-001` | [#45](https://github.com/ak-sekine/pocket-sweeper/issues/45) | 実機検証用フラッシュカートの有無と方針を判断する | Human | 1 | #14 `MIG-RELEASE-001` | なし | question |
| `MIG-RELEASE-README-001` | [#46](https://github.com/ak-sekine/pocket-sweeper/issues/46) | README最終版をゲーム全体の受入後に整備する | Codex | 2 | #14 `MIG-RELEASE-001` | #44 `MIG-RELEASE-TEST-001` | documentation |

### 正式Sub-issue関係（32辺）

親候補9件、root 6件。以下はGitHub Sub-issues API登録後の親子方向を個別GETし、親の重複・欠落・循環を確認した結果。`MIG-MUSIC-RESEARCH-001`は独立rootで、production BGM/release必須子ではない。Issue #1は移行管理の親であり、下記38件の一律親ではない。

| 親 | 子 | 結果 |
|---|---|---|
| [#11 固定パズルモードを完了する](https://github.com/ak-sekine/pocket-sweeper/issues/11) (`MIG-PUZZLE-001`) | [#15 固定パズルモード全体の受入検証を管理する](https://github.com/ak-sekine/pocket-sweeper/issues/15) (`MIG-PUZZLE-VERIFY-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#11 固定パズルモードを完了する](https://github.com/ak-sekine/pocket-sweeper/issues/11) (`MIG-PUZZLE-001`) | [#20 固定パズルのモード・画面遷移仕様を決める](https://github.com/ak-sekine/pocket-sweeper/issues/20) (`MIG-PUZZLE-MODE-SPEC-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#11 固定パズルモードを完了する](https://github.com/ak-sekine/pocket-sweeper/issues/11) (`MIG-PUZZLE-001`) | [#21 固定パズル問題データとROM形式を決める](https://github.com/ak-sekine/pocket-sweeper/issues/21) (`MIG-PUZZLE-DATA-SPEC-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#11 固定パズルモードを完了する](https://github.com/ak-sekine/pocket-sweeper/issues/11) (`MIG-PUZZLE-001`) | [#22 固定パズルデータ生成・検証ツールを作成する](https://github.com/ak-sekine/pocket-sweeper/issues/22) (`MIG-PUZZLE-GEN-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#11 固定パズルモードを完了する](https://github.com/ak-sekine/pocket-sweeper/issues/11) (`MIG-PUZZLE-001`) | [#23 承認済み固定パズル問題を制作・検証する](https://github.com/ak-sekine/pocket-sweeper/issues/23) (`MIG-PUZZLE-CONTENT-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#11 固定パズルモードを完了する](https://github.com/ak-sekine/pocket-sweeper/issues/11) (`MIG-PUZZLE-001`) | [#24 固定パズルのゲームフローを実装する](https://github.com/ak-sekine/pocket-sweeper/issues/24) (`MIG-PUZZLE-RUNTIME-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#12 ゲームサウンドを完成する](https://github.com/ak-sekine/pocket-sweeper/issues/12) (`MIG-SOUND-001`) | [#16 初版BGMの制作・統合を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/16) (`MIG-BGM-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#12 ゲームサウンドを完成する](https://github.com/ak-sekine/pocket-sweeper/issues/12) (`MIG-SOUND-001`) | [#19 BGM/SFXのゲーム内再生を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/19) (`MIG-SOUND-RUNTIME-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#12 ゲームサウンドを完成する](https://github.com/ak-sekine/pocket-sweeper/issues/12) (`MIG-SOUND-001`) | [#40 初版ゲーム効果音のJSON資産を作成する](https://github.com/ak-sekine/pocket-sweeper/issues/40) (`MIG-SFX-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#13 PD曲のGame Boy自動編曲方式を段階的に検証する](https://github.com/ak-sekine/pocket-sweeper/issues/13) (`MIG-MUSIC-RESEARCH-001`) | [#17 NormalizedScoreからArrangementPlanを説明可能に検証する](https://github.com/ak-sekine/pocket-sweeper/issues/17) (`MIG-MUSIC-ARRANGEMENT-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#13 PD曲のGame Boy自動編曲方式を段階的に検証する](https://github.com/ak-sekine/pocket-sweeper/issues/13) (`MIG-MUSIC-RESEARCH-001`) | [#39 承認済み16秒Maple Leaf Rag単旋律ROMを人が試聴する](https://github.com/ak-sekine/pocket-sweeper/issues/39) (`MIG-MUSIC-16SEC-LISTEN-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#14 ゲームの最終検証・公開準備を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/14) (`MIG-RELEASE-001`) | [#43 ゲーム全体の最終テスト計画・受入マトリクスを作成する](https://github.com/ak-sekine/pocket-sweeper/issues/43) (`MIG-RELEASE-TEST-PLAN-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#14 ゲームの最終検証・公開準備を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/14) (`MIG-RELEASE-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#14 ゲームの最終検証・公開準備を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/14) (`MIG-RELEASE-001`) | [#45 実機検証用フラッシュカートの有無と方針を判断する](https://github.com/ak-sekine/pocket-sweeper/issues/45) (`MIG-RELEASE-FLASHCART-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#14 ゲームの最終検証・公開準備を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/14) (`MIG-RELEASE-001`) | [#46 README最終版をゲーム全体の受入後に整備する](https://github.com/ak-sekine/pocket-sweeper/issues/46) (`MIG-RELEASE-README-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#15 固定パズルモード全体の受入検証を管理する](https://github.com/ak-sekine/pocket-sweeper/issues/15) (`MIG-PUZZLE-VERIFY-001`) | [#25 固定パズルの自動・機械検証を行う](https://github.com/ak-sekine/pocket-sweeper/issues/25) (`MIG-PUZZLE-VERIFY-CODEX-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#15 固定パズルモード全体の受入検証を管理する](https://github.com/ak-sekine/pocket-sweeper/issues/15) (`MIG-PUZZLE-VERIFY-001`) | [#26 SameBoy・必要時の実機で固定パズルを確認する](https://github.com/ak-sekine/pocket-sweeper/issues/26) (`MIG-PUZZLE-VERIFY-HUMAN-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#16 初版BGMの制作・統合を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/16) (`MIG-BGM-001`) | [#27 人が作る初版BGM資産の機械的な追跡・入力確認を整える](https://github.com/ak-sekine/pocket-sweeper/issues/27) (`MIG-BGM-CODEX-SUPPORT-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#16 初版BGMの制作・統合を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/16) (`MIG-BGM-001`) | [#28 初版3曲をhUGETrackerで作曲・確定する](https://github.com/ak-sekine/pocket-sweeper/issues/28) (`MIG-BGM-HUMAN-CREATE-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#16 初版BGMの制作・統合を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/16) (`MIG-BGM-001`) | [#29 初版3曲の音色・音量・チャンネル構成を人が比較する](https://github.com/ak-sekine/pocket-sweeper/issues/29) (`MIG-BGM-HUMAN-REVIEW-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#16 初版BGMの制作・統合を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/16) (`MIG-BGM-001`) | [#30 初版BGMの曲データを変換・配置してROMへ組み込む](https://github.com/ak-sekine/pocket-sweeper/issues/30) (`MIG-BGM-CODEX-INTEGRATE-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#16 初版BGMの制作・統合を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/16) (`MIG-BGM-001`) | [#31 統合・再生処理済み初版BGMをSameBoyで最終確認する](https://github.com/ak-sekine/pocket-sweeper/issues/31) (`MIG-BGM-HUMAN-LISTEN-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#17 NormalizedScoreからArrangementPlanを説明可能に検証する](https://github.com/ak-sekine/pocket-sweeper/issues/17) (`MIG-MUSIC-ARRANGEMENT-001`) | [#18 full-song ROMのsong data配置を解決する](https://github.com/ak-sekine/pocket-sweeper/issues/18) (`MIG-MUSIC-ROM-LAYOUT-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#17 NormalizedScoreからArrangementPlanを説明可能に検証する](https://github.com/ak-sekine/pocket-sweeper/issues/17) (`MIG-MUSIC-ARRANGEMENT-001`) | [#32 新ArrangementPlan ROMを人がSameBoyで試聴する](https://github.com/ak-sekine/pocket-sweeper/issues/32) (`MIG-MUSIC-ARRANGEMENT-LISTEN-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#17 NormalizedScoreからArrangementPlanを説明可能に検証する](https://github.com/ak-sekine/pocket-sweeper/issues/17) (`MIG-MUSIC-ARRANGEMENT-001`) | [#33 Structure-aware ArrangementPlan ROMを人がSameBoyで試聴する](https://github.com/ak-sekine/pocket-sweeper/issues/33) (`MIG-MUSIC-STRUCTURE-LISTEN-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#17 NormalizedScoreからArrangementPlanを説明可能に検証する](https://github.com/ak-sekine/pocket-sweeper/issues/17) (`MIG-MUSIC-ARRANGEMENT-001`) | [#34 full-song JSONからUGE・ASM・ROMまでを機械検証する](https://github.com/ak-sekine/pocket-sweeper/issues/34) (`MIG-MUSIC-FULLSONG-E2E-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#17 NormalizedScoreからArrangementPlanを説明可能に検証する](https://github.com/ak-sekine/pocket-sweeper/issues/17) (`MIG-MUSIC-ARRANGEMENT-001`) | [#35 full-song ROMを人がSameBoyで試聴する](https://github.com/ak-sekine/pocket-sweeper/issues/35) (`MIG-MUSIC-FULLSONG-LISTEN-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#17 NormalizedScoreからArrangementPlanを説明可能に検証する](https://github.com/ak-sekine/pocket-sweeper/issues/17) (`MIG-MUSIC-ARRANGEMENT-001`) | [#38 tempo修正版抜粋ROMを人が再試聴する](https://github.com/ak-sekine/pocket-sweeper/issues/38) (`MIG-MUSIC-TEMPO-RETEST-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#18 full-song ROMのsong data配置を解決する](https://github.com/ak-sekine/pocket-sweeper/issues/18) (`MIG-MUSIC-ROM-LAYOUT-001`) | [#36 full-song song dataの配置を実装・機械検証する](https://github.com/ak-sekine/pocket-sweeper/issues/36) (`MIG-MUSIC-ROM-LAYOUT-CODEX-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#18 full-song ROMのsong data配置を解決する](https://github.com/ak-sekine/pocket-sweeper/issues/18) (`MIG-MUSIC-ROM-LAYOUT-001`) | [#37 full-song layout ROMを人がSameBoyで試聴する](https://github.com/ak-sekine/pocket-sweeper/issues/37) (`MIG-MUSIC-ROM-LAYOUT-LISTEN-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#19 BGM/SFXのゲーム内再生を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/19) (`MIG-SOUND-RUNTIME-001`) | [#41 タイトル・プレイ・クリア時のBGMを再生する](https://github.com/ak-sekine/pocket-sweeper/issues/41) (`MIG-SOUND-RUNTIME-BGM-001`) | GET `parent_issue_url`/Sub-issues: PASS |
| [#19 BGM/SFXのゲーム内再生を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/19) (`MIG-SOUND-RUNTIME-001`) | [#42 ゲーム操作イベントへ決定/キャンセル/マス/SFXを接続する](https://github.com/ak-sekine/pocket-sweeper/issues/42) (`MIG-SOUND-RUNTIME-SFX-001`) | GET `parent_issue_url`/Sub-issues: PASS |

既存#1→#2/#3/#5/#6/#7/#8も再GETして維持を確認。

### 必須dependency（37辺）と推奨順序

| blocker | blocked Issue | 結果 |
|---|---|---|
| [#9 初回開封3×3安全領域を実装・検証する](https://github.com/ak-sekine/pocket-sweeper/issues/9) (`MIG-GAME-BOARD-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | blocked-by + blocking GET: PASS |
| [#10 入力リピート・SELECTの役割・未確定UI表示を整理する](https://github.com/ak-sekine/pocket-sweeper/issues/10) (`MIG-UI-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | blocked-by + blocking GET: PASS |
| [#11 固定パズルモードを完了する](https://github.com/ak-sekine/pocket-sweeper/issues/11) (`MIG-PUZZLE-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | blocked-by + blocking GET: PASS |
| [#12 ゲームサウンドを完成する](https://github.com/ak-sekine/pocket-sweeper/issues/12) (`MIG-SOUND-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | blocked-by + blocking GET: PASS |
| [#15 固定パズルモード全体の受入検証を管理する](https://github.com/ak-sekine/pocket-sweeper/issues/15) (`MIG-PUZZLE-VERIFY-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | blocked-by + blocking GET: PASS |
| [#16 初版BGMの制作・統合を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/16) (`MIG-BGM-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | blocked-by + blocking GET: PASS |
| [#19 BGM/SFXのゲーム内再生を完了する](https://github.com/ak-sekine/pocket-sweeper/issues/19) (`MIG-SOUND-RUNTIME-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | blocked-by + blocking GET: PASS |
| [#20 固定パズルのモード・画面遷移仕様を決める](https://github.com/ak-sekine/pocket-sweeper/issues/20) (`MIG-PUZZLE-MODE-SPEC-001`) | [#21 固定パズル問題データとROM形式を決める](https://github.com/ak-sekine/pocket-sweeper/issues/21) (`MIG-PUZZLE-DATA-SPEC-001`) | blocked-by + blocking GET: PASS |
| [#20 固定パズルのモード・画面遷移仕様を決める](https://github.com/ak-sekine/pocket-sweeper/issues/20) (`MIG-PUZZLE-MODE-SPEC-001`) | [#24 固定パズルのゲームフローを実装する](https://github.com/ak-sekine/pocket-sweeper/issues/24) (`MIG-PUZZLE-RUNTIME-001`) | blocked-by + blocking GET: PASS |
| [#21 固定パズル問題データとROM形式を決める](https://github.com/ak-sekine/pocket-sweeper/issues/21) (`MIG-PUZZLE-DATA-SPEC-001`) | [#22 固定パズルデータ生成・検証ツールを作成する](https://github.com/ak-sekine/pocket-sweeper/issues/22) (`MIG-PUZZLE-GEN-001`) | blocked-by + blocking GET: PASS |
| [#21 固定パズル問題データとROM形式を決める](https://github.com/ak-sekine/pocket-sweeper/issues/21) (`MIG-PUZZLE-DATA-SPEC-001`) | [#23 承認済み固定パズル問題を制作・検証する](https://github.com/ak-sekine/pocket-sweeper/issues/23) (`MIG-PUZZLE-CONTENT-001`) | blocked-by + blocking GET: PASS |
| [#21 固定パズル問題データとROM形式を決める](https://github.com/ak-sekine/pocket-sweeper/issues/21) (`MIG-PUZZLE-DATA-SPEC-001`) | [#24 固定パズルのゲームフローを実装する](https://github.com/ak-sekine/pocket-sweeper/issues/24) (`MIG-PUZZLE-RUNTIME-001`) | blocked-by + blocking GET: PASS |
| [#22 固定パズルデータ生成・検証ツールを作成する](https://github.com/ak-sekine/pocket-sweeper/issues/22) (`MIG-PUZZLE-GEN-001`) | [#23 承認済み固定パズル問題を制作・検証する](https://github.com/ak-sekine/pocket-sweeper/issues/23) (`MIG-PUZZLE-CONTENT-001`) | blocked-by + blocking GET: PASS |
| [#22 固定パズルデータ生成・検証ツールを作成する](https://github.com/ak-sekine/pocket-sweeper/issues/22) (`MIG-PUZZLE-GEN-001`) | [#24 固定パズルのゲームフローを実装する](https://github.com/ak-sekine/pocket-sweeper/issues/24) (`MIG-PUZZLE-RUNTIME-001`) | blocked-by + blocking GET: PASS |
| [#23 承認済み固定パズル問題を制作・検証する](https://github.com/ak-sekine/pocket-sweeper/issues/23) (`MIG-PUZZLE-CONTENT-001`) | [#24 固定パズルのゲームフローを実装する](https://github.com/ak-sekine/pocket-sweeper/issues/24) (`MIG-PUZZLE-RUNTIME-001`) | blocked-by + blocking GET: PASS |
| [#24 固定パズルのゲームフローを実装する](https://github.com/ak-sekine/pocket-sweeper/issues/24) (`MIG-PUZZLE-RUNTIME-001`) | [#15 固定パズルモード全体の受入検証を管理する](https://github.com/ak-sekine/pocket-sweeper/issues/15) (`MIG-PUZZLE-VERIFY-001`) | blocked-by + blocking GET: PASS |
| [#24 固定パズルのゲームフローを実装する](https://github.com/ak-sekine/pocket-sweeper/issues/24) (`MIG-PUZZLE-RUNTIME-001`) | [#25 固定パズルの自動・機械検証を行う](https://github.com/ak-sekine/pocket-sweeper/issues/25) (`MIG-PUZZLE-VERIFY-CODEX-001`) | blocked-by + blocking GET: PASS |
| [#24 固定パズルのゲームフローを実装する](https://github.com/ak-sekine/pocket-sweeper/issues/24) (`MIG-PUZZLE-RUNTIME-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | blocked-by + blocking GET: PASS |
| [#25 固定パズルの自動・機械検証を行う](https://github.com/ak-sekine/pocket-sweeper/issues/25) (`MIG-PUZZLE-VERIFY-CODEX-001`) | [#26 SameBoy・必要時の実機で固定パズルを確認する](https://github.com/ak-sekine/pocket-sweeper/issues/26) (`MIG-PUZZLE-VERIFY-HUMAN-001`) | blocked-by + blocking GET: PASS |
| [#26 SameBoy・必要時の実機で固定パズルを確認する](https://github.com/ak-sekine/pocket-sweeper/issues/26) (`MIG-PUZZLE-VERIFY-HUMAN-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | blocked-by + blocking GET: PASS |
| [#27 人が作る初版BGM資産の機械的な追跡・入力確認を整える](https://github.com/ak-sekine/pocket-sweeper/issues/27) (`MIG-BGM-CODEX-SUPPORT-001`) | [#30 初版BGMの曲データを変換・配置してROMへ組み込む](https://github.com/ak-sekine/pocket-sweeper/issues/30) (`MIG-BGM-CODEX-INTEGRATE-001`) | blocked-by + blocking GET: PASS |
| [#28 初版3曲をhUGETrackerで作曲・確定する](https://github.com/ak-sekine/pocket-sweeper/issues/28) (`MIG-BGM-HUMAN-CREATE-001`) | [#29 初版3曲の音色・音量・チャンネル構成を人が比較する](https://github.com/ak-sekine/pocket-sweeper/issues/29) (`MIG-BGM-HUMAN-REVIEW-001`) | blocked-by + blocking GET: PASS |
| [#28 初版3曲をhUGETrackerで作曲・確定する](https://github.com/ak-sekine/pocket-sweeper/issues/28) (`MIG-BGM-HUMAN-CREATE-001`) | [#30 初版BGMの曲データを変換・配置してROMへ組み込む](https://github.com/ak-sekine/pocket-sweeper/issues/30) (`MIG-BGM-CODEX-INTEGRATE-001`) | blocked-by + blocking GET: PASS |
| [#29 初版3曲の音色・音量・チャンネル構成を人が比較する](https://github.com/ak-sekine/pocket-sweeper/issues/29) (`MIG-BGM-HUMAN-REVIEW-001`) | [#30 初版BGMの曲データを変換・配置してROMへ組み込む](https://github.com/ak-sekine/pocket-sweeper/issues/30) (`MIG-BGM-CODEX-INTEGRATE-001`) | blocked-by + blocking GET: PASS |
| [#30 初版BGMの曲データを変換・配置してROMへ組み込む](https://github.com/ak-sekine/pocket-sweeper/issues/30) (`MIG-BGM-CODEX-INTEGRATE-001`) | [#31 統合・再生処理済み初版BGMをSameBoyで最終確認する](https://github.com/ak-sekine/pocket-sweeper/issues/31) (`MIG-BGM-HUMAN-LISTEN-001`) | blocked-by + blocking GET: PASS |
| [#31 統合・再生処理済み初版BGMをSameBoyで最終確認する](https://github.com/ak-sekine/pocket-sweeper/issues/31) (`MIG-BGM-HUMAN-LISTEN-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | blocked-by + blocking GET: PASS |
| [#34 full-song JSONからUGE・ASM・ROMまでを機械検証する](https://github.com/ak-sekine/pocket-sweeper/issues/34) (`MIG-MUSIC-FULLSONG-E2E-001`) | [#18 full-song ROMのsong data配置を解決する](https://github.com/ak-sekine/pocket-sweeper/issues/18) (`MIG-MUSIC-ROM-LAYOUT-001`) | blocked-by + blocking GET: PASS |
| [#34 full-song JSONからUGE・ASM・ROMまでを機械検証する](https://github.com/ak-sekine/pocket-sweeper/issues/34) (`MIG-MUSIC-FULLSONG-E2E-001`) | [#35 full-song ROMを人がSameBoyで試聴する](https://github.com/ak-sekine/pocket-sweeper/issues/35) (`MIG-MUSIC-FULLSONG-LISTEN-001`) | blocked-by + blocking GET: PASS |
| [#34 full-song JSONからUGE・ASM・ROMまでを機械検証する](https://github.com/ak-sekine/pocket-sweeper/issues/34) (`MIG-MUSIC-FULLSONG-E2E-001`) | [#36 full-song song dataの配置を実装・機械検証する](https://github.com/ak-sekine/pocket-sweeper/issues/36) (`MIG-MUSIC-ROM-LAYOUT-CODEX-001`) | blocked-by + blocking GET: PASS |
| [#36 full-song song dataの配置を実装・機械検証する](https://github.com/ak-sekine/pocket-sweeper/issues/36) (`MIG-MUSIC-ROM-LAYOUT-CODEX-001`) | [#37 full-song layout ROMを人がSameBoyで試聴する](https://github.com/ak-sekine/pocket-sweeper/issues/37) (`MIG-MUSIC-ROM-LAYOUT-LISTEN-001`) | blocked-by + blocking GET: PASS |
| [#40 初版ゲーム効果音のJSON資産を作成する](https://github.com/ak-sekine/pocket-sweeper/issues/40) (`MIG-SFX-001`) | [#42 ゲーム操作イベントへ決定/キャンセル/マス/SFXを接続する](https://github.com/ak-sekine/pocket-sweeper/issues/42) (`MIG-SOUND-RUNTIME-SFX-001`) | blocked-by + blocking GET: PASS |
| [#41 タイトル・プレイ・クリア時のBGMを再生する](https://github.com/ak-sekine/pocket-sweeper/issues/41) (`MIG-SOUND-RUNTIME-BGM-001`) | [#31 統合・再生処理済み初版BGMをSameBoyで最終確認する](https://github.com/ak-sekine/pocket-sweeper/issues/31) (`MIG-BGM-HUMAN-LISTEN-001`) | blocked-by + blocking GET: PASS |
| [#41 タイトル・プレイ・クリア時のBGMを再生する](https://github.com/ak-sekine/pocket-sweeper/issues/41) (`MIG-SOUND-RUNTIME-BGM-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | blocked-by + blocking GET: PASS |
| [#42 ゲーム操作イベントへ決定/キャンセル/マス/SFXを接続する](https://github.com/ak-sekine/pocket-sweeper/issues/42) (`MIG-SOUND-RUNTIME-SFX-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | blocked-by + blocking GET: PASS |
| [#43 ゲーム全体の最終テスト計画・受入マトリクスを作成する](https://github.com/ak-sekine/pocket-sweeper/issues/43) (`MIG-RELEASE-TEST-PLAN-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | blocked-by + blocking GET: PASS |
| [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | [#46 README最終版をゲーム全体の受入後に整備する](https://github.com/ak-sekine/pocket-sweeper/issues/46) (`MIG-RELEASE-README-001`) | blocked-by + blocking GET: PASS |
| [#45 実機検証用フラッシュカートの有無と方針を判断する](https://github.com/ak-sekine/pocket-sweeper/issues/45) (`MIG-RELEASE-FLASHCART-001`) | [#44 ゲーム本体の最終検証を実施して受入結果を記録する](https://github.com/ak-sekine/pocket-sweeper/issues/44) (`MIG-RELEASE-TEST-001`) | blocked-by + blocking GET: PASS |

承認設計の4 WBS明示依存辺と追加順序案の重複排除後33必須辺を登録し、計37本。追加順序表の既存phase依存#6←#5、#7←#6、#8←#7は再登録していない。推奨順序1件は正式blocked-byを作らずIssue本文に記載。BGM曲データ統合とruntime開発は並行可とし、実資産を使うend-to-end検証の順序だけ明示した。Issue #4全体、独立音楽研究、Maple Leaf Rag試験をproduction BGMやgame releaseのblockerにしていない。親子＋依存を合わせた69辺のグラフはDAG、自己依存/循環/方向誤り/欠落/想定外edgeなし。既存phase 3 edgeも変更なし。

### 全773 WBS対応

- 主CSVは773行/773一意ID。承認済み元列72列の全値を維持し、実Issue番号/URL、仮ID、実checklist ID、実親/必須依存番号、担当区分、登録確認、承認状態、部分重複、分割/統合の11列を追加。
- 状態・種別: complete 642 / incomplete 131、group 128 / task 645、未完了group 21 / task 110、未完了Codex task 100 / Human task 10。未完了全131 IDに対応Issueと実番号があり、group 21受入条件とtask 110の115 checklist work unitsを照合。
- 分割5 ID: 01608→#27/#28、01609→#27/#28、01610→#27/#28、01612→#30/#31、01660→#43/#44。全て実checkbox identifierを保持。Human/Codexの担当splitと入力・受入conditionを分離。
- 完了642 IDは承認済み`work` SHA `051282e0a28a69c07f7295579cbee37959c73506`の固定履歴リンク/完了条件/証跡参照を保持し、Issue numberは空欄。完了済みIDの新規Issue化は0。
- WBS-001-01684とWBS-001-01769〜01772は承認済みbaselineとmanifest一致。今回、status/actor/acceptance/evidence等を編集していない。
- Issue #4部分重複範囲は01660/01664の2行に明記し、完全移行扱いは0。

### Human条件・証跡、状態

Human実作業・試聴・実機確認は今回実施していない。本人結果、実施者、環境、ROM SHAを捏造せず、14 Human作業単位/11関係Issueの明確な条件・手順・証跡要件を未完了のまま保持。Human結果なしのIssueを完了/Closedにしていない。38新規IssueすべてOpen、assignee未設定、候補本文の既存label1つのみ。既存Issue #2/#3/#5のClosed状態を維持。issue list総数は登録前8、登録後46（38 new + 8 existing）、登録後PR 0。

### 登録台帳、例外、再開安全性

- 1つのregistrarが親/root優先で逐次POST。各Issueでintent→work commit/push→単一POST→post-response→individual GET（title/body/hash/label/Open/assignee）→verified commit/push。各API write後、次候補前に台帳を永続化した。Issue番号はAPI応答/GETで採り、連番は仮定していない。
- API POST: 38件すべてHTTP 201、GET確認PASS。API 401/403/422/429/POST応答紛失、CSV書込/ledger push失敗、Issue重複、ページ欠落なし。Issue body relation syncは38件ともGET後hash記録、全件Open。
- 通常sandboxからの`git ls-remote github.com`はproxy接続制限で失敗したため、その失敗と宛先を区別して記録し、AGENTS.mdに従う正規ネットワーク許可付きgit操作でfetchを完了した。proxy/認証設定の変更や制限迂回はなし。Git通信と`api.github.com` API通信は別々に確認。
- 登録前にsummary fieldを詳細Issue GETと直接比較するfreeze comparatorがrepresentation差で一度停止。副作用/POST/関係変更0。公式RESTの全ページとbaseline詳細GETを使うsnapshot comparatorへ修正してから再開。
- MIG-PUZZLE-001 #11→MIG-PUZZLE-MODE-SPEC-001 #20 のSub-issue relationは作成POST HTTP 201後、再実行時にexisting relation GET HTTP 200を記録した。relationship logには試行確認が2行あるが、unique parent-child edgeは1本、正式Sub-issueは総32辺で重複なし。
- 標準test初回はfresh worktreeでignored `obj/` fixtureが不足し12件FileNotFoundError。`tools/README.md`既存手順でBGM/SFX fixtureを生成し、同じ標準testを再実行して387 passed / 1 skipped。検証緩和/テスト変更なし。CSV postwrite監査スクリプトの最初の確認式は文字列をsumしTypeErrorとなったが、CSVは書き込み済みで破損なし。監査式を修正し、元72列の全773行値一致と全集計PASSを再確認。
- POST応答不明、再POST、削除/closeによる復旧は発生していない。進行中にWBS/旧Issueの予期しない進捗変更、追加Issueも検出なし。再開時はledger latest stateから安定仮IDごとにGET/snapshotを照合し、曖昧時は停止する。

### 検証・成果物・Issue #7への引継ぎ

- 承認WBS manifest SHA `ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`、`python3 tools/validate_wbs.py` PASS (0 errors/0 warnings)、`python3 tools/generate_wbs_markdown.py` PASS、`git diff --check` PASS。`reports/wbs.md` SHA-256 `b18e814162b176a8dc5368bfa046d5cb8bca2725a42e4c6114eb8747ca734106`を維持。
- 標準テスト最終: `python3 -m unittest discover -s tests`, 387 passed / 1 skipped、subtests 450 passed。fixture生成は`obj/`だけ（gitignored）。
- 変更ファイルはmigration plan、candidate register status index、773行 mapping CSV、append-only ledger、registration verification reportの5ファイルだけ。`AGENTS.md`/`PROJECT.md`/WBS正本/生成一覧/詳細仕様/ゲーム実装/tests/assets/validator/generator/CIは未変更。
- 正本は引き続き`wbs/tasks/*.md`、仕様は`docs/*.md`。GitHub Issuesは移行準備状態で、Issue #7切替前は通常のゲーム進捗更新に使わない。
- Issue #7へのhandoff: freeze開始後/最終監査後にWBS変更があれば、source WBSと本CSV/Issueの差分を記録し、切替前に対象番号/条件/証跡/親子/依存を再照合する。正本切替用freezeは#7で別途開始する。今回#7の作業には着手していない。
- Issue #6の登録/照合手順は実行済み。Issue #6チェックリストは登録前確認・逐次登録/#4整理・正式関係・全773 IDの対応/照合の4項目を完了とし、ユーザーの結果レビュー/最終受入1項目は未完了のまま残す。Issue #1/#6はOpen維持。最終受入後にのみユーザーがclose判断する。


### 全件GET後のfreeze終了記録・成果物hash

- 登録後の最終公式state=all GET (`2026-12-01T18:11:35+00:00`): 1 page、46 Issue、PR 0、Open 43/Closed 3。全46個別Issue本文とコメント一覧をGET。既存8 Issueの本文/状態/updated_at/labels/assigneeと全16 commentのID・本文・日時は登録前snapshotと一致。この時点で登録報告commentは未投稿だった。
- 新規38個別Issueはmigration ID、title、承認WBS/candidate SHA固定link、全旧WBS ID/checkbox、同期後body hash、Open、label、assignee未設定をGET照合。stable IDは38/38一意、旧WBS taskで115作業checkbox、group acceptance 21件。
- formal relationsは各新規Issueのparent field、親9件のSub-issues API、全38 Issueのblocked_byとblocking両方向を再取得。32 parent + 37 required dependenciesが完全一致し、existing #1のchildren 6件・phase deps 3件も維持。意図しない辺0、cycle0。combined DAG arcs69。
- freeze終了条件は、38/38 issue/body、32/37 formal relations、未完了131 ID/115 task work units/21 group acceptanceへの実番号mapping、complete642の履歴のみ、state=all全件とcomment/relation GET一致、WBS manifest再確認が完了すること。終了時刻: `2026-12-01 18:12:47 UTC`。その後のIssue #1/#6 API更新は許可済み移行管理報告だけで、ゲーム進捗/WBSは変更しない。
- 初回成果commit: `7c3a7a7ddd9835fa23875dbe25f57fc1e8f694f5`。対応表 SHA-256: `ecb411444143b7df307089970cbea8f6643bc3f7f38798d290cc2561688ef879`。candidate result-index SHA-256: `b3a5ba19c9f1715b40e9effee35586e2ec4c0f972fcaa75e43bedbe9095746a3`。migration plan SHA-256: `448bd74a0a639112bc7c271d5c57dd25cc38ff62aa7fde9e54e5fad564f19159`。
- append-only ledger: 190 rows (38 IDs each with intent/post-response/verified/relations-verified/mapping-synced); SHA-256 `8c344ec00cd931002ea24062112be8216c6cc5e7de126d1b5cdde838a04ae521`。38 mapping-synced entries point to mapping commit `7c3a7a7ddd9835fa23875dbe25f57fc1e8f694f5`; final all-issue inventory pagination is 1 page/46 issues/0 PR. No earlier trial record overwritten.
- Final all-issue API audit matched existing state and mapping hash. The first comparison used raw comment object ordering and halted; normalized comparison by comment ID/body/created_at/updated_at proved all 16 pre-existing comments unchanged. No issue or relation changes were made during this audit retry.
- 38 issue body POST results: all HTTP 201; initial and synchronized body SHA-256 stored separately in ledger. All 38 final individual GET results PASS.
- GitHub branch SHA in this audit: work `7c3a7a7ddd9835fa23875dbe25f57fc1e8f694f5`; main and `codex/issue-5-integration` remain `ada211e852e33d76a3cce5595a66b4bcbe4c304f`.
