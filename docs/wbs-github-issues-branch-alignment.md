# Issue #5: main/work branch alignment verification

**調査日:** 2026-12-01 UTC

**対象:** `ak-sekine/pocket-sweeper`

**候補branch:** `codex/issue-5-integration`

**merge commit:** `3105fec14226998653ea9e3276ac0afb14df878d`

## 目的と範囲

mainとworkの固有履歴、WBS、仕様、実装、Maple Leaf Rag資産、移行資料を保持した統合候補を作り、検証する。正式なmain/work更新、default branch・Pages設定変更、Pages公開、Release作成、Issue #5のCloseは行わない。

## 作業開始時の状態

作業開始時のGitHub REST API実SHAはmain=`2a5fbcbc396c38c3ced8983751dd93b4f8583897`、work=`5a610acc9346b06762656e098e521a5d41bb16cb`。GitHubのdefault branchはmain。共通祖先は`fdad97ff2d0710b79b627a47fcbda1c883ada27a`。GitHub実SHA、取得後のremote-tracking ref、各worktreeのローカルHEADは別々に確認した。

共有checkout `/workspace/pocket-sweeper` はbranch名`work`、ローカルHEAD=`2a5fbcbc396c38c3ced8983751dd93b4f8583897`で、作業開始時の`git status --short --branch`はcleanだった。これはGitHubのwork SHAではない。`git fetch`初回はgithub.comへのproxy port 8080接続エラーとなったが、許可されたネットワーク接続でGit fetchを再試行し、`origin/main`・`origin/work`をGitHub実SHAに同期した。共有checkoutを統合作業に使わず、`origin/work`から独立worktreeを作成した。

以前報告された未コミット計画書SHA-256 `2073ef63724c78539e7b6ded931823b15900c94a36c6b45a488dbdfe1ab340ba` と対応表SHA-256 `7cc2212622c6e096197d64083e7d9db273af7247fd111577f71544f25c001cc1` の内容は今回の共有checkoutに存在しなかった。破棄・上書きはしていない。共有checkout上の追跡済みmain版は計画書=`badfa495f11300d0d2a958d43e793642f360ee9ff2d55bd854562844a0561053`、対応表=`52f50b787c8c3a006158c1a2672536a0345ac2c60e058a21ca87cd84aeb0710d`。GitHub work上の現行版はそれぞれ`53061c05d66d35d6814ab51f08ef6a83cacf01a97458cdafd2ed55a67dbd517d`、`c1a8058934bd2070ef53552ac0b5b418c5baa985cb828893eb1f76f479b1fcc4`。以前の未コミット内容が保存済みとは仮定していない。

## 固有コミット

merge-baseからのmain固有2件:

- `e43f2917a74f9e650348126b3f569e2781ea499b` — Add WBS GitHub issues migration plan
- `2a5fbcbc396c38c3ced8983751dd93b4f8583897` — Clarify WBS migration source references

work固有16件:

- `166fcda8117d4f1cc7ede8e66bea574a2aa5b158` — Convert approved Maple Leaf Rag melody to GB BGM
- `dd875eb95b76b8198c956ccd3bab772a4ee632a2` — Articulate repeated Maple Leaf Rag melody notes
- `214435887523f35ec20c5167fdd921b8dc5d3eba` — Record Maple Leaf Rag articulation artifact
- `ab2783e7b477a679e9d5d6a1968f0f48157e58c9` — Merge remote-tracking branch 'origin/work' into work
- `b6b361c3729aa7effb085685463616521fd3f47a` — Diagnose Maple Leaf Rag bridge pitch and add comparison ROM
- `333e39141a39d369a3376608417db244d9302f90` — Record bridge comparison ROM workflow artifact
- `42b69ffafbb8b709f48b55c387858772d116d837` — Record bridge listening and stabilize WBS validation
- `051282e0a28a69c07f7295579cbee37959c73506` — Validate optional music corpus references consistently
- `77d60bd640926d59c748ca2e975c57e59e9d4c75` — Allow missing historical candidate ROM references
- `d20c875c1e917f6322009aea7af76e1b5a7ac611` — Add work-based WBS migration inventory
- `2a26ed600f63c43464c88901a3f89b6fed428c82` — Record published WBS inventory references
- `a19394e39cbaeff1cffc0285d4726a63a909043d` — Record GitHub issue review and sub-issue status
- `fc1919f850d3f933d314ee880a3d0de0441e2fe6` — Record Issue 2 sub-issue registration
- `eba78844f580117526edbcd991a94211094e5710` — Design WBS migration to GitHub Issues
- `6751bb25821b91db915a7e6b7c3fd383e16992ed` — Record Issue 3 artifact publication SHA
- `5a610acc9346b06762656e098e521a5d41bb16cb` — Refine issue migration design after review

## Backup refsと統合方針

作業開始SHAをローカルbackup branchとして保存した。場所は共有repositoryの`.git`内のlocal refsで、リモートbranchは作っていない。

- `backup/issue-5/main-2a5fbcb` → `2a5fbcbc396c38c3ced8983751dd93b4f8583897`
- `backup/issue-5/work-5a610ac` → `5a610acc9346b06762656e098e521a5d41bb16cb`

隔離worktree `/workspace/pocket-sweeper-issue-5-integration` を`origin/work`から作成し、通常の`git merge --no-commit --no-ff origin/main`を実施した。add/add競合2件は内容比較後に解消し、workの承認済み最新内容を現行treeに採用した。mainの2固有commitはmerge parentとして保持する。統合候補のmerge commitは`3105fec14226998653ea9e3276ac0afb14df878d`で、parent順はwork=`5a610acc9346b06762656e098e521a5d41bb16cb`、main=`2a5fbcbc396c38c3ced8983751dd93b4f8583897`。候補tree SHA=`f79b4bd196cbe1e1e669624c3592f1dd14111651`で、最新work treeと同一。main/workそれぞれからの到達可能なunique commit数はmerge commit込みで17/3であり、作業開始SHAと全固有commitが候補から到達可能である。

## 競合資料と情報保全

競合は以下のadd/addのみ。

- `docs/wbs-github-issues-migration-plan.md`: mainの137行の初期レビュー案に対し、workは385行のIssue #2棚卸し・Issue #3レビュー後設計。work版に現行の773件基準、旧769件との差、過去設計を履歴として扱う説明、42件の承認候補、レビュー指摘対応、切替・復旧案がある。main版の当時の記録はmain固有commitで取得できるため、古い設計を現行文面へ混在させずwork版を保持した。
- `reports/wbs-github-issues-mapping.csv`: mainは769 ID、workは773 ID。mainの全769 IDがwork表に含まれ、work固有`WBS-001-01769`〜`01772`を追加している。work版はmain/workのsource snapshot列とレビュー後の移行設計列を持つ。mainの旧CSVはmainの固有commitから回復可能であり、候補42件・773行・Issue #3のレビュー後設計を含むwork版を保持した。

main固有資料は現在の承認済み設計を上書きしない歴史資料として残る。merge commitの第2 parentおよびmain固有履歴から取得できる。

## WBSの照合

統合候補は最新workの全WBS task file、schema、`reports/wbs.md`とbyte-for-byte一致する。773 task Markdownのpath+SHA-256 manifestは`ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`。照合対象はID、本文・完了条件・証跡・Human確認を含むファイル全体であり、その結果としてstatus/type/actor/actor_review_required/parent/depends_on/blocked_by/source_wbs/specs/related_files/outputs/evidence_requiredもすべてworkと一致する。

| 項目 | main | work・候補 |
| --- | ---: | ---: |
| 全件 | 769 | 773 |
| complete / incomplete | 640 / 129 | 642 / 131 |
| group / task | 127 / 642 | 128 / 645 |
| incomplete group / task | 20 / 109 | 21 / 110 |
| incomplete Codex task / Human task | 100 / 9 | 100 / 10 |

mainとworkのtask差は、work固有4 IDと`WBS-001-01684`本文更新。削除IDおよびmain固有IDはない。01769はincomplete group、01770 complete/codex、01771 incomplete/human、01772 complete/codex。`actor_review_required`キーは773項目すべてで未記載。承認済みWBS基準`051282e0a28a69c07f7295579cbee37959c73506`からtask Markdownと生成一覧の差はなく、後続workで追加されたschemaの01594記録ルールだけがschema差分である。WBS状態・担当・受入条件を変更していない。

## 仕様・実装・Maple Leaf Rag資産・テスト

main/workの全変更ファイルを調べた。work側のWBS移行設計、`docs/json-format.md`、`docs/uge-corpus-test-usage-policy.md`、game source、Maple Leaf Rag関連3文書、converter、テスト、Actions workflowを保持した。`src/`および`Makefile`にはbranch間差分がない。

指定された6音楽資産、3文書、`tools/json_to_uge.py`、関連testsと`.github/workflows/maple-leaf-rag-rom.yml`はすべてwork blob SHAと候補上のblob SHAが一致する。UGEバイナリSHA-256:

- `assets/maple_leaf_rag_16bars_melody.uge`: `8127480d9fc8c565312f17cf2548aa3ae9683ebdd4e84a1145a0ce69839f0ed7`
- `assets/maple_leaf_rag_16bars_melody_bridge_octave_up.uge`: `d8acec7d69bc6255df7d776a30b2785a77d8325999c7ca1cb584cdeff4608595`

過去のHuman SameBoy評価と問題点は既存文書を変更せず保持した。baseline ROM SHA-256は`82773f4ac58a4f676110feb72eeb29e0208c0795a4c46ca213be1ce2f14bfd3f`、bridge +12候補は`08564ccf6793d35e3bd7f3fcdaf5c6ab7fc654f6b4b7c4481fa69db9925ea5fb`。Human評価は候補を不採用、現行にも違和感が残り原因未特定、01771 incompleteである。今回新たな試聴・編曲・作曲はしていない。

## validator / generator / test / build結果

- work版`tools/validate_wbs.py`: `errors=0 warnings=0`。
- 最新workのregression修正前にmain validatorを同じclean worktree上で読み取り実行し、01570の任意local corpus 2参照と01594の履歴ROM 3参照、計5 errorsを再現した。
- optional `local/music-source-candidates/`参照はrootがないときのみ限定許容。存在するroot内の欠落参照はエラー。01594はcomplete status、指定の3 ROM path、`docs/generated-song-candidates.md` spec参照の条件をすべて満たす場合だけ例外。他のWBS・通常spec/related_files参照は厳格に検出する。回帰testsを含む標準suite成功。
- `tools/generate_wbs_markdown.py`: 成功。生成一覧は追跡済みwork版と一致。
- `git diff --check`: 成功。
- 標準テスト`.venv/bin/pytest -q`: `387 passed, 1 skipped, 450 subtests passed`。過去基準と同件数。
- RGBDS `rgbasm v1.0.4`で`make`: 成功。
- Maple Leaf Rag ROM workflow相当の2変換・ROM build: 両UGEを一時出力し追跡UGEとbyte-for-byte比較、一時ROMを2件buildし成功。比較用ROMは`/tmp`へ出力し、repository treeへ追加していない。Git管理対象ROMはない。

## GitHub Issues関係

作業開始時のGETでは#1の子は#2/#3のみ、#5〜#8の親子と依存は未登録だった。認証ユーザー`ak-sekine`のrepository permissionはadmin。公式Sub-issues APIとIssue Dependencies APIへのPOSTがHTTP 201で成功した。

- #1のSub-issues: #2/#3を維持し、#5/#6/#7/#8を追加。GETで6件すべてと親#1を再確認。
- #6 blocked_by #5、#7 blocked_by #6、#8 blocked_by #7を登録。GETのblocked_byと反対側のblocking双方で方向を再確認。
- #5〜#8本文の「正式関係未登録」をGET確認済みの登録状態へ更新した。
- Issue #1はOpen、#2/#3はClosed/completed、#4〜#8はOpenを維持。

## GitHub Actions・公開設定

default branchはmain。repository metadataはpublic、`has_pages=false`。Pages endpointは404で、Pagesは有効化されていない。repository rulesets APIは空配列。main protectionとActions permissionsはAPIが403 `Resource not accessible by integration`を返したため未確認。default branchやPages設定は変更していない。

tracked workflowは`.github/workflows/maple-leaf-rag-rom.yml`のみ。`workflow_dispatch`とpath-filter付きpushが起動条件で、branch filterはない。成功時は比較ROMをGitHub Actions artifactとして30日保存する。GitHub Pages deploy、Worker deploy、Release作成workflowではない。候補branch pushでpath条件に該当する場合はこのartifact workflowのみが対象となり得る。公開設定・workflowを変更せず、Pages公開も行わない。明示的release手順は確認できなかった。

候補branch初回push `cde8673b72eacbcc83d62a40f0dd10fc12dbe9b2` によりworkflow run [`46682294461`](https://github.com/ak-sekine/pocket-sweeper/actions/runs/46682294461) が実際に起動し、`build-rom` とartifact uploadがsuccessした。artifact `maple-leaf-rag-bridge-comparison-roms`（ID `15505810400`、SHA-256 digest `98732fa59440aeca7b7c1a3a1e3abffea03e5d557f2c5d697e7d3a77969a595d`）は2026-12-31 15:42:38 UTCまで保存される。これは既存Maple Leaf Rag資産から作る比較ROM artifactであり、Pages/Release公開ではない。

## 今後のbranch運用案と推奨

| 案 | 主な利点 | 主な課題 |
| --- | --- | --- |
| A. workを開発、mainを公開・release用 | 現行のwork中心のCodex/Issue #3運用と、Issue #4のmain公開案に合う。公開対象をレビュー済みmainに限定できる。 | main/workの差が再発する。周期的な通常merge/PR、WBS・仕様・資産の照合が必要。Issueに作業基準branchを明記する。 |
| B. 整合後mainへ一本化 | GitHub default branchとCodexの作業基準が揃い、長期差分・管理負荷を最小化。 | 現在のwork中心運用を明示的に切り替える必要がある。Pagesがmainのpushで自動deployする構成なら、開発と公開の分離策が必要。 |
| C. main/workを長期の別役割にする | 開発と公開の境界を明確にできる。 | 役割差による定期mergeが必須で、差分・検証負担と参照branchの曖昧さが続く。 |

現状との整合性、Issue #3がworkを設計・作業基準とした履歴、Issue #4がmainを公開起点候補とする点から、**当面はAを推奨**する。mainへの反映をreview済みの公開候補に限定し、work→mainの通常merge/PRを周期的に行い、mainの変更はworkへ戻す。branch protectionの実態と将来のPages deploy条件を確認後、defaultとCodex運用の統一が優先になればBを別承認で再検討する。今回、正式な役割変更はしていない。

## 承認後の正式反映案

1. GitHub APIと`git ls-remote`でmain/workの最新SHA、候補branch SHAを再取得する。
2. 作成時SHAからmain/workいずれかが動いていれば反映を停止し、新しいSHAを起点に候補を再統合して同じWBS・資産・validator・テスト・Actions検証を再実行する。reset/rebase/force pushはしない。
3. 反映対象はまずmain。候補merge commitは作成時mainを第2 parentに持つため、refが変わっていない場合はfast-forward可能だが、実行直前に祖先関係とbranch protection/rulesを再確認する。
4. Pages/Actions/release条件を再確認する。PR必須なら通常のPR review/mergeを使う。直接更新可能な場合でも明示承認後にnon-force fast-forwardのみ行う。non-fast-forwardなら停止する。
5. GitHub API、`git ls-remote`で反映後main SHAを確認し、work SHAも確認する。WBS manifest、移行設計SHA/内容、Issue関係を再検証する。
6. 反映失敗前ならrefは変わらない。反映成功後に問題が出た場合は履歴を書き換えず、現行refを保存した上でreview済みrevertまたは通常のforward-fixを行い、WBS・移行記録・Issue状態を保持する。

## 残存事項と承認事項

- 候補branch pushは実施済み。main/workへの正式反映は未実施。
- main branch protection / Actions permissionsは権限不足で未確認。
- 旧未コミット2ファイルの提示SHA内容はこの環境では見つからず、保存済みとは扱わない。
- Issue #5をOpenのままユーザーレビューへ提出する。承認対象はmerge commit SHA、候補branch、今後の運用案、正式反映先である。
- Issue #6以降には着手しない。Issue #1/#4/#6/#7/#8をOpen、#2/#3をClosed/completedのままにする。

統合候補merge commit SHAは上記のとおり。本記録の後続commit SHAとGitHub上の候補branch SHAはIssue #1/#5のコメントに記録する。
