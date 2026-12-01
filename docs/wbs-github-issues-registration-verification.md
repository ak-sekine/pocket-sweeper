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

## 登録・関係・全WBS照合

登録処理は未開始。以下の欄は登録中/完了後に実績を追記する。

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
