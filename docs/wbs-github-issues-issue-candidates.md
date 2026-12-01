# GitHub Issues移行設計：登録候補と本文案

> すべて仮IDの未登録案です。実Issue番号ではありません。承認前にIssue作成・更新は行いません。
> WBS source: approved work `051282e0a28a69c07f7295579cbee37959c73506`. Initial design comparison used work `fc1919f850d3f933d314ee880a3d0de0441e2fe6`; the current review base is work `6751bb25821b91db915a7e6b7c3fd383e16992ed`. Recheck confirmed no `wbs/tasks/` or `reports/wbs.md` difference from the approved baseline through the review base.
> 設計レビュー反映後のWBS対応候補Issue **38件**（親Issue候補9件、作業Issue候補29件）と、移行実施用候補4件の計**42件**。WBS対応38件は親子32辺・root 6件。task checklist relationshipは115件（unique task110 + 5つの分割WBS関係）。未完了group固有の受入条件は21件。Human担当/確認を含むWBS候補Issueは11件、Human作業単位は14件。

## 候補一覧

| 仮ID | Issueタイトル | 種別 | 担当区分案 | 対応WBS ID数 | 親候補 | 依存候補 | ラベル案 |
|---|---|---|---|---:|---|---|---|
| MIG-GAME-BOARD-001 | 初回開封3×3安全領域を実装・検証する | work | Codex | 14 | なし | なし | enhancement |
| MIG-UI-001 | 入力リピート・SELECTの役割・未確定UI表示を整理する | work | Codex（仕様判断項目あり） | 4 | なし | なし | question |
| MIG-PUZZLE-001 | 固定パズルモードを完了する | parent | none（親Issue） | 1 | なし | なし | enhancement |
| MIG-PUZZLE-MODE-SPEC-001 | 固定パズルのモード・画面遷移仕様を決める | work | Codex（製品判断待ちを含む） | 9 | MIG-PUZZLE-001 | なし | question |
| MIG-PUZZLE-DATA-SPEC-001 | 固定パズル問題データとROM形式を決める | work | Codex（形式判断待ちあり） | 7 | MIG-PUZZLE-001 | MIG-PUZZLE-MODE-SPEC-001 | question |
| MIG-PUZZLE-GEN-001 | 固定パズルデータ生成・検証ツールを作成する | work | Codex | 16 | MIG-PUZZLE-001 | MIG-PUZZLE-DATA-SPEC-001 | enhancement |
| MIG-PUZZLE-CONTENT-001 | 承認済み固定パズル問題を制作・検証する | work | Codex（収録方針の判断あり） | 10 | MIG-PUZZLE-001 | MIG-PUZZLE-DATA-SPEC-001, MIG-PUZZLE-GEN-001 | enhancement |
| MIG-PUZZLE-RUNTIME-001 | 固定パズルのゲームフローを実装する | work | Codex | 13 | MIG-PUZZLE-001 | MIG-PUZZLE-MODE-SPEC-001, MIG-PUZZLE-DATA-SPEC-001, MIG-PUZZLE-GEN-001, MIG-PUZZLE-CONTENT-001 | enhancement |
| MIG-PUZZLE-VERIFY-001 | 固定パズルモード全体の受入検証を管理する | parent | none（親Issue） | 1 | MIG-PUZZLE-001 | MIG-PUZZLE-RUNTIME-001 | enhancement |
| MIG-PUZZLE-VERIFY-CODEX-001 | 固定パズルの自動・機械検証を行う | work | Codex | 5 | MIG-PUZZLE-VERIFY-001 | MIG-PUZZLE-RUNTIME-001 | enhancement |
| MIG-PUZZLE-VERIFY-HUMAN-001 | SameBoy・必要時の実機で固定パズルを確認する | work | Human | 2 | MIG-PUZZLE-VERIFY-001 | MIG-PUZZLE-VERIFY-CODEX-001 | enhancement |
| MIG-SOUND-001 | ゲームサウンドを完成する | parent | none（親Issue） | 1 | なし | なし | enhancement |
| MIG-BGM-001 | 初版BGMの制作・統合を完了する | parent | none（親Issue） | 1 | MIG-SOUND-001 | なし | enhancement |
| MIG-BGM-CODEX-SUPPORT-001 | 人が作る初版BGM資産の機械的な追跡・入力確認を整える | work | Codex | 3 | MIG-BGM-001 | なし（準備は並行可。資産を使う受入にはHuman作曲完了が必要） | enhancement |
| MIG-BGM-HUMAN-CREATE-001 | 初版3曲をhUGETrackerで作曲・確定する | work | Human | 3 | MIG-BGM-001 | なし | enhancement |
| MIG-BGM-HUMAN-REVIEW-001 | 初版3曲の音色・音量・チャンネル構成を人が比較する | work | Human | 1 | MIG-BGM-001 | 必須: MIG-BGM-HUMAN-CREATE-001 | enhancement |
| MIG-BGM-CODEX-INTEGRATE-001 | 初版BGMの曲データを変換・配置してROMへ組み込む | work | Codex | 1 | MIG-BGM-001 | 必須: MIG-BGM-HUMAN-CREATE-001, MIG-BGM-CODEX-SUPPORT-001, MIG-BGM-HUMAN-REVIEW-001 | enhancement |
| MIG-BGM-HUMAN-LISTEN-001 | 統合・再生処理済み初版BGMをSameBoyで最終確認する | work | Human | 1 | MIG-BGM-001 | 必須: MIG-BGM-CODEX-INTEGRATE-001, MIG-SOUND-RUNTIME-BGM-001 | enhancement |
| MIG-MUSIC-RESEARCH-001 | PD曲のGame Boy自動編曲方式を段階的に検証する | parent | none（親Issue） | 1 | なし（独立root） | なし。MIG-BGM-001は関連Issueのみ | enhancement |
| MIG-MUSIC-ARRANGEMENT-001 | NormalizedScoreからArrangementPlanを説明可能に検証する | parent | none（親Issue） | 1 | MIG-MUSIC-RESEARCH-001 | なし | enhancement |
| MIG-MUSIC-ARRANGEMENT-LISTEN-001 | 新ArrangementPlan ROMを人がSameBoyで試聴する | work | Human | 1 | MIG-MUSIC-ARRANGEMENT-001 | なし | enhancement |
| MIG-MUSIC-STRUCTURE-LISTEN-001 | Structure-aware ArrangementPlan ROMを人がSameBoyで試聴する | work | Human | 1 | MIG-MUSIC-ARRANGEMENT-001 | なし | enhancement |
| MIG-MUSIC-FULLSONG-E2E-001 | full-song JSONからUGE・ASM・ROMまでを機械検証する | work | Codex | 1 | MIG-MUSIC-ARRANGEMENT-001 | なし | enhancement |
| MIG-MUSIC-FULLSONG-LISTEN-001 | full-song ROMを人がSameBoyで試聴する | work | Human | 1 | MIG-MUSIC-ARRANGEMENT-001 | MIG-MUSIC-FULLSONG-E2E-001 | enhancement |
| MIG-MUSIC-ROM-LAYOUT-001 | full-song ROMのsong data配置を解決する | parent | none（親Issue） | 1 | MIG-MUSIC-ARRANGEMENT-001 | MIG-MUSIC-FULLSONG-E2E-001 | enhancement |
| MIG-MUSIC-ROM-LAYOUT-CODEX-001 | full-song song dataの配置を実装・機械検証する | work | Codex | 3 | MIG-MUSIC-ROM-LAYOUT-001 | 必須: MIG-MUSIC-FULLSONG-E2E-001（01754の親依存を実作業issueにも明示） | enhancement |
| MIG-MUSIC-ROM-LAYOUT-LISTEN-001 | full-song layout ROMを人がSameBoyで試聴する | work | Human | 1 | MIG-MUSIC-ROM-LAYOUT-001 | MIG-MUSIC-ROM-LAYOUT-CODEX-001 | enhancement |
| MIG-MUSIC-TEMPO-RETEST-001 | tempo修正版抜粋ROMを人が再試聴する | work | Human | 2 | MIG-MUSIC-ARRANGEMENT-001 | なし | enhancement |
| MIG-MUSIC-16SEC-LISTEN-001 | 承認済み16秒Maple Leaf Rag単旋律ROMを人が試聴する | work | Human | 2 | MIG-MUSIC-RESEARCH-001 | なし | enhancement |
| MIG-SFX-001 | 初版ゲーム効果音のJSON資産を作成する | work | Codex | 9 | MIG-SOUND-001 | なし | enhancement |
| MIG-SOUND-RUNTIME-001 | BGM/SFXのゲーム内再生を完了する | parent | none（親Issue） | 1 | MIG-SOUND-001 | なし | enhancement |
| MIG-SOUND-RUNTIME-BGM-001 | タイトル・プレイ・クリア時のBGMを再生する | work | Codex | 4 | MIG-SOUND-RUNTIME-001 | 推奨順序: MIG-BGM-CODEX-INTEGRATE-001（実装は並行可） | enhancement |
| MIG-SOUND-RUNTIME-SFX-001 | ゲーム操作イベントへ決定/キャンセル/マス/SFXを接続する | work | Codex | 8 | MIG-SOUND-RUNTIME-001 | MIG-SFX-001 | enhancement |
| MIG-RELEASE-001 | ゲームの最終検証・公開準備を完了する | parent | none（親Issue） | 1 | なし | なし | enhancement |
| MIG-RELEASE-TEST-PLAN-001 | ゲーム全体の最終テスト計画・受入マトリクスを作成する | work | Codex + user decision | 1 | MIG-RELEASE-001 | なし（先行して作成） | question |
| MIG-RELEASE-TEST-001 | ゲーム本体の最終検証を実施して受入結果を記録する | work | Codex（実行範囲は承認済み計画に従う） | 1 | MIG-RELEASE-001 | 必須: test plan + 対象機能・Human受入（詳細は依存表） | question |
| MIG-RELEASE-FLASHCART-001 | 実機検証用フラッシュカートの有無と方針を判断する | work | Human | 1 | MIG-RELEASE-001 | なし | question |
| MIG-RELEASE-README-001 | README最終版をゲーム全体の受入後に整備する | work | Codex | 2 | MIG-RELEASE-001 | 必須: MIG-RELEASE-TEST-001 | documentation |
| MIG-PHASE-ALIGN-001 | main/workの変更を保全して作業基準ブランチを整える | 後続Sub-issue | Codex + user review | 0 | Issue #1 (proposed) | なし | documentation |
| MIG-PHASE-REGISTER-001 | 承認済み移行計画からIssueを登録して全件照合する | 後続Sub-issue | Codex + user review | 0 | Issue #1 (proposed) | MIG-PHASE-ALIGN-001 | enhancement |
| MIG-PHASE-CUTOVER-001 | GitHub Issues正本への切替とWBS履歴化を実施する | 後続Sub-issue | Codex + user approval | 0 | Issue #1 (proposed) | MIG-PHASE-REGISTER-001 | documentation |
| MIG-PHASE-ACCEPT-001 | 移行結果の最終検証・ユーザー受入を完了する | 後続Sub-issue | Codex + Human user acceptance | 0 | Issue #1 (proposed) | MIG-PHASE-CUTOVER-001 | enhancement |

### 集計の読み方

- WBS対応は131の一意ID。うち642 complete IDは履歴保存だけで、候補Issueへ変換しない。
- 38件のWBS候補Issue間で親を持つchild nodeは32件、正式Sub-issue edge案も32本。残る6 root候補には作業Issueと独立研究parentを含む。移行運営案4件は別途Issue #1配下に置く。
- 5 WBS task IDs（01608–01610、01612、01660）は分割後の複数作業単位へ対応する。primary CSVはID一行を維持し、全移行先とcheckbox識別子を列挙する。
- WBS task checklist relationshipは115件（unique task 110 + 5 split work items。01660の計画/実行分離を含む）。WBS group 21件は親Issue独自条件またはgroup acceptance checklistで保持する。
- Candidate parent / child relationships are proposals. WBS `parent` and `depends_on` are carried separately below; completed `depends_on` targets remain history references.
- #4との部分重複候補はWBS-001-01660/01664のみ。#4に既に含まれると確定したWBS IDは0。01660はWeb固有の起動・ROM読込・ブラウザ入力・Pages公開検証を除くゲーム全体のテスト計画と実行を残す。01664はWeb公開固有の構成・URL・ライセンス・公開手順の説明を#4側とし、ゲーム全体のREADME最終版を残す。#4全体を依存にしない。

---

## `MIG-GAME-BOARD-001` — 初回開封3×3安全領域を実装・検証する

**仮ID:** `MIG-GAME-BOARD-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01027`, `WBS-001-01029`, `WBS-001-01031`, `WBS-001-01032`, `WBS-001-01033`, `WBS-001-01034`, `WBS-001-01035`, `WBS-001-01036`, `WBS-001-01037`, `WBS-001-01038`, `WBS-001-01039`, `WBS-001-01040`, `WBS-001-01041`, `WBS-001-01042`<br>
**親Issue候補:** なし（root候補）<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 01027/01029の親子は同じ盤面生成成果にまとめる。各WBS IDと個別チェック項目は維持し、群の目的をIssue受入条件に残す。

### 目的・背景

初回に開いたマスと盤面内の周囲8マスを安全にするゲーム仕様を、盤面生成処理で実装し、難易度・盤面端・再開時にも成立することを確かめる。現行 `src/board.asm` は最初のカーソル位置だけを地雷配置から除外しており、周囲8マス除外はまだ確認できない。

### 作業範囲

座標・盤面インデックスの受け渡し、安全領域判定、候補からの配置、隣接数・0連鎖開始、境界/難易度/RESTART/DEBUG_SHOW_MINES/既存挙動の検証。

**作業チェックリスト**

- [ ] `WBS-001-01031` — `WBS-001-01031` 初回に開いたマスのx/y座標または盤面インデックスを地雷配置処理へ渡せるようにする
- [ ] `WBS-001-01032` — `WBS-001-01032` 初回マスを中心とした3×3範囲を安全領域として判定する処理を実装する
- [ ] `WBS-001-01033` — `WBS-001-01033` 盤面端・四隅で盤面外マスを参照しないようにする
- [ ] `WBS-001-01034` — `WBS-001-01034` 安全領域内のマスを地雷配置候補から除外する
- [ ] `WBS-001-01035` — `WBS-001-01035` 安全領域を除いた候補から指定数の地雷を重複なく配置する
- [ ] `WBS-001-01036` — `WBS-001-01036` 地雷配置候補数が地雷数未満にならないことを確認する
- [ ] `WBS-001-01037` — `WBS-001-01037` 地雷配置後、最初に開いたマスの周囲地雷数が必ず0になることを確認する
- [ ] `WBS-001-01038` — `WBS-001-01038` 最初のマスを開いた際に0連鎖オープンが正しく開始されることを確認する
- [ ] `WBS-001-01039` — `WBS-001-01039` EASY / NORMAL / HARDの各盤面サイズで中央・辺・四隅を初手に選んで確認する
- [ ] `WBS-001-01040` — `WBS-001-01040` RESTART後も同じ安全保証が適用されることを確認する
- [ ] `WBS-001-01041` — `WBS-001-01041` `DEBUG_SHOW_MINES` を有効にし、安全領域へ地雷が配置されないことを確認する
- [ ] `WBS-001-01042` — `WBS-001-01042` 既存の乱数シード、地雷数、数字生成、クリア判定に影響がないことを確認する

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01027-ACCEPTANCE` — `WBS-001-01027`: 盤面生成。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。
- [ ] `GROUP-WBS-001-01029-ACCEPTANCE` — `WBS-001-01029`: 最初に開いたマスの周囲8マスも安全にする。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

### 対象外

固定パズルモード、未確定UI、その他のWBS 01027–01042外のゲーム仕様変更。盤面作業に不要な既存ルール変更。

### 参照仕様

- `docs/game-spec.md`

### 関連実装・テスト

- `src/board.asm`
- `src/game.asm`
- `src/cursor.asm`
- `tests/ (既存の盤面/ゲームASMテストなし)`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

初回マスを含む盤面内3×3から地雷が除かれ、初回の隣接数0、候補不足を安全に扱い、重複配置がなく、仕様で列挙する EASY/NORMAL/HARD・中央/辺/四隅・RESTART の確認が通る。地雷数/数字/クリア判定の既存挙動を壊さない。

### 自動検証条件

既存Python testsにゲームASM単体テストはない。`make` のRGBDSビルドに加え、ケース表を用意し、利用可能な機械シミュレーション/エミュレータ検証があれば記録する。`DEBUG_SHOW_MINES` 有効時の安全領域も確認する。

### Human確認条件

SameBoy等での盤面操作を行う場合は実施者が結果を記録する。自動テストで代替しない。

### 必要な証跡

コミットSHA、ビルド/自動テスト結果、難易度・座標のケース表、必要なエミュレータ確認結果。

### 未確定事項

WBS完了条件が汎用文面のため、ゲーム状態をどの機械テストで読むかは実装後に具体化する。人の実機確認を必須にするかは受入判断。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-UI-001` — 入力リピート・SELECTの役割・未確定UI表示を整理する

**仮ID:** `MIG-UI-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `question`（既存ラベル）<br>
**担当区分案:** Codex（仕様判断項目あり）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01054`, `WBS-001-01073`, `WBS-001-01104`, `WBS-001-01140`<br>
**親Issue候補:** なし（root候補）<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

残っている入力/UI項目を、現行仕様と実装に照らして決定し、必要な表示/操作だけを実装する。現行 `docs/game-spec.md` はSELECTを「未定」とし、01140の「UI表示」は具体化されていない。

### 作業範囲

リピート入力が要るかの判断、SELECTの役割決定、未確定UI項目の対象・表示仕様の特定。必要と決まった場合は `src/input.asm`、`src/cursor.asm`、`src/graphics.asm` 等を更新する。

**作業チェックリスト**

- [ ] `WBS-001-01073` — `WBS-001-01073` リピート入力は未実装。カーソル移動実装後に必要なら検討する
- [ ] `WBS-001-01104` — `WBS-001-01104` SELECTボタンの役割を確定する
- [ ] `WBS-001-01140` — `WBS-001-01140` UI表示

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01054-ACCEPTANCE` — `WBS-001-01054`: UI・追加仕様。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

### 対象外

固定パズル画面・新規ゲームモードのUIは固定パズル仕様候補に分ける。

### 参照仕様

- `docs/graphics-spec.md`

### 関連実装・テスト

- `docs/game-spec.md`
- `docs/graphics-spec.md`
- `src/input.asm`
- `src/cursor.asm`
- `src/graphics.asm`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

判断結果を仕様書に記録し、実装が必要な場合は仕様と操作が一致する。実装不要なら根拠付きで不要と確認する。

### 自動検証条件

仕様記録差分、対象箇所のテスト/ビルド。現在UIの自動受入条件は未定なので、先に仕様を決める。

### Human確認条件

SELECT等のユーザー体験判断が必要なときはユーザーの決定を得る。Codexだけで操作感を承認しない。

### 必要な証跡

決定根拠、仕様diff、該当テスト/ビルド結果。

### 未確定事項

キーリピート要否、SELECT割当、01140がどの画面/表示を指すか。ユーザー判断まで実装を先行しない。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-PUZZLE-001` — 固定パズルモードを完了する

**仮ID:** `MIG-PUZZLE-001`<br>
**Issue種類:** 親Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01141`<br>
**親Issue候補:** なし（root候補）<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

固定された問題を選択・プレイできるモードを、仕様・問題データ・ツール・収録問題・ゲーム実装・検証の独立作業で完成させる。group固有目的は固定パズルモードが本体に加わること。

### 作業範囲

配下候補Issueの調整と親固有の受入を行う。

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01141-ACCEPTANCE` — `WBS-001-01141`: 固定パズルモード。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

**Sub-issue候補チェックリスト**

- [ ] `MIG-PUZZLE-MODE-SPEC-001` — 固定パズルのモード・画面遷移仕様を決める
- [ ] `MIG-PUZZLE-DATA-SPEC-001` — 固定パズル問題データとROM形式を決める
- [ ] `MIG-PUZZLE-GEN-001` — 固定パズルデータ生成・検証ツールを作成する
- [ ] `MIG-PUZZLE-CONTENT-001` — 承認済み固定パズル問題を制作・検証する
- [ ] `MIG-PUZZLE-RUNTIME-001` — 固定パズルのゲームフローを実装する
- [ ] `MIG-PUZZLE-VERIFY-001` — 固定パズルモード全体の受入検証を管理する

### 対象外

通常モードの仕様変更、未承認の問題仕様決定。

### 参照仕様

- `docs/game-spec.md`

### 関連実装・テスト

- `docs/game-spec.md`
- `docs/graphics-spec.md`
- `src/game.asm`
- `src/graphics.asm`
- `src/board.asm`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

候補Issueをすべて受入可能な状態にし、固定パズル仕様の全体が `docs/game-spec.md` 等の正本と一致し、親固有の遷移/操作/問題内容受入が確認される。子issueが閉じたことだけで親を完了扱いしない。

### 自動検証条件

子issueの機械検証を再取得し、全問題とモード全体の検証記録を確認する。

### Human確認条件

未確定の製品仕様と問題品質をユーザーが承認する。Human実機確認は別子issueの本人記録が必要。

### 必要な証跡

承認仕様、全自動検証、Human受入、ROM SHA、コミットSHA。

### 未確定事項

モード選択方法・問題数/分類/推測の扱い等の決定は未確定。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-PUZZLE-MODE-SPEC-001` — 固定パズルのモード・画面遷移仕様を決める

**仮ID:** `MIG-PUZZLE-MODE-SPEC-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `question`（既存ラベル）<br>
**担当区分案:** Codex（製品判断待ちを含む）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01142`, `WBS-001-01143`, `WBS-001-01144`, `WBS-001-01145`, `WBS-001-01146`, `WBS-001-01147`, `WBS-001-01148`, `WBS-001-01149`, `WBS-001-01150`<br>
**親Issue候補:** MIG-PUZZLE-001<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

通常モードと固定パズルモードの選択から、選択・開始・ポーズ・終了・次問題までの動きを定義する。

### 作業範囲

01143–01150の決定事項を `docs/game-spec.md`、表示に関わる項目を必要に応じ `docs/graphics-spec.md` に記録する。

**作業チェックリスト**

- [ ] `WBS-001-01143` — `WBS-001-01143` 通常モードと固定パズルモードの選択方法を決める
- [ ] `WBS-001-01144` — `WBS-001-01144` 固定パズルモードの画面遷移を決める
- [ ] `WBS-001-01145` — `WBS-001-01145` 問題選択画面の表示内容と操作方法を決める
- [ ] `WBS-001-01146` — `WBS-001-01146` 問題番号、難易度、盤面サイズ、地雷数の扱いを決める
- [ ] `WBS-001-01147` — `WBS-001-01147` 初期開封マスと初期フラグの有無・扱いを決める
- [ ] `WBS-001-01148` — `WBS-001-01148` 経過時間、MINE表示、クリア表示、ゲームオーバー表示の扱いを決める
- [ ] `WBS-001-01149` — `WBS-001-01149` ポーズメニューのRESUME / RESTART / BACK TO TITLEの動作を決める
- [ ] `WBS-001-01150` — `WBS-001-01150` 問題クリア後の次問題への遷移方法を決める

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01142-ACCEPTANCE` — `WBS-001-01142`: 固定パズルモードの基本仕様を決める。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

### 対象外

問題データ形式・生成ツール・実装は別issue。

### 参照仕様

- `docs/game-spec.md`
- `docs/graphics-spec.md`

### 関連実装・テスト

- `docs/game-spec.md`
- `docs/graphics-spec.md`
- `src/game.asm`
- `src/graphics.asm`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

8つの列挙項目の決定が参照仕様に揃い、関連する画面と操作の状態遷移が矛盾なく読める。未確定事項はユーザー決定として保留する。

### 自動検証条件

Markdown整合性確認、仕様項目のチェック表。実装テストは後続。

### Human確認条件

画面遷移・選択操作・クリア後の次問題をユーザーが決定/承認する。

### 必要な証跡

仕様書のcommit SHAと決定表。

### 未確定事項

プロダクト動作の未記載事項は推測せずユーザーに提示する。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-PUZZLE-DATA-SPEC-001` — 固定パズル問題データとROM形式を決める

**仮ID:** `MIG-PUZZLE-DATA-SPEC-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `question`（既存ラベル）<br>
**担当区分案:** Codex（形式判断待ちあり）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01151`, `WBS-001-01152`, `WBS-001-01153`, `WBS-001-01154`, `WBS-001-01155`, `WBS-001-01156`, `WBS-001-01157`<br>
**親Issue候補:** MIG-PUZZLE-001<br>
**依存Issue候補:** MIG-PUZZLE-MODE-SPEC-001<br>
**分割・統合理由:** 独立したデータ契約を持つためモード画面仕様と別issue。依存は設計上の提案でWBSに明示されていない。

### 目的・背景

問題データの正本形式、フィールド、初期状態、ROM配置、索引、検証条件を決め、後続の生成ツールとランタイムが同じ契約を使えるようにする。

### 作業範囲

01152–01157のデータ契約項目を記録する。

**作業チェックリスト**

- [ ] `WBS-001-01152` — `WBS-001-01152` 問題データの正本形式を決める
- [ ] `WBS-001-01153` — `WBS-001-01153` 問題番号、盤面幅、盤面高さ、地雷配置を表す項目を決める
- [ ] `WBS-001-01154` — `WBS-001-01154` 初期開封マス、初期フラグ、難易度、説明文等の項目を決める
- [ ] `WBS-001-01155` — `WBS-001-01155` ROM組み込み用データ形式を決める
- [ ] `WBS-001-01156` — `WBS-001-01156` 複数問題を参照するインデックスまたはポインタテーブル形式を決める
- [ ] `WBS-001-01157` — `WBS-001-01157` 不正な問題データのバリデーション条件を決める

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01151-ACCEPTANCE` — `WBS-001-01151`: 固定パズル問題データの仕様を決める。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

### 対象外

具体的な形式/schemaはユーザー承認前に仮定しない。

### 参照仕様

- `docs/game-spec.md`

### 関連実装・テスト

- `docs/game-spec.md`
- `docs/json-format.md`
- `src/board.asm`
- `src/game.asm`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

各フィールドの意味と許容値、ROM表現/複数問題アクセス方法、不正データ条件が文書化され、モード仕様との整合が確認される。

### 自動検証条件

仕様項目のschema/例を作り、後続バリデータで通る正常/異常ケースを設計する。

### Human確認条件

要件を変える製品判断はユーザー確認を得る。

### 必要な証跡

承認済みデータschema、正常/異常fixture案、commit SHA。

### 未確定事項

正本の形式・問題ID・説明文・初期フラグ表現等は未確定。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PUZZLE-MODE-SPEC-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-PUZZLE-GEN-001` — 固定パズルデータ生成・検証ツールを作成する

**仮ID:** `MIG-PUZZLE-GEN-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01158`, `WBS-001-01159`, `WBS-001-01160`, `WBS-001-01161`, `WBS-001-01162`, `WBS-001-01163`, `WBS-001-01164`, `WBS-001-01165`, `WBS-001-01166`, `WBS-001-01167`, `WBS-001-01168`, `WBS-001-01169`, `WBS-001-01170`, `WBS-001-01171`, `WBS-001-01172`, `WBS-001-01173`<br>
**親Issue候補:** MIG-PUZZLE-001<br>
**依存Issue候補:** MIG-PUZZLE-DATA-SPEC-001<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

承認した固定問題データ契約を読み、検証し、周囲数/解法検査/ROM組込み用データを再現可能に生成する。

### 作業範囲

01159–01173のスクリプト名/I/O、読み込み、盤面/初期条件検証、周囲数、解法、難易度、ASM/binary/index出力、エラー、README/Makefile統合を扱う。

**作業チェックリスト**

- [ ] `WBS-001-01159` — `WBS-001-01159` Pythonスクリプトのファイル名と入出力仕様を決める
- [ ] `WBS-001-01160` — `WBS-001-01160` `tools/` 配下に問題生成スクリプトを作成する
- [ ] `WBS-001-01161` — `WBS-001-01161` 正本の問題データを読み込む処理を実装する
- [ ] `WBS-001-01162` — `WBS-001-01162` 盤面サイズ、地雷数、地雷配置のバリデーションを実装する
- [ ] `WBS-001-01163` — `WBS-001-01163` 初期開封マスと初期フラグのバリデーションを実装する
- [ ] `WBS-001-01164` — `WBS-001-01164` 各セルの周囲地雷数を自動計算する
- [ ] `WBS-001-01165` — `WBS-001-01165` 問題がクリア可能か検証するソルバーを実装する
- [ ] `WBS-001-01166` — `WBS-001-01166` 推測を必要としない問題かどうかを検証する
- [ ] `WBS-001-01167` — `WBS-001-01167` 必要に応じて一意解かどうかを検証する
- [ ] `WBS-001-01168` — `WBS-001-01168` 問題の難易度を評価する指標を決める
- [ ] `WBS-001-01169` — `WBS-001-01169` ROM組み込み用ASMまたはバイナリを生成する
- [ ] `WBS-001-01170` — `WBS-001-01170` 問題インデックスまたはポインタテーブルを生成する
- [ ] `WBS-001-01171` — `WBS-001-01171` 不正な問題を検出した場合に分かりやすいエラーを表示する
- [ ] `WBS-001-01172` — `WBS-001-01172` 固定パズル問題生成ツールの使い方を`tools/README.md`に追記する
- [ ] `WBS-001-01173` — `WBS-001-01173` 必要に応じてMakefileへ問題データ生成処理を追加する

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01158-ACCEPTANCE` — `WBS-001-01158`: 固定パズル問題生成Pythonスクリプトを作成する。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

### 対象外

問題の個数/難易度等の採用判断と問題コンテンツは別。

### 参照仕様

- `docs/game-spec.md`

### 関連実装・テスト

- `tools/README.md`
- `Makefile`
- `docs/game-spec.md`
- `tools/ (新規ツールは未存在)`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

承認仕様に沿う有効データを決定的に生成し、不正データを明確に拒否し、指定されたsolver/guessing/uniqueness条件を確認する。

### 自動検証条件

正常/異常・境界・生成出力の自動テストを追加し `python3 -m unittest discover -s tests` と生成コマンドを実施する。

### Human確認条件

人の操作/画面確認は後続issue。

### 必要な証跡

入力fixture、生成物hash/差分、テスト結果、使用手順。

### 未確定事項

solverの一意性/推測不要判定の厳密な基準と難易度尺度は、データ仕様承認時に確定する。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PUZZLE-DATA-SPEC-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-PUZZLE-CONTENT-001` — 承認済み固定パズル問題を制作・検証する

**仮ID:** `MIG-PUZZLE-CONTENT-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex（収録方針の判断あり）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01174`, `WBS-001-01175`, `WBS-001-01176`, `WBS-001-01177`, `WBS-001-01178`, `WBS-001-01179`, `WBS-001-01180`, `WBS-001-01181`, `WBS-001-01182`, `WBS-001-01183`<br>
**親Issue候補:** MIG-PUZZLE-001<br>
**依存Issue候補:** MIG-PUZZLE-DATA-SPEC-001, MIG-PUZZLE-GEN-001<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

初版に載せる固定問題の範囲を決め、tutorial/EASY/NORMAL/HARDの各問題を作り、重複と推測要件を確認する。

### 作業範囲

問題数/難易度分類の確定、問題データ作成、ツール検証、推測/重複整理。

**作業チェックリスト**

- [ ] `WBS-001-01175` — `WBS-001-01175` 初版で収録する問題数を決める
- [ ] `WBS-001-01176` — `WBS-001-01176` 問題の難易度分類を決める
- [ ] `WBS-001-01177` — `WBS-001-01177` チュートリアル用問題を作成する
- [ ] `WBS-001-01178` — `WBS-001-01178` EASY問題を作成する
- [ ] `WBS-001-01179` — `WBS-001-01179` NORMAL問題を作成する
- [ ] `WBS-001-01180` — `WBS-001-01180` HARD問題を作成する
- [ ] `WBS-001-01181` — `WBS-001-01181` 各問題をPythonスクリプトで検証する
- [ ] `WBS-001-01182` — `WBS-001-01182` 推測が必要な問題を除外または明示する
- [ ] `WBS-001-01183` — `WBS-001-01183` 重複・類似しすぎた問題を整理する

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01174-ACCEPTANCE` — `WBS-001-01174`: 固定パズル問題を作成する。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

### 対象外

ゲームランタイム実装は別issue。

### 参照仕様

- `docs/game-spec.md`

### 関連実装・テスト

- `docs/game-spec.md`
- `tools/README.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

初版の問題数・難易度分類が承認済みで、各問題がdata contractとgenerator検査を通り、推測要否や類似重複が判断済みである。

### 自動検証条件

各問題のschema検証・solver結果・重複/難易度の記録。

### Human確認条件

問題構成と推測許容に関する製品判断はユーザー承認待ち。

### 必要な証跡

問題データ、検証結果、各問題の判定/未確定記録。

### 未確定事項

初版問題数、難易度分布、チュートリアルの要件、推測が必要な問題の表示方針は未確定。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PUZZLE-DATA-SPEC-001` を先行作業として提案。
- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PUZZLE-GEN-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-PUZZLE-RUNTIME-001` — 固定パズルのゲームフローを実装する

**仮ID:** `MIG-PUZZLE-RUNTIME-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01184`, `WBS-001-01185`, `WBS-001-01186`, `WBS-001-01187`, `WBS-001-01188`, `WBS-001-01189`, `WBS-001-01190`, `WBS-001-01191`, `WBS-001-01192`, `WBS-001-01193`, `WBS-001-01194`, `WBS-001-01195`, `WBS-001-01196`<br>
**親Issue候補:** MIG-PUZZLE-001<br>
**依存Issue候補:** MIG-PUZZLE-MODE-SPEC-001, MIG-PUZZLE-DATA-SPEC-001, MIG-PUZZLE-GEN-001, MIG-PUZZLE-CONTENT-001<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

承認仕様とROM問題データに沿って、選択・ロード・初期化・プレイ・終了/再開/遷移をゲーム本体へ接続する。

### 作業範囲

01185–01196のモード選択、問題選択、ロード、盤面設定、ランダム配置禁止、判定、restart/title/next、通常モード非回帰を扱う。

**作業チェックリスト**

- [ ] `WBS-001-01185` — `WBS-001-01185` ゲームモード選択画面または選択処理を追加する
- [ ] `WBS-001-01186` — `WBS-001-01186` 固定パズル問題選択画面を追加する
- [ ] `WBS-001-01187` — `WBS-001-01187` 選択した問題データをROMから読み込む処理を実装する
- [ ] `WBS-001-01188` — `WBS-001-01188` 固定問題開始時に盤面データを初期化する
- [ ] `WBS-001-01189` — `WBS-001-01189` 固定問題の地雷配置と周囲地雷数を盤面へ設定する
- [ ] `WBS-001-01190` — `WBS-001-01190` 初期開封マスと初期フラグを盤面へ反映する
- [ ] `WBS-001-01191` — `WBS-001-01191` 固定パズルモードではランダム地雷配置を行わないようにする
- [ ] `WBS-001-01192` — `WBS-001-01192` 固定パズルモードのクリア判定とゲームオーバー判定を実装する
- [ ] `WBS-001-01193` — `WBS-001-01193` RESTARTで同じ問題を最初からやり直せるようにする
- [ ] `WBS-001-01194` — `WBS-001-01194` BACK TO TITLEまたはモード選択への復帰を実装する
- [ ] `WBS-001-01195` — `WBS-001-01195` 問題クリア後の遷移を実装する
- [ ] `WBS-001-01196` — `WBS-001-01196` 通常モードの動作に影響がないことを確認する

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01184-ACCEPTANCE` — `WBS-001-01184`: 固定パズルモードを実装する。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

### 対象外

新規機能以外のゲーム仕様改定は含めない。

### 参照仕様

- `docs/game-spec.md`
- `docs/graphics-spec.md`

### 関連実装・テスト

- `src/game.asm`
- `src/board.asm`
- `src/graphics.asm`
- `src/cursor.asm`
- `tests/ (固定パズル画面テストなし)`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

固定問題は保存済み盤面から開始し、固定モードではランダム配置せず、指定画面遷移・終了・再開が承認仕様どおりで、通常モードに回帰がない。

### 自動検証条件

RGBDSビルド、データ/状態遷移の自動テスト、通常モード回帰チェック。現行 `src/game.asm` に固定モード処理は見当たらない。

### Human確認条件

Human操作感確認は別の受入issueで行い、Codexで完了代用しない。

### 必要な証跡

commit SHA、ビルド/テスト結果、テストROMと仕様traceability。

### 未確定事項

固定モードの画面/UI内容は先行spec issueの承認結果を使う。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PUZZLE-MODE-SPEC-001` を先行作業として提案。
- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PUZZLE-DATA-SPEC-001` を先行作業として提案。
- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PUZZLE-GEN-001` を先行作業として提案。
- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PUZZLE-CONTENT-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-PUZZLE-VERIFY-001` — 固定パズルモード全体の受入検証を管理する

**仮ID:** `MIG-PUZZLE-VERIFY-001`<br>
**Issue種類:** 親Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01197`<br>
**親Issue候補:** MIG-PUZZLE-001<br>
**依存Issue候補:** MIG-PUZZLE-RUNTIME-001<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

自動確認とHuman確認を分離して、全問題・遷移・勝敗・初期表示を受け入れる。

### 作業範囲

Codex検証issueとHuman SameBoy/必要時の別機器確認を束ね、親固有の全体受入を記録する。

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01197-ACCEPTANCE` — `WBS-001-01197`: 固定パズルモードを検証する。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

**Sub-issue候補チェックリスト**

- [ ] `MIG-PUZZLE-VERIFY-CODEX-001` — 固定パズルの自動・機械検証を行う
- [ ] `MIG-PUZZLE-VERIFY-HUMAN-001` — SameBoy・必要時の実機で固定パズルを確認する

### 対象外

仕様変更や問題数の新たな決定はしない。

### 参照仕様

- `docs/game-spec.md`

### 関連実装・テスト

- `docs/game-spec.md`
- `src/game.asm`
- `tests/`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

自動検証とHuman確認の双方が記録され、固定パズルの全体受入条件が明示される。子issue Closedだけで親をCloseしない。

### 自動検証条件

子issue結果と全問題のテスト一覧を照合。

### Human確認条件

本人のSameBoy結果・必要に応じ実機/別エミュレータ結果が必須。

### 必要な証跡

ROM SHA、問題一覧、test logs、SameBoy/実機の実施者・version・結果。

### 未確定事項

WBSでは必要に応じた別環境確認とあり、どの問題/環境を必須とするかは実施時に決める。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PUZZLE-RUNTIME-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-PUZZLE-VERIFY-CODEX-001` — 固定パズルの自動・機械検証を行う

**仮ID:** `MIG-PUZZLE-VERIFY-CODEX-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01198`, `WBS-001-01199`, `WBS-001-01200`, `WBS-001-01201`, `WBS-001-01202`<br>
**親Issue候補:** MIG-PUZZLE-VERIFY-001<br>
**依存Issue候補:** MIG-PUZZLE-RUNTIME-001<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

画面遷移・盤面表示・クリア/ゲームオーバー・初期開封/旗を承認仕様とデータ全件で機械検証する。

### 作業範囲

01198–01202のCodex検証5項目をテスト化する。

**作業チェックリスト**

- [ ] `WBS-001-01198` — `WBS-001-01198` 問題選択、開始、リスタート、終了の画面遷移を確認する
- [ ] `WBS-001-01199` — `WBS-001-01199` 全問題の盤面表示が正しいことを確認する
- [ ] `WBS-001-01200` — `WBS-001-01200` 全問題を実際にクリアできることを確認する
- [ ] `WBS-001-01201` — `WBS-001-01201` 地雷を開いた場合のゲームオーバー動作を確認する
- [ ] `WBS-001-01202` — `WBS-001-01202` 初期開封マスと初期フラグの表示を確認する

### 対象外

SameBoyの本人による体験確認はHuman候補Issueへ。

### 参照仕様

- `docs/graphics-spec.md`
- `docs/game-spec.md`

### 関連実装・テスト

- `src/game.asm`
- `src/graphics.asm`
- `tests/`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

各fixture/problemで項目を網羅し、期待仕様に対する失敗を検出するテストがpassする。

### 自動検証条件

`python3 -m unittest discover -s tests`、生成ツールの検証、ROM buildを実行。エミュレータを使う自動テストがなければ不足を記録する。

### Human確認条件

人の試聴/操作はこのIssueの完了条件に含めない。

### 必要な証跡

テスト結果、対象全問題一覧、ROM/commit SHA。

### 未確定事項

実行可能なGB machine emulation test harnessの有無を実施時に確認する。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PUZZLE-RUNTIME-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-PUZZLE-VERIFY-HUMAN-001` — SameBoy・必要時の実機で固定パズルを確認する

**仮ID:** `MIG-PUZZLE-VERIFY-HUMAN-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01203`, `WBS-001-01204`<br>
**親Issue候補:** MIG-PUZZLE-VERIFY-001<br>
**依存Issue候補:** MIG-PUZZLE-VERIFY-CODEX-001<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

Codex自動テスト後、全問題の表示・操作・クリアと必要な別環境動作を人が受け入れる。

### 作業範囲

01203–01204。問題一覧を手作業で開始し、画面・操作・勝敗を確認する。

**作業チェックリスト**

- [ ] `WBS-001-01203` — `WBS-001-01203` SameBoyで全問題の表示・操作・クリアを確認する
- [ ] `WBS-001-01204` — `WBS-001-01204` 実機または別エミュレータでも必要に応じて確認する

### 対象外

テスト自動化の実装は別issue。

### 参照仕様

- `現時点でWBSにspec参照なし。関連する仕様判断を先行させる。`

### 関連実装・テスト

- `docs/game-spec.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

Humanの本人確認結果が記録されるまでCloseしない。

### 自動検証条件

Codex build/automated checks がpassしていることを開始条件として取得する。

### Human確認条件

SameBoyで全問題を表示/操作/クリア。WBSが必要と判断する場合は実機か別エミュレータでも確認。

### 必要な証跡

実施者、SameBoy/別環境version、ROM SHA、問題ID別結果と所見。

### 未確定事項

「必要に応じて」の実機/別エミュレータ範囲、実機がない場合の扱いはユーザー判断。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PUZZLE-VERIFY-CODEX-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-SOUND-001` — ゲームサウンドを完成する

**仮ID:** `MIG-SOUND-001`<br>
**Issue種類:** 親Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01205`<br>
**親Issue候補:** なし（root候補）<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

Pocket Sweeperの初版用BGM、効果音素材、再生イベントを別成果として制作・接続し、全体のサウンド受入を管理する。

### 作業範囲

BGM制作/研究、SFX素材、ランタイム再生の子候補を管理し、初版BGMとSFXを実際の画面/操作へ結び付ける。

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01205-ACCEPTANCE` — `WBS-001-01205`: サウンド。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

**Sub-issue候補チェックリスト**

- [ ] `MIG-BGM-001` — 初版BGMの制作・統合を完了する
- [ ] `MIG-SFX-001` — 初版ゲーム効果音のJSON資産を作成する
- [ ] `MIG-SOUND-RUNTIME-001` — BGM/SFXのゲーム内再生を完了する

### 対象外

研究成果だけで初版用BGM完成とみなさない。

### 参照仕様

- `docs/sound-spec.md`
- `docs/json-format.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `docs/json-format.md`
- `src/sound.asm`
- `Makefile`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

初版BGM・効果音の全候補/再生・受入が成立し、親固有の混在/音量/チャンネル受入が確認された時に完了とする。

### 自動検証条件

子Issueのasset validation、ビルド、サウンド検査結果を照合。

### Human確認条件

最終聴感/操作時の聴こえ方はHuman結果が必要。

### 必要な証跡

ROM SHA、asset SHA、test logs、Human listening reports。

### 未確定事項

BGM自動編曲研究はgroup内に存在するが、初版制作は人のhUGETracker作曲が正本。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-BGM-001` — 初版BGMの制作・統合を完了する

**仮ID:** `MIG-BGM-001`<br>
**Issue種類:** 親Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01441`<br>
**親Issue候補:** MIG-SOUND-001<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

初版title/game/clearの3曲を制作・採用し、曲データをROMへ組み込む作業を管理する。ゲーム状態から各曲を呼び出す処理は `MIG-SOUND-RUNTIME-001` の担当とし、音楽研究は別の独立Issueで追跡する。

### 作業範囲

WBS-001-01441のgroup受入に加え、楽曲作成・機械支援・曲間のHuman品質確認・曲データの変換/配置・最終試聴を子Issueへ分ける。BGM再生イベントの接続はこのIssueの実装範囲に含めない。

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01441-ACCEPTANCE` — `WBS-001-01441`: 3曲のproduction BGM作成・統合というgroup目的を確認する。

**Sub-issue候補チェックリスト**

- [ ] `MIG-BGM-CODEX-SUPPORT-001` — 曲データの追跡・ビルド確認
- [ ] `MIG-BGM-HUMAN-CREATE-001` — 初版3曲を作曲・確定
- [ ] `MIG-BGM-HUMAN-REVIEW-001` — 3曲の音色・音量・チャンネル構成を確認
- [ ] `MIG-BGM-CODEX-INTEGRATE-001` — 確定曲を変換・配置しROMへ組み込む
- [ ] `MIG-BGM-HUMAN-LISTEN-001` — 再生イベント接続後に最終試聴

### 対象外

Humanが作る楽曲そのものをCodexに生成させない。自動作曲研究を本番3曲の代替としない。

### 参照仕様

- `docs/sound-spec.md`
- `docs/json-format.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `docs/json-format.md`
- `assets/bgm_title.uge (未作成)`
- `assets/bgm_game.uge (未作成)`
- `assets/bgm_clear.uge (未作成)`
- `Makefile`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

3曲の `.uge` 正本、Human作曲・曲間品質判断を追跡し、確定データを変換・配置してROMへ組み込む。ゲーム状態からの再生イベント接続は `MIG-SOUND-RUNTIME-BGM-001` に分ける。統合・再生の両方が揃った後にHuman最終試聴を行う。子IssueのClosedだけでgroup固有受入を満たしたことにしない。

### 自動検証条件

asset path / export / `make` の検証結果と子issue状況。

### Human確認条件

SameBoyの音楽品質・一貫性はHuman承認必須。

### 必要な証跡

3曲のasset SHA、export/build情報、ROM SHA、Human試聴記録。

### 未確定事項

WBS-001-01684は元WBS上では01441の子だが、本文はproduction BGM完成を目的としない研究と明記する。移行後は研究を独立rootにし、01684の元のWBS parentはCSVで保持、BGMとの関係はrelated linkとして残す。研究の未完了を01441/BGMの受入条件に含めない。

### 既存Issueとの関係

GitHub全Issue照合で同一作業は検出されていない。`MIG-MUSIC-RESEARCH-001` は目的の異なる研究Issueで、親子・依存ではなく関連Issueとして相互リンクする。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---
## `MIG-BGM-CODEX-SUPPORT-001` — 人が作る初版BGM資産の機械的な追跡・入力確認を整える

**仮ID:** `MIG-BGM-CODEX-SUPPORT-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01608`, `WBS-001-01609`, `WBS-001-01610`<br>
**親Issue候補:** MIG-BGM-001<br>
**依存Issue候補:** なし（Human資産前に手順準備可。資産を使う受入は作成後）<br>
**分割・統合理由:** 01608〜01610はWBS actor=codexだが本文の作業主体は人。入力資産作成と機械支援を分離する提案。

### 目的・背景

HumanがhUGETrackerで作る3つの正本 `.uge` に対して、Codexはファイル追跡と入力側の機械的整合確認を行う。作曲・音楽的修正・曲データ変換・ROM組込みを代行/重複実装しない。

### 作業範囲

各3曲の正本の存在・Git追跡、指定名、入力形式/メタデータなどの機械検査と必要な入力前提を記録する。曲変換、ROM配置、MakefileのROM組込み変更は統合Issueに限定する。

**作業チェックリスト**

- [ ] `CODEX-SUPPORT-WBS-001-01608` — 人が作成した `WBS-001-01608` タイトル曲正本の追跡・入力形式確認を機械的に行う
- [ ] `CODEX-SUPPORT-WBS-001-01609` — 人が作成した `WBS-001-01609` プレイ中曲正本の追跡・入力形式確認を機械的に行う
- [ ] `CODEX-SUPPORT-WBS-001-01610` — 人が作成した `WBS-001-01610` クリア曲正本の追跡・入力形式確認を機械的に行う

### 対象外

曲作り、音色/音量判断、HumanのSameBoy試聴。

### 参照仕様

- `docs/graphics-spec.md`
- `docs/sound-spec.md`
- `docs/json-format.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `docs/json-format.md`
- `assets/bgm_title.uge`（未登録）
- `assets/bgm_game.uge`（未登録）
- `assets/bgm_clear.uge`（未登録）

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

3曲の正本が指定pathで追跡され、入力検査結果と必要な前提が記録されている。実際の変換・ROM組込み・build受入は `MIG-BGM-CODEX-INTEGRATE-001` の責任とする。

### 自動検証条件

存在する入力検証を実行し、path/format/hash等の確認を保存する。`.uge`変換、ROM配置、build target変更はこのIssueに実装しない。

### Human確認条件

UGe作成と聴取はHuman Issueで実施する。Codexは本人の作曲・品質判断を代替しない。

### 必要な証跡

asset/ROM SHA、export方法、make/test output。

### 未確定事項

利用できる機械入力検査が既存test/toolで足りるかは実作業時に確認する。曲変換/生成ASM保管・ROM link条件は統合Issueで確定し、本Issueでは実装しない。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了依存はない。Human作曲とCodex入力追跡/検査の準備は並行できるため、相互の開始をblocked-byにしない。作成資産はCodex supportによる検査とROM統合に必要。本IssueはROM変換・配置・Makefile統合を行わない。

## `MIG-BGM-HUMAN-CREATE-001` — 初版3曲をhUGETrackerで作曲・確定する

**仮ID:** `MIG-BGM-HUMAN-CREATE-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01608`, `WBS-001-01609`, `WBS-001-01610`<br>
**親Issue候補:** MIG-BGM-001<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同じhUGETracker正本/担当者/制作サイクルに属する3曲を一つのIssue内チェックリストへ統合。

### 目的・背景

初版用タイトル/プレイ中/クリアBGMの正本 `.uge` を人が制作・確定する。

### 作業範囲

`assets/bgm_title.uge`、`assets/bgm_game.uge`、`assets/bgm_clear.uge` をhUGETracker上で作成/保存し、WBS本文の指定曲を個別に確認する。

**作業チェックリスト**

- [ ] `HUMAN-CREATE-WBS-001-01608` — `WBS-001-01608` 初版用タイトルBGMのhUGETracker正本データ `assets/bgm_title.uge` を人が作成・確定する
- [ ] `HUMAN-CREATE-WBS-001-01609` — `WBS-001-01609` 初版用プレイ中BGMのhUGETracker正本データ `assets/bgm_game.uge` を人が作成・確定する
- [ ] `HUMAN-CREATE-WBS-001-01610` — `WBS-001-01610` 初版用クリアBGMのhUGETracker正本データ `assets/bgm_clear.uge` を人が作成・確定する

### 対象外

Codexによる作曲・メロディ/伴奏生成。形式変換/機械検証は別issue。

### 参照仕様

- `docs/graphics-spec.md`
- `docs/sound-spec.md`
- `docs/json-format.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `docs/json-format.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

3つの `.uge` 正本を人が制作・確定し、ファイル名/用途/実施者/commit SHAを記録する。Codex支援Issueは並行開始できるが、資産を使う受入は正本作成後に行う。

### 自動検証条件

Codex support issueで存在/export/build検査。

### Human確認条件

HumanがhUGETrackerで制作/保存し、必要な内容の確定を行う。

### 必要な証跡

Human実施者、hUGETracker version、3 asset path/commit SHA、作成確認。

### 未確定事項

音楽的方向/各曲の長さ・loop等はsound specに従い、未記載の内容はHumanが決める。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-BGM-HUMAN-REVIEW-001` — 初版3曲の音色・音量・チャンネル構成を人が比較する

**仮ID:** `MIG-BGM-HUMAN-REVIEW-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01611`<br>
**親Issue候補:** MIG-BGM-001<br>
**依存Issue候補:** MIG-BGM-HUMAN-CREATE-001（必須）<br>
**分割・統合理由:** 01611は作品品質を人が確認する内容であり、Codexの客観検査に置き換えない。

### 目的・背景

初版3曲に対して、WBS本文が求める音色・音量・チャンネル構成の一貫性を人が判断する。

### 作業範囲

3曲を同じ条件で再生し、差異・許容判断・修正結果を記録する。

**作業チェックリスト**

- [ ] `WBS-001-01611` — `WBS-001-01611` 初版用BGM3曲の音色・音量・チャンネル構成の統一性を人が確認する

### 対象外

Codexの数値比較だけで品質を承認しない。

### 参照仕様

- `docs/sound-spec.md`
- `docs/json-format.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `docs/json-format.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

初版3曲すべてをHumanが比較し、採否・修正点・音色/音量/チャンネル構成の判断を記録する。確認結果または未解決事項が残る場合は完了しない。

### 自動検証条件

曲データ/チャンネル構成の機械検査が利用可能なら補助に使う。

### Human確認条件

SameBoy等で実際に3曲を聴いて音楽的な統一感を判断する。

### 必要な証跡

実施者、ROM/曲asset SHA、再生条件、判断と観察結果。

### 未確定事項

WBS actorはcodexだが本文はHuman確認を求める。提案はHuman担当、要ユーザー承認。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

必須先行Issue: `MIG-BGM-HUMAN-CREATE-001`。3曲の実ファイルが揃う前に一貫性の判断は完了できない。判断が未完了なら、Codexは未承認のproduction曲をROMへ組み込まない。親Issueの依存関係に頼らず、このHuman作業Issue自身に先行関係を持たせる。

## `MIG-BGM-CODEX-INTEGRATE-001` — 初版BGMの曲データを変換・配置してROMへ組み込む

**仮ID:** `MIG-BGM-CODEX-INTEGRATE-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01612`<br>
**親Issue候補:** MIG-BGM-001<br>
**依存Issue候補:** MIG-BGM-HUMAN-CREATE-001, MIG-BGM-CODEX-SUPPORT-001, MIG-BGM-HUMAN-REVIEW-001（すべて必須）<br>
**分割・統合理由:** WBS-001-01612をCodex実装とHumanの実音確認へ分割。

### 目的・背景

Humanが確定・品質確認したproduction BGMの曲データ変換、アセット配置、ROMへの組み込みを一つのCodex実装Issueとして管理する。ゲーム状態から再生routineを呼ぶイベント接続は `MIG-SOUND-RUNTIME-BGM-001` が担当し、同じ処理を重ねて実装しない。

### 作業範囲

WBS-001-01612のCodex側作業のみを管理する。Humanが作成し承認した `.uge` から既存仕様に沿って再生データを出力し、ROMへ配置・リンクする。入力資産と生成物、build結果、ROM SHA-256を記録する。title/game/clear状態判定やBGM再生開始routineのイベント接続は対象外。

**作業チェックリスト**

- [ ] `CODEX-INTEGRATE-WBS-001-01612` — `WBS-001-01612` 確定した初版3曲の曲データ変換・配置とROM組み込みを行う。イベントroutingは含めない。

### 対象外

新曲制作、音楽的調整、最終試聴/品質承認。

### 参照仕様

- `docs/game-spec.md`
- `docs/sound-spec.md`
- `docs/json-format.md`

### 関連実装・テスト

- `src/sound.asm`
- `src/game.asm`
- `Makefile`
- `docs/sound-spec.md`
- `docs/json-format.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

3曲の承認済み正本から再生データを生成でき、データ配置・ROM bank/section・build結果が既存仕様と一致する。ゲーム状態から再生を呼ぶ処理は変更せず、このIssueの差分がasset conversion/placement/ROM incorporationに限られる。Human試聴は後続Issueで実施する。

### 自動検証条件

既存のexport手順、asset validation、`make`/ROM buildを実行し、入力asset SHA、出力データ、ROM SHAとログを保存する。イベント発火の試験は `MIG-SOUND-RUNTIME-BGM-001` に分ける。

### Human確認条件

Humanによる曲間の音質判断は `MIG-BGM-HUMAN-REVIEW-001`、ゲーム内再生の最終試聴は `MIG-BGM-HUMAN-LISTEN-001` で行う。本IssueをHuman確認済みにしない。

### 必要な証跡

入力 `.uge` のSHA、変換方法/コマンド、生成再生データ、ROM SHA、build/testログ。

### 未確定事項

現行のexport契約・配置先・asset symbolが確定していない場合は、`docs/sound-spec.md` と実装から確認し、推測せず設計判断を記録する。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

必須先行Issue: `MIG-BGM-HUMAN-CREATE-001`（組み込む曲データの実体）、`MIG-BGM-CODEX-SUPPORT-001`（入力追跡/機械検査の完了）、`MIG-BGM-HUMAN-REVIEW-001`（production曲のHuman品質判断）。Codex支援はHuman作曲と並行して準備できるが、3曲がない間はその入力検査の最終受入も統合もできない。再生イベント接続は別Issueで、同じ処理を重複実装しない。

## `MIG-BGM-HUMAN-LISTEN-001` — 統合・再生処理済み初版BGMをSameBoyで最終確認する

**仮ID:** `MIG-BGM-HUMAN-LISTEN-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01612`<br>
**親Issue候補:** MIG-BGM-001<br>
**依存Issue候補:** MIG-BGM-CODEX-INTEGRATE-001, MIG-SOUND-RUNTIME-BGM-001（双方必須）<br>
**分割・統合理由:** 一つのWBSにCodex integrationとHuman listeningが混在するため分割。

### 目的・背景

確定した曲データとtitle/game/clearの再生イベントroutingを備えたROMを、HumanがSameBoyで実際に確認する。曲間の抽象的な音色比較は別のHuman review Issueで扱う。

### 作業範囲

WBS-001-01612のHuman側作業のみを管理する。最新版のintegrated ROMでtitle/game/clearへ遷移し、それぞれ適切なBGMが開始・切替・終了することを聴取する。

**作業チェックリスト**

- [ ] `HUMAN-LISTEN-WBS-001-01612` — `WBS-001-01612` 統合済み3曲をゲーム状態から再生し、SameBoyで最終確認する。

### 対象外

BGMコードの実装は別issue。

### 参照仕様

- `docs/game-spec.md`
- `docs/sound-spec.md`
- `docs/json-format.md`

### 関連実装・テスト

- `docs/game-spec.md`
- `docs/sound-spec.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

曲データ統合とruntime実装の両方が完了した後、統合済み同一ROMをSameBoyで使用する。Human本人がtitle/game/clearの実音、音質、音量、切替、音切れ、重複再生を確認し、実施者・環境・SameBoy version・ROM SHA・結果・未解決事項を記録する。どちらかの先行Issueが未完了、または本人結果がない場合は完了しない。

### 自動検証条件

GitHub上で `MIG-BGM-CODEX-INTEGRATE-001` と `MIG-SOUND-RUNTIME-BGM-001` の受入済みcommitを確認し、試聴ROM SHAがその統合結果と一致することを確認する。

### Human確認条件

SameBoyでtitle/game/clear各状態を操作・試聴し、本人が所見を記録する。Codexは試聴結果を代行しない。

### 必要な証跡

実施者、実施日、SameBoy version/環境、commit/ROM SHA、操作手順、title/game/clear各状態の曲名・音質・音量・切替・音切れ・重複再生の結果、未解決事項。

### 未確定事項

WBSのactor humanを維持しつつCodex部分を新issueとして提案。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

必須先行Issueは `MIG-BGM-CODEX-INTEGRATE-001` と `MIG-SOUND-RUNTIME-BGM-001`。前者は同一ROMに曲データがあること、後者はgame-state event routingがあることを保証する。どちらか未完了なら対象ROMを作れず、Human確認を開始/完了しない。親Issueの状態は依存として扱わない。

## `MIG-MUSIC-RESEARCH-001` — PD曲のGame Boy自動編曲方式を段階的に検証する

**仮ID:** `MIG-MUSIC-RESEARCH-001`<br>
**Issue種類:** 親Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01684`<br>
**親Issue候補:** なし（独立root。元WBS parentはCSVに保持）<br>
**依存Issue候補:** なし。`MIG-BGM-001`はrelated linkのみ<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

パブリックドメイン曲を入力としたGame Boy向け自動編曲方式を、要件、権利/provenance、4ch設計、prototype、end-to-end生成、Human試聴、実用性評価まで独立して調査する。WBS本文どおり、production BGM完成は目的ではなく、研究結果は初版3曲の完成条件ではない。

### 作業範囲

WBS-001-01684固有の目的・group受入と、正式なparent metadataに属するresearch子Issueを管理する。source WBSでは01684のparentは01441だが、GitHub移行後は独立rootにする。本文に列挙された子作業は各WBSのfrontmatter parentを再確認して候補へ割り当てる。

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01684-ACCEPTANCE` — `WBS-001-01684`: 要件、入力・権利、4ch設計、prototype、生成、Human試聴、実用性評価を段階的に確認する。production BGMを完成させる条件にはしない。

- [ ] `MIG-MUSIC-ARRANGEMENT-001` — NormalizedScore/ArrangementPlan研究
- [ ] `MIG-MUSIC-16SEC-LISTEN-001` — 16秒Maple Leaf Rag研究ROMのHuman確認

### 対象外

初版BGMのhUGETracker制作を自動編曲へ置換しない。異なる実験ROMを一つの評価へまとめない。

### 参照仕様

- `docs/sound-spec.md`
- `docs/json-format.md`
- `docs/generated-song-technical-foundation.md`
- `docs/generated-song-approach-comparison.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `docs/generated-pd-arrangement-design.md`
- `docs/generated-pd-arrangement-requirements.md`
- `tools/maple_leaf_rag_prototype.py`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

WBS-001-01684に記された研究範囲とHuman選択・評価を記録し、各研究work itemの根拠・結果・未解決事項を追跡できる。研究成果が否定的または未完了でも、そのことだけでproduction BGMやreleaseをblockしない。

### 自動検証条件

各子issueのtests / pipeline resultsを再取得。

### Human確認条件

Human listen項目は実際の本人のSameBoy結果が必要。

### 必要な証跡

各研究doc、コード/ROM SHA、比較ログ、Human評価の実施者と結果。

### 未確定事項

研究方式・権利・入力形式・Human評価は研究Issue内の判断事項として残す。WBS上の元parent 01441は対応表に保存し、移行先parentに再利用しない。`MIG-BGM-001` とは関連Issueリンクで相互参照し、dependency/sub-issue関係は作らない。

### 既存Issueとの関係

`MIG-BGM-001`とは音楽分野で関連するが、本Issueは自動編曲研究、同Issueはproduction BGMであり成果・受入が異なる。研究が初版production BGMに必須である仕様根拠はWBS-001-01684本文にない。related linkのみを設け、相互にblockしない。

### 依存関係の解釈

未完了production BGM候補へのdependencyは設けない。WBS source columnsには元parent `WBS-001-01441`を履歴として保持する。Issue hierarchy/depends_onはWBSの移行判断として独立させ、`source_wbs`同様に流用元関係と現行親子・依存を混同しない。

## `MIG-MUSIC-ARRANGEMENT-001` — NormalizedScoreからArrangementPlanを説明可能に検証する

**仮ID:** `MIG-MUSIC-ARRANGEMENT-001`<br>
**Issue種類:** 親Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01734`<br>
**親Issue候補:** MIG-MUSIC-RESEARCH-001<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

NormalizedScoreからArrangementPlanへ音符を縮約する過程をsource_event_id単位で説明できるようにした実装を、Machine出力とHuman試聴を含めて受け入れる。64-row JSON問題は別範囲として扱う。

### 作業範囲

未完了のhuman listen・full-song pipeline・ROM layout・tempo retestを子issueとして維持。親本文の説明を受入条件に使う。

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01734-ACCEPTANCE` — `WBS-001-01734`: Human判断に従い、NormalizedScore → ArrangementPlanの縮約をsource_event_id単位で説明可能に診断・再設計・実装・検証する。JSON 64-row問題は後段として分離する。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

**Sub-issue候補チェックリスト**

- [ ] `MIG-MUSIC-ARRANGEMENT-LISTEN-001` — 新ArrangementPlan ROMを人がSameBoyで試聴する
- [ ] `MIG-MUSIC-STRUCTURE-LISTEN-001` — Structure-aware ArrangementPlan ROMを人がSameBoyで試聴する
- [ ] `MIG-MUSIC-FULLSONG-E2E-001` — full-song JSONからUGE・ASM・ROMまでを機械検証する
- [ ] `MIG-MUSIC-FULLSONG-LISTEN-001` — full-song ROMを人がSameBoyで試聴する
- [ ] `MIG-MUSIC-ROM-LAYOUT-001` — full-song ROMのsong data配置を解決する
- [ ] `MIG-MUSIC-TEMPO-RETEST-001` — tempo修正版抜粋ROMを人が再試聴する

### 対象外

64-row JSONとMaple Leaf Rag全体の別途音楽品質判定をこのIssueへ吸収しない。

### 参照仕様

- `docs/generated-pd-diagnostic-design.md`
- `docs/generated-pd-maple-leaf-rag-integrated-arrangement-design.md`

### 関連実装・テスト

- `docs/generated-pd-diagnostic-design.md`
- `docs/generated-pd-maple-leaf-rag-integrated-arrangement-design.md`
- `tools/maple_leaf_rag_prototype.py`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

source_event単位の変換根拠と配下の独立検証が揃い、Groupの目的が達成されたことを確認する。

### 自動検証条件

出力diff・pipeline tests・全子issue結果を参照。

### Human確認条件

同一でないROM試聴を別々にHumanが評価する。

### 必要な証跡

候補ROM SHA、source JSON/plan結果、実験ごとの評価記録。

### 未確定事項

front-matterでは01754と01764も01734の子であるが、bodyの子一覧には含まれない。現行階層はfront matterを採用し、固有目的は保持する。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- `WBS-001-01734` → `WBS-001-01733`: 承認済み基準SHA時点で完了済み。履歴参照として保持し、GitHub blocked-byは作らない。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-MUSIC-ARRANGEMENT-LISTEN-001` — 新ArrangementPlan ROMを人がSameBoyで試聴する

**仮ID:** `MIG-MUSIC-ARRANGEMENT-LISTEN-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01740`<br>
**親Issue候補:** MIG-MUSIC-ARRANGEMENT-001<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

WBS-001-01739で用意済みの新ArrangementPlan ROMを人が試聴し、対象を特定して結果を記録する。

### 作業範囲

同一ROMのSHAを固定してSameBoyで試聴し、課題/判断を記録する。

**作業チェックリスト**

- [ ] `WBS-001-01740` — `WBS-001-01740` 新ArrangementPlan ROMをHumanがSameBoyで試聴する

### 対象外

実装済みPlanや設計を再作成しない。

### 参照仕様

- `docs/sound-spec.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `docs/generated-pd-maple-leaf-rag-integrated-human-evaluation.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

Human試聴の本人記録がある。

### 自動検証条件

依存する完了済みWBS-001-01739のROM/証跡を再取得。

### Human確認条件

SameBoyで実際に聴く。

### 必要な証跡

実施者、SameBoy version、ROM SHA、聴感所見。

### 未確定事項

依存先01739はbaselineでcomplete。新しいROMがなければ停止し、勝手に再生成/再採用しない。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- `WBS-001-01740` → `WBS-001-01739`: 承認済み基準SHA時点で完了済み。履歴参照として保持し、GitHub blocked-byは作らない。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-MUSIC-STRUCTURE-LISTEN-001` — Structure-aware ArrangementPlan ROMを人がSameBoyで試聴する

**仮ID:** `MIG-MUSIC-STRUCTURE-LISTEN-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01746`<br>
**親Issue候補:** MIG-MUSIC-ARRANGEMENT-001<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

Structure-aware plan ROMを、新ArrangementPlan ROMとは別対象として人が試聴評価する。

### 作業範囲

対象ROM、source/plan variant、結果を混同せず記録する。

**作業チェックリスト**

- [ ] `WBS-001-01746` — `WBS-001-01746` structure-aware ArrangementPlan ROMをHumanがSameBoyで試聴する

### 対象外

`MIG-MUSIC-ARRANGEMENT-LISTEN-001`の試聴結果を流用しない。

### 参照仕様

- `docs/sound-spec.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `docs/generated-pd-maple-leaf-rag-structure-aware-arrangement.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

Human本人の試聴結果が専用の証跡へ記録される。

### 自動検証条件

完了済みWBS-001-01745の後段pipeline/ROM証跡を再取得。

### Human確認条件

SameBoyで構造維持と聴感を判断する。

### 必要な証跡

実施者、SameBoy version、ROM SHA、聴取比較条件と判断。

### 未確定事項

同じ親groupでもROMの別実験なので、同一Issue checklistへ統合しない。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- `WBS-001-01746` → `WBS-001-01745`: 承認済み基準SHA時点で完了済み。履歴参照として保持し、GitHub blocked-byは作らない。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-MUSIC-FULLSONG-E2E-001` — full-song JSONからUGE・ASM・ROMまでを機械検証する

**仮ID:** `MIG-MUSIC-FULLSONG-E2E-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01752`<br>
**親Issue候補:** MIG-MUSIC-ARRANGEMENT-001<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

検証済みfull-song JSONをUGE/ASM/ROMの後続pipelineへ通し、生成経路と出力を機械的に確かめる。

### 作業範囲

WBSが示す `tools/json_to_uge.py`、`tools/json_to_huge_asm.py`、`tools/build_sound_test_rom.py` のend-to-end接続を検証する。

**作業チェックリスト**

- [ ] `WBS-001-01752` — `WBS-001-01752` full-song JSONからUGE・ASM・ROMをend-to-end検証する

### 対象外

Human聴感評価、ROM layout redesignの別作業。

### 参照仕様

- `docs/sound-spec.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `tools/json_to_uge.py`
- `tools/json_to_huge_asm.py`
- `tools/build_sound_test_rom.py`
- `tests/test_emit_full_song_json.py`
- `tests/test_json_to_uge.py`
- `tests/test_build_sound_test_rom.py`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

入力JSONから必要な出力が作れ、すべての変換/ビルド条件が成功し、入力と成果物が追跡できる。

### 自動検証条件

`tests/test_emit_full_song_json.py`、`tests/test_json_to_uge.py`、`tests/test_build_sound_test_rom.py`等の関連testsに加え、実ファイルend-to-endを記録する。

### Human確認条件

Human試聴は別issueで行う。

### 必要な証跡

コマンド、tool versions、JSON/UGE/ASM/ROM SHA、test logs。

### 未確定事項

完了済みWBS-001-01751のmachine validationを先行証跡として使う。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- `WBS-001-01752` → `WBS-001-01751`: 承認済み基準SHA時点で完了済み。履歴参照として保持し、GitHub blocked-byは作らない。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-MUSIC-FULLSONG-LISTEN-001` — full-song ROMを人がSameBoyで試聴する

**仮ID:** `MIG-MUSIC-FULLSONG-LISTEN-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01753`<br>
**親Issue候補:** MIG-MUSIC-ARRANGEMENT-001<br>
**依存Issue候補:** MIG-MUSIC-FULLSONG-E2E-001<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

full-song JSON pipelineから生成された特定ROMを人がSameBoyで試聴し、結果を保存する。

### 作業範囲

Codex E2E output SHAと同じROMを聴く。

**作業チェックリスト**

- [ ] `WBS-001-01753` — `WBS-001-01753` full-song ROMをHumanがSameBoyで試聴する

### 対象外

別のexcerpt/Plan ROMの結果を転記しない。

### 参照仕様

- `docs/sound-spec.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `docs/generated-pd-maple-leaf-rag-structure-aware-arrangement.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

本人のSameBoy listen reportがfull-song ROM SHAに紐づく。

### 自動検証条件

MIG-MUSIC-FULLSONG-E2E-001の成功とROM checksumを確認する。

### Human確認条件

HumanがSameBoyで全対象を聴き、所見を記録。

### 必要な証跡

実施者、SameBoy version、full-song ROM SHA、所見。

### 未確定事項

現行Human評価が未提供ならincompleteのまま。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- `WBS-001-01753` → `WBS-001-01752`: WBSに明記された依存。正式 blocked-by 候補: `MIG-MUSIC-FULLSONG-E2E-001`.
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-MUSIC-ROM-LAYOUT-001` — full-song ROMのsong data配置を解決する

**仮ID:** `MIG-MUSIC-ROM-LAYOUT-001`<br>
**Issue種類:** 親Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01754`<br>
**親Issue候補:** MIG-MUSIC-ARRANGEMENT-001<br>
**依存Issue候補:** MIG-MUSIC-FULLSONG-E2E-001<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

full-song song dataのsection overflowを、runtime contract/ROM容量根拠に沿って解決し、実装とMachine/Human検証の順序を束ねる。

### 作業範囲

layout実装・machine検証・ROM生成・human listenを子issueにする。

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01754-ACCEPTANCE` — `WBS-001-01754`: full-song song dataのsection overflowを、現行runtime contractと整合する方式で解決する。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

**Sub-issue候補チェックリスト**

- [ ] `MIG-MUSIC-ROM-LAYOUT-CODEX-001` — full-song song dataの配置を実装・機械検証する
- [ ] `MIG-MUSIC-ROM-LAYOUT-LISTEN-001` — full-song layout ROMを人がSameBoyで試聴する

### 対象外

ArrangementPlanの全体再設計とproduction song制作。

### 参照仕様

- `docs/sound-spec.md`
- `docs/json-format.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `docs/generated-pd-maple-leaf-rag-full-song-rom-layout-design.md`
- `src/hUGEDriver.asm`
- `tools/build_sound_test_rom.py`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

承認済み配置方式がROM map/bank/data limitに適合し、full-song ROMを生成でき、人が対象ROMを確認する。

### 自動検証条件

layout tests/build/ROM size checksを再取得。

### Human確認条件

最終SameBoy試聴の本人結果が必要。

### 必要な証跡

layout decision, build/map/ROM SHA, logs, human report.

### 未確定事項

groupのdepends_on=01752 (incomplete)をformal candidate blockerとして残す。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- `WBS-001-01754` → `WBS-001-01752`: WBSに明記された依存。正式 blocked-by 候補: `MIG-MUSIC-FULLSONG-E2E-001`.
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-MUSIC-ROM-LAYOUT-CODEX-001` — full-song song dataの配置を実装・機械検証する

**仮ID:** `MIG-MUSIC-ROM-LAYOUT-CODEX-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01757`, `WBS-001-01758`, `WBS-001-01759`<br>
**親Issue候補:** MIG-MUSIC-ROM-LAYOUT-001<br>
**依存Issue候補:** MIG-MUSIC-FULLSONG-E2E-001（WBS-001-01754の先行条件をこの実作業Issueにも直接設定）<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

先に決定したlayout方式を実装し、配置、section/bank制約、ROM生成を機械で確認する。

### 作業範囲

WBS 01757/58/59を同一成果内の順序付きチェックリストとして実施。

**作業チェックリスト**

- [ ] `WBS-001-01757` — `WBS-001-01757` full-song song data配置方式を実装する
- [ ] `WBS-001-01758` — `WBS-001-01758` full-song song data配置をmachine検証する
- [ ] `WBS-001-01759` — `WBS-001-01759` full-song ROMを生成する

### 対象外

Human listen、異なるsong data layout研究。

### 参照仕様

- `docs/sound-spec.md`

### 関連実装・テスト

- `src/hUGEDriver.asm`
- `tools/build_sound_test_rom.py`
- `tools/json_to_uge.py`
- `tools/json_to_huge_asm.py`
- `tests/test_build_sound_test_rom.py`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

配置変更がspecと一致し、machine validationに合格し、同じinputからROMを生成できる。

### 自動検証条件

関連pipeline tests、ROM map inspection、`tools/build_sound_test_rom.py`、必要なRGBDS buildを実施。

### Human確認条件

最終聴取はHuman child issue。

### 必要な証跡

commit SHA、machine log、map/ROM SHA、生成コマンド。

### 未確定事項

01758は01757後、01759は01758後。同一Issue内のチェック順にし、GitHub dependencyへ別Issueを増やさない。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- `MIG-MUSIC-FULLSONG-E2E-001` はWBS-001-01754 groupの明示depends_on 01752を満たす必須先行作業。group parentのblocked-byはこの子Issueへ自動継承されないため、実装Issue自身にも直接関係を設定する。
- 同一Issue内で01757→01758→01759の順を維持し、self-dependencyは作らない。
- E2E先行作業が未完了なら、layout仕様を実装/検証する根拠が未確定となるため作業受入をblockする。

## `MIG-MUSIC-ROM-LAYOUT-LISTEN-001` — full-song layout ROMを人がSameBoyで試聴する

**仮ID:** `MIG-MUSIC-ROM-LAYOUT-LISTEN-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01760`<br>
**親Issue候補:** MIG-MUSIC-ROM-LAYOUT-001<br>
**依存Issue候補:** MIG-MUSIC-ROM-LAYOUT-CODEX-001<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

layout修正後に生成されたROMを対象に、HumanがSameBoyで実際の再生を確認する。

### 作業範囲

01759で生成したROMのSHAを使い、ROM layout前後の対象を区別して評価する。

**作業チェックリスト**

- [ ] `WBS-001-01760` — `WBS-001-01760` full-song ROMをHumanがSameBoyで試聴する

### 対象外

機械検証やROM生成の代行、別ROM証跡流用。

### 参照仕様

- `docs/sound-spec.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `docs/generated-pd-maple-leaf-rag-full-song-json-diagnostic.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

本人が該当ROMを聴いて結果を専用証跡へ記録する。

### 自動検証条件

Codex layout childが完了し生成ROMを再取得できること。

### Human確認条件

SameBoyで試聴。

### 必要な証跡

実施者/version/ROM SHA/所見。

### 未確定事項

ROMが更新されたら古い試聴結果を新しいROMに適用しない。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- `WBS-001-01760` → `WBS-001-01759`: WBSに明記された依存。正式 blocked-by 候補: `MIG-MUSIC-ROM-LAYOUT-CODEX-001`.
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-MUSIC-TEMPO-RETEST-001` — tempo修正版抜粋ROMを人が再試聴する

**仮ID:** `MIG-MUSIC-TEMPO-RETEST-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01764`, `WBS-001-01768`<br>
**親Issue候補:** MIG-MUSIC-ARRANGEMENT-001<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

machine timing比較とtempo-only修正が完了したMaple Leaf Rag excerptを再試聴し、Human tempo判断を記録する。

### 作業範囲

group固有目的「source timingとruntime timingを一致させて再評価」とtask01768を1つの検証結果として扱う。

**作業チェックリスト**

- [ ] `WBS-001-01768` — `WBS-001-01768` tempo修正版Maple Leaf Rag抜粋ROMをHumanがSameBoyで再試聴する

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01764-ACCEPTANCE` — `WBS-001-01764`: Humanのtempo評価を受け、source timingと評価用抜粋runtime timingをmachine比較し、必要ならtempoのみ修正して再試聴する。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

### 対象外

新しいtempo方式設計やfull-song ROMの評価。

### 参照仕様

- `docs/sound-spec.md`
- `docs/json-format.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `docs/generated-pd-maple-leaf-rag-excerpt-tempo-diagnostic.md`

### 成果物

WBS front matterのoutputsに登録された予定成果物（存在・最新状態は実施時に再確認）:
- `docs/generated-pd-maple-leaf-rag-excerpt-tempo-human-evaluation.md`（調査SHA fc1919f時点で未作成）

### 受入条件

WBS-001-01767で生成したtempo-only ROMを人が聞き、tempo/timing再評価を記録する。

### 自動検証条件

完了済みWBS-001-01765/166/167のmachine evidenceとROM SHAを再取得。

### Human確認条件

SameBoyで再試聴。

### 必要な証跡

実施者/ROM SHA/tempo/source timing/所見。

### 未確定事項

Human resultが未提供。group 01764はfront matter parent 01734であり本文一覧では代替しない。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- `WBS-001-01764` → `WBS-001-01763`: 承認済み基準SHA時点で完了済み。履歴参照として保持し、GitHub blocked-byは作らない。
- `WBS-001-01768` → `WBS-001-01767`: 承認済み基準SHA時点で完了済み。履歴参照として保持し、GitHub blocked-byは作らない。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-MUSIC-16SEC-LISTEN-001` — 承認済み16秒Maple Leaf Rag単旋律ROMを人が試聴する

**仮ID:** `MIG-MUSIC-16SEC-LISTEN-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01769`, `WBS-001-01771`<br>
**親Issue候補:** MIG-MUSIC-RESEARCH-001<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

承認済み16秒・87音単旋律の変換結果を、機械照合済みの指定ROMで人がSameBoy試聴する。

### 作業範囲

Human task01771を管理し、group01769の「機械照合と試聴を別々に記録」という固有条件を保持する。

**作業チェックリスト**

- [ ] `WBS-001-01771` — `WBS-001-01771` 16秒Maple Leaf Rag単旋律ROMをHumanがSameBoyで試聴する

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01769-ACCEPTANCE` — `WBS-001-01769`: ユーザーが採用済みとしたMaple Leaf Ragの16秒・87音単旋律MIDIを、CH1 / Pulse1のみのGame Boy用ループBGMに変換する。機械照合とHumanのSameBoy聴取を別作業として記録する。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

### 対象外

完了済み変換/bridge pitch診断(01770/01772)を再度実装またはHuman試聴結果に読み替えない。

### 参照仕様

- `docs/sound-spec.md`
- `docs/json-format.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `docs/json-format.md`
- `docs/generated-maple-leaf-rag-16bars-melody-conversion.md`
- `docs/generated-maple-leaf-rag-bridge-diagnosis.md`
- `.github/workflows/maple-leaf-rag-rom.yml`

### 成果物

WBS front matterのoutputsに登録された予定成果物（存在・最新状態は実施時に再確認）:
- `docs/generated-maple-leaf-rag-16bars-melody-human-evaluation.md`（調査SHA fc1919f時点で存在）

### 受入条件

本人が同じ16秒ROMを試聴し、品質/所見をconversion recordへ追記する。

### 自動検証条件

完了済みWBS-001-01770のUGE/ASM/ROM/hashとmachine resultを前提として再取得。

### Human確認条件

SameBoyで実際に聴く。

### 必要な証跡

Human実施者/version/ROM SHA/16秒・87音版識別/所見。

### 未確定事項

WBS group frontmatter parent 01684を採用。body-list差があれば本文固有目的は保ち、parentは変えない。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- `WBS-001-01771` → `WBS-001-01770`: 承認済み基準SHA時点で完了済み。履歴参照として保持し、GitHub blocked-byは作らない。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-SFX-001` — 初版ゲーム効果音のJSON資産を作成する

**仮ID:** `MIG-SFX-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01613`, `WBS-001-01616`, `WBS-001-01617`, `WBS-001-01618`, `WBS-001-01619`, `WBS-001-01620`, `WBS-001-01621`, `WBS-001-01622`, `WBS-001-01623`<br>
**親Issue候補:** MIG-SOUND-001<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

決定、cancel、open、flag on/off、mine, clear, game-overの効果音を既存SFX JSON→ASM生成方式で作成・検証する。

### 作業範囲

WBS-01616〜01623の8音を個別に識別できるチェックリストとして管理する。

**作業チェックリスト**

- [ ] `WBS-001-01616` — `WBS-001-01616` 決定効果音を作成する
- [ ] `WBS-001-01617` — `WBS-001-01617` キャンセル効果音を作成する
- [ ] `WBS-001-01618` — `WBS-001-01618` マスを開く効果音を作成する
- [ ] `WBS-001-01619` — `WBS-001-01619` 旗を立てる効果音を作成する
- [ ] `WBS-001-01620` — `WBS-001-01620` 旗を外す効果音を作成する
- [ ] `WBS-001-01621` — `WBS-001-01621` 地雷爆発効果音を作成する
- [ ] `WBS-001-01622` — `WBS-001-01622` クリア効果音を作成する
- [ ] `WBS-001-01623` — `WBS-001-01623` ゲームオーバー効果音を作成する

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01613-ACCEPTANCE` — `WBS-001-01613`: 効果音制作。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

### 対象外

初版BGMをJSON作曲で作ること、SFXをゲームイベントへ接続すること（runtime issue）。

### 参照仕様

- `docs/sound-spec.md`
- `docs/json-format.md`
- `docs/game-spec.md`

### 関連実装・テスト

- `docs/sound-spec.md`
- `docs/json-format.md`
- `assets/se_cursor.json`
- `tools/json_to_sfx_asm.py`
- `tests/test_json_to_sfx_asm.py`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

8つのSFXが承認仕様の正本形式で追跡され、ASM生成と関連検証に成功する。

### 自動検証条件

`tools/json_to_sfx_asm.py` と関連 `tests/test_json_to_sfx_asm.py`、ROM build/asset validation。既存 `assets/se_cursor.json` はあるが他効果音の状況は作業時に再確認。

### Human確認条件

聴感上の採用判断はユーザー/Humanに確認する必要がある範囲を明記する。

### 必要な証跡

JSON/ASM SHA、ツール・test logs、音ごとの用途一覧。

### 未確定事項

特定音の表現と各音の正確な仕様は既存 `docs/sound-spec.md` にない場合に判断待ちとして記録。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-SOUND-RUNTIME-001` — BGM/SFXのゲーム内再生を完了する

**仮ID:** `MIG-SOUND-RUNTIME-001`<br>
**Issue種類:** 親Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01624`<br>
**親Issue候補:** MIG-SOUND-001<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

既存sound managerを使い、ゲーム内イベントから各BGM/SFXを再生し、チャネル共存と終了条件を一括受入する。

### 作業範囲

BGM event routingとSFX event routingを分けて管理する。

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01624-ACCEPTANCE` — `WBS-001-01624`: サウンド実装。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

**Sub-issue候補チェックリスト**

- [ ] `MIG-SOUND-RUNTIME-BGM-001` — タイトル・プレイ・クリア時のBGMを再生する
- [ ] `MIG-SOUND-RUNTIME-SFX-001` — ゲーム操作イベントへ決定/キャンセル/マス/SFXを接続する

### 対象外

音源制作/楽曲品質判断。

### 参照仕様

- `docs/sound-spec.md`
- `docs/json-format.md`

### 関連実装・テスト

- `src/sound.asm`
- `src/game.asm`
- `src/cursor.asm`
- `docs/sound-spec.md`
- `docs/json-format.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

全指定イベントで適切な資産が鳴り、BGMとSFXが承認した制御方針に従う。子issueの閉鎖だけで完了にしない。

### 自動検証条件

build, sound runtime tests, cue-to-event mapping. `src/sound.asm`にBGM/SFX低水準処理があるがゲーム本体ではTest BGM/カーソルSFXの呼び出しが主体で、全イベント連携は未確認。

### Human確認条件

各状態のSameBoyサウンド確認。

### 必要な証跡

ROM SHA、state/event map、automated logs、human listening log。

### 未確定事項

BGMとSFX同時再生の方針は `docs/sound-spec.md` の確定内容を再確認する。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-SOUND-RUNTIME-BGM-001` — タイトル・プレイ・クリア時のBGMを再生する

**仮ID:** `MIG-SOUND-RUNTIME-BGM-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01643`, `WBS-001-01648`, `WBS-001-01649`, `WBS-001-01650`<br>
**親Issue候補:** MIG-SOUND-RUNTIME-001<br>
**依存Issue候補:** なし（曲データ統合後にend-to-end受入。実装開始は並行可）<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

title/game/clearのゲーム状態と既存BGM再生routineを接続し、再生routine呼出、遷移・再開・停止を機械検証する。曲データ変換・配置・ROM組込みは `MIG-BGM-CODEX-INTEGRATE-001` の責務であり、本Issueでは同じ実装を重複しない。runtime実装と曲データ統合は並行して進められる。実資産を使うend-to-end build/testは両方の実装完了後に行い、その統合ROMを後続Human試聴へ渡す。

### 作業範囲

WBS-001-01643/01648/01649/01650のイベント接続のみを行う。イベント時に適切な既存または統合済みcueを呼ぶ。

**作業チェックリスト**

- [ ] `WBS-001-01643` — BGM再生開始routineへの呼出を実装する
- [ ] `WBS-001-01648` — title状態でtitle BGMを開始/切替する
- [ ] `WBS-001-01649` — gameplay状態でgame BGMを開始/継続する
- [ ] `WBS-001-01650` — clear状態でclear BGMまたはclear jingleを開始する。候補選択は仕様で未確定なら判断待ちとして記録する

### 対象外

新規BGM曲作り。

### 参照仕様

- `docs/sound-spec.md`
- `docs/json-format.md`
- `docs/graphics-spec.md`

### 関連実装・テスト

- `src/game.asm`
- `src/sound.asm`
- `docs/sound-spec.md`
- `docs/json-format.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

state/event mapで各状態とcueの関係を示し、title/game/clearで意図した再生routineが一度だけ呼ばれる。遷移・再開・停止時の機械検証が成功し、RGBDS buildと必要な自動テストが通る。実資産を使ったend-to-end検証は曲データ統合後に実施する。曲データ変換・ROM配置の差分はこのIssueに含めない。後続Human試聴Issueの完了を本Issueの受入条件にしない。

### 自動検証条件

再生routine呼出、状態遷移・再開・停止の機械検証、関連自動テストとRGBDS build。実資産を使うend-to-end検証は、統合Issueとruntime Issueの実装完了後に同一ROMで行う。

### Human確認条件

このCodex runtime Issueの完了に後続Human試聴は要求しない。統合ROMの実音・音質に関するHuman確認は、曲データ統合とruntimeの両方が完了した後に `MIG-BGM-HUMAN-LISTEN-001` で一度だけ行う。

### 必要な証跡

event mapping、実資産を使ったend-to-end build/testのcommit/ROM SHAとログ。Human試聴結果は後続Issueへ記録する。

### 未確定事項

clear時にfull BGMかjingleかの細部はsound specで確認。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSには別Issueへのdepends_onはない。`MIG-BGM-CODEX-INTEGRATE-001` はイベント実装開始の必須blockerにはせず、event hookは並行実装できる。ただしend-to-end acceptanceでは同Issueの統合済みassetを使う。最終Human listenerは双方を直接blockerに指定する。integrationが遅れる場合、実イベントを含む最終ROM検証とHuman確認だけが遅れる。

## `MIG-SOUND-RUNTIME-SFX-001` — ゲーム操作イベントへ決定/キャンセル/マス/SFXを接続する

**仮ID:** `MIG-SOUND-RUNTIME-SFX-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01647`, `WBS-001-01652`, `WBS-001-01653`, `WBS-001-01654`, `WBS-001-01655`, `WBS-001-01656`, `WBS-001-01657`, `WBS-001-01658`<br>
**親Issue候補:** MIG-SOUND-RUNTIME-001<br>
**依存Issue候補:** MIG-SFX-001<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

CH2/Pulse2 SFX generation/playbackを加え、決定/cancel/open/flag/mine/game-over eventsへSFXを接続する。

### 作業範囲

WBS-01647、01652–01658。

**作業チェックリスト**

- [ ] `WBS-001-01647` — `WBS-001-01647` CH2 / Pulse2効果音のSFX生成・再生対応を追加する
- [ ] `WBS-001-01652` — `WBS-001-01652` 決定操作時に決定効果音を鳴らす
- [ ] `WBS-001-01653` — `WBS-001-01653` キャンセル操作時にキャンセル効果音を鳴らす
- [ ] `WBS-001-01654` — `WBS-001-01654` マスを開いた時にマス開封効果音を鳴らす
- [ ] `WBS-001-01655` — `WBS-001-01655` 旗を立てた時に旗設置効果音を鳴らす
- [ ] `WBS-001-01656` — `WBS-001-01656` 旗を外した時に旗解除効果音を鳴らす
- [ ] `WBS-001-01657` — `WBS-001-01657` 地雷を開いた時に地雷爆発効果音を鳴らす
- [ ] `WBS-001-01658` — `WBS-001-01658` ゲームオーバー時にゲームオーバー効果音を鳴らす

### 対象外

asset creation/selected audio quality.

### 参照仕様

- `docs/sound-spec.md`
- `docs/json-format.md`
- `docs/game-spec.md`

### 関連実装・テスト

- `src/game.asm`
- `src/sound.asm`
- `src/cursor.asm`
- `tools/json_to_sfx_asm.py`
- `tests/test_build_sound_test_rom.py`
- `docs/sound-spec.md`
- `docs/json-format.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

すべての指定イベントが適切なSFX ID/channelで再生し、BGMとの共存・priority・終了後復帰が仕様に一致する。

### 自動検証条件

`tests/test_json_to_sfx_asm.py`, `tests/test_build_sound_test_rom.py`, ROM build and event coverage.

### Human確認条件

必要なSameBoy listening/interactive checksを人が実施。

### 必要な証跡

cue map、ROM SHA、test logs、Human observation if required.

### 未確定事項

CH2/Pulse2とのpriority/simultaneous playbackのWBS明示条件を仕様へ照合する。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-SFX-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-RELEASE-001` — ゲームの最終検証・公開準備を完了する

**仮ID:** `MIG-RELEASE-001`<br>
**Issue種類:** 親Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01659`<br>
**親Issue候補:** なし（root候補）<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

ゲームリリース前の全体テスト・実機準備判断・最終READMEを別受入単位で管理する。

### 作業範囲

WBS-001-01659の最終検証・公開準備を集約し、計画作成と最終検証実行を分ける。

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01659-ACCEPTANCE` — `WBS-001-01659`: ゲームのrelease対象を確認し、完了条件とユーザー判断を記録する。

**Sub-issue候補チェックリスト**

- [ ] `MIG-RELEASE-TEST-PLAN-001` — 対象範囲と受入マトリクスを先行作成
- [ ] `MIG-RELEASE-TEST-001` — 対象機能完成後の最終検証を実行
- [ ] `MIG-RELEASE-FLASHCART-001` — Humanが実機検証用flash cartridge可用性を判断
- [ ] `MIG-RELEASE-README-001` — 最終テスト結果を反映してREADMEを仕上げる

### 対象外

Issue #4のWebアプリ実装と同一視しない。

### 参照仕様

- `現時点でWBSにspec参照なし。関連する仕様判断を先行させる。`

### 関連実装・テスト

- `README.md`
- `Makefile`
- `src/`
- `tests/`
- `docs/game-spec.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

テスト計画と最終実行が別Issueで追跡され、対象機能が受け入れ可能な状態で最終検証とHuman判断を行う。READMEに確定済みの仕様・受入結果が反映される。音楽研究の未完了をrelease parentの必須条件にしない。子IssueのClosedだけでgroup固有受入を満たしたことにしない。

### 自動検証条件

子成果物と標準tests/build/を照合。

### Human確認条件

必要な実機確認/README内容/Release判断についてユーザー承認。

### 必要な証跡

テスト一覧、ROM SHA、README SHA、Human確認計画。

### 未確定事項

WBS-01660「テスト」の対象は未記載。#4のweb-specific testsだけで全体を代替しない。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---
## `MIG-RELEASE-TEST-PLAN-001` — ゲーム全体の最終テスト計画・受入マトリクスを作成する

**仮ID:** `MIG-RELEASE-TEST-PLAN-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `question`（既存ラベル）<br>
**担当区分案:** Codexが既存仕様/実装/テストから計画案を作成し、テスト範囲はユーザーが承認。GitHub assigneeは未設定。<br>
**旧WBS ID:** `WBS-001-01660`<br>
**親Issue候補:** MIG-RELEASE-001<br>
**依存Issue候補:** なし。計画は機能実装と並行して先行可能<br>
**分割・統合理由:** WBS-001-01660の曖昧な「テスト」を、事前に独立レビューできる計画成果物と、feature-complete後の実行Issueへ分割する。

### 目的・背景

最終検証より先に、release scope・test matrix・自動/Human検証・受入の境界を可視化する。機能完成を待たず計画・仕様判断を先行できるようにする。

### 作業範囲

- [ ] `RELEASE-TEST-PLAN-WBS-001-01660` — WBS-001-01660に基づき、対象機能、ROM/build、通常/固定パズル、ゲーム終了・clear・restart、soundなど既存の仕様・実装・testから確認できる範囲を一覧化する。
- Issue #4に属するWeb固有testと一般ゲームtestの境界を明記する。Web testを全体テストの代替としない。
- 各test itemに実行者、再現手順、期待結果、必要なROM/commit SHA、証跡先を割り当てる。仕様で確定していない対象/期待結果は推測せず判断質問にする。

### 対象外

最終testの実行、ゲーム仕様追加、Issue #4本文変更、未実装機能の完了判定。

### 参照仕様

- 現時点でWBS-001-01660にspecs参照なし。候補作成時の関連仕様は `docs/game-spec.md` 等を再確認する。

### 関連実装・テスト

- `tests/`
- `Makefile`
- `src/`
- `docs/game-spec.md`
- Issue #4のWeb固有検証（参照のみ）

### 成果物

承認待ちtest matrix（対象、方法、expected result、actor、証跡、関連Issue）と未確定事項。

### 受入条件

Codex案がWBS/既存仕様/実装・testに追跡可能で、ゲーム本体全体とIssue #4のWeb固有testの境界が分かる。推測した仕様を追加せず、未確定範囲に対するユーザーの採否・期待結果を記録する。

### 自動検証条件

候補matrixの各項目に参照先、test method、実行者、期待結果または判断待ちが揃うことを機械的にlint/表計算で確認する。ゲームtest suite自体は後続issueで実行。

### Human確認条件

ユーザーがrelease scope、実機検証範囲、曖昧な期待結果をレビューする。計画のユーザー承認はHumanによるゲーム実行結果とは区別する。

### 必要な証跡

承認済みmatrix、判断コメント/Issue記録、参照したWBS SHAと関連spec/test SHA。

### 未確定事項

WBS-001-01660には実行範囲・期待結果がない。固定パズルとWeb appのrelease範囲は明示承認まで確定しない。

### 既存Issueとの関係

Issue #4との関係は01660のWeb-specific testsだけを分ける部分重複候補。Issue #4全体に依存しない。

### 依存関係の解釈

先行Issueなし。実装Issueへのdependencyを設けずに計画を先行できる。承認後の最終実行Issue `MIG-RELEASE-TEST-001` はこの計画を必須先行作業とする。
---

## `MIG-RELEASE-TEST-001` — ゲーム本体の最終検証を実施して受入結果を記録する

**仮ID:** `MIG-RELEASE-TEST-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `question`（既存ラベル）<br>
**担当区分案:** Codex（範囲要判断）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01660`<br>
**親Issue候補:** MIG-RELEASE-001<br>
**依存Issue候補:** MIG-RELEASE-TEST-PLAN-001、対象機能Issue、必要なHuman受入Issue（必須。詳細は依存関係一覧）<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

承認済みのtest matrixに従い、対象feature群が揃った後でゲーム全体の最終検証を実施し結果を保存する。計画策定とは別Issueであり、feature完了前は最終実行を開始しない。

### 作業範囲

WBS-001-01660の実行・結果記録を担当する。事前にtest plan Issueで承認されたscopeに限定する。対象実装の完了後、ROM/build、通常モード、固定パズル、入力/UI、game over/clear/restart、sound等のmatrix項目を実行し、失敗は不具合Issueまたは既存candidateに紐付ける。

**作業チェックリスト**

- [ ] `WBS-001-01660` — 承認済み計画に基づく最終検証を実施し、対象・期待値・結果・ROM/commit SHAを記録する。
- web固有のPages/ブラウザtestはIssue #4で管理する。ユーザーがWeb版をrelease gateに含めると承認した場合のみ、その範囲と#4依存を別途追加する。

### 対象外

test plan作成（`MIG-RELEASE-TEST-PLAN-001`）、Issue #4のWebアプリ全体受入、未承認の仕様追加、実装担当Issue内の開発作業。

### 参照仕様

- `現時点でWBSにspec参照なし。関連する仕様判断を先行させる。`

### 関連実装・テスト

- `tests/`
- `Makefile`
- `src/`
- `docs/game-spec.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

必須先行Issueが完了し、承認済みtest matrixの対象項目がすべて実行される。期待結果、実結果、失敗/例外、commit/ROM SHA、auto/Human実施者、ログ/証跡を記録する。既知の失敗やHuman未実施があればCloseせず、次の対処と判断者を示す。

### 自動検証条件

AGENTS.mdで定めたvalidator/generator、関連テスト、ROM buildおよびmatrixの機械testを実施し、exit statusとログを保存する。ツール未使用/実機未実施を成功扱いしない。

### Human確認条件

必須Human先行Issueの本人証跡を再取得する。matrixが指定する追加のGUI/実機/操作感確認もHuman自身が実施し、Codexは結果を補完・代行しない。

### 必要な証跡

承認済みmatrix、各ケースのpass/fail/skipと根拠、環境/機器、commit/ROM SHA、テストログ、Human実施者/日付/所見、未解決バグへのリンク。

### 未確定事項

WBS-001-01660の元のscopeは曖昧。最終テスト対象機能とWeb版をrelease gateにするかはtest planでユーザー判断を得る。

### 既存Issueとの関係

WBS-001-01660とIssue #4はWeb-specific test部分だけが重複候補。一般GB game validationはこのIssueに残す。Issue #4全体をblockerにしない。

### 依存関係の解釈

最終検証Issue自身に以下の必須先行関係を設定する（parent issueの依存は継承を仮定しない）。対象機能/独立Human受入/計画/実機可用性が未完了ならfinal testを開始せず、plan issueはこれらのfeatureと並行して実行できる。

- `MIG-RELEASE-TEST-PLAN-001` — scopeと受入matrixの承認済み成果物がないと実行・結果の完全性を判定できない。
- `MIG-GAME-BOARD-001`, `MIG-UI-001` — 基本ゲーム/入力機能が不安定なら最終結果を採用できない。
- `MIG-PUZZLE-001`, `MIG-PUZZLE-RUNTIME-001`, `MIG-PUZZLE-VERIFY-001`, `MIG-PUZZLE-VERIFY-HUMAN-001` — fixed-puzzle親固有受入、runtime、検証group/Human受入を最終対象にする。親Issueの依存を子へ継承しない。
- `MIG-SOUND-001`, `MIG-BGM-001`, `MIG-SOUND-RUNTIME-001`, `MIG-SOUND-RUNTIME-BGM-001`, `MIG-SOUND-RUNTIME-SFX-001`, `MIG-BGM-HUMAN-LISTEN-001` — sound/BGM親固有受入、runtime group/個別event routing、BGM最終聴取を確認後に全体testを行う。親Issueの依存は自動継承しない。
- `MIG-RELEASE-FLASHCART-001` — Humanによる機器可用性判断がないと、承認済みmatrixの実機範囲を確定できない。

音楽研究・Maple Leaf Rag実験はproduction/release必須とする明確な根拠がないためblockerに含めない。Issue #4は関連候補であり、Web版をrelease gateに含むか承認されるまで全体dependencyにしない。

## `MIG-RELEASE-FLASHCART-001` — 実機検証用フラッシュカートの有無と方針を判断する

**仮ID:** `MIG-RELEASE-FLASHCART-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `question`（既存ラベル）<br>
**担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01661`<br>
**親Issue候補:** MIG-RELEASE-001<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

実機で検証する場合に利用可能なflash cartridgeがあるかを確認し、利用可能性/代替案を記録する。

### 作業範囲

使用可能なカート/機器と実施可能な実機範囲の判断。

**作業チェックリスト**

- [ ] `WBS-001-01661` — `WBS-001-01661` 実機確認に使うフラッシュカートの有無を検討する

### 対象外

カートの購入決定を自動化しない。

### 参照仕様

- `現時点でWBSにspec参照なし。関連する仕様判断を先行させる。`

### 関連実装・テスト

- `docs/game-spec.md`
- `Makefile`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

Humanの本人判断と検証可能な方針が記録される。

### 自動検証条件

Codexが候補手順/ROMを準備できる。

### Human確認条件

本人が所持状況と使用可否を確認し、実機確認するか代替手段か判断。

### 必要な証跡

本人の判断、機材とROM SHA、次の実施方針。

### 未確定事項

「検討する」完了条件が広い。新規購入を前提にしない。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-RELEASE-README-001` — README最終版をゲーム全体の受入後に整備する

**仮ID:** `MIG-RELEASE-README-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `documentation`（既存ラベル）<br>
**担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01662`, `WBS-001-01664`<br>
**親Issue候補:** MIG-RELEASE-001<br>
**依存Issue候補:** MIG-RELEASE-TEST-001（必須）<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

既存READMEの開発者向けWBS記述を含め、ゲームの最終版として必要な説明を合意範囲で整備する。

### 作業範囲

WBS README group/taskの独自受入を保持する。Issue #4のWeb固有項目は別範囲であり、公開された時点で必要なWebセクションだけを連携する。

**作業チェックリスト**

- [ ] `WBS-001-01664` — `WBS-001-01664` 最終版作成

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01662-ACCEPTANCE` — `WBS-001-01662`: README整備。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

### 対象外

#4のWeb公開要件がREADME全体の受入を満たすとは扱わない。

### 参照仕様

- `現時点でWBSにspec参照なし。関連する仕様判断を先行させる。`

### 関連実装・テスト

- `README.md`
- `PROJECT.md`
- `AGENTS.md`
- `docs/system-design.md`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

ゲーム全体の承認済み最終test結果・実行環境・既知制限がREADMEに正確に反映され、リンクとbuild手順が検証される。WBS-001-01664の範囲は維持し、Issue #4のWeb sectionはWeb作業が確定した部分だけ連携する。

### 自動検証条件

Markdown link/path/command consistency checks, `git diff --check`.

### Human確認条件

製品説明/公開・配布の文言は最終ユーザー判断。

### 必要な証跡

README commit SHA、link/command check、review result。

### 未確定事項

「最終版」の公開/利用者要件はWBSに未記載。Issue #4で要求するweb構成/公開URL/licenseは#4と照合する。

### 既存Issueとの関係

Issue #4とはWeb向けテスト/公開説明の範囲だけが部分重複候補。#4の対象だけでゲーム全体のテスト・READMEを完了扱いしない。残存範囲と対応する重複タスクは実施前に確認する。

### 依存関係の解釈

必須先行Issueは `MIG-RELEASE-TEST-001`。最終の対象範囲、実行結果、ROM/commit SHA、既知の問題を受け取ってREADMEの最終版に反映する。READMEの下書き準備は先行可能だが、受入結果が欠ける状態では最終化/受入をしない。テストIssueが未完了ならREADMEは古い結果を固定するリスクがあるためblockする。

## `MIG-PHASE-ALIGN-001` — main/workの変更を保全して作業基準ブランチを整える

**仮ID:** `MIG-PHASE-ALIGN-001`<br>
**Issue種類:** 移行作業用Sub-issue案（#1配下）<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `documentation`（既存ラベル）<br>
**担当区分案:** Codex + user review; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** なし（移行運用作業）<br>
**親Issue候補:** Issue #1 (proposed)<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

承認された方針に沿ってmain固有2コミットとwork固有8コミットを失わず、統合候補を再現可能に検証する。

### 作業範囲

backup refs/worktree、merge base/branch inventories、移行資料の競合解消、validator修正とwork-only WBS/music assetsの保持、統合後の検証を行う。

### 対象外

force push/rebase/reset、履歴/資料の削除、Pages publish、mainの直接更新をレビューなしに行わない。

### 参照仕様

- `現時点でWBSにspec参照なし。関連する仕様判断を先行させる。`

### 関連実装・テスト

- `AGENTS.md`
- `PROJECT.md`
- `docs/wbs-github-issues-migration-plan.md`

### 成果物

移行記録、逐次登録台帳、GitHub再取得結果、未完了131 ID全件の移行先、完了642 IDの履歴参照と既存Human証跡、Human未完了作業の担当/条件/証跡手順をまとめる。ゲーム開発作業自体の完了は要求しない。

### 受入条件

両branchのunique commitが到達可能で、最新WBS 773件を保持し、main既存migration recordを歴史として残し、統合した場合のテスト/validator結果が記録される。

### 自動検証条件

merge-base/diff/commit set; WBS validation/generator; suite; exact file comparison.

### Human確認条件

ブランチ役割/default branchの変更はuser approval後だけ。

### 必要な証跡

backup branch refs, before/after SHA, merge commit SHA, test results, conflicts resolution log.

### 未確定事項

mainを既定/Pages branchのままにするか、いつworkへ統合するかはユーザー判断。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-PHASE-REGISTER-001` — 承認済み移行計画からIssueを登録して全件照合する

**仮ID:** `MIG-PHASE-REGISTER-001`<br>
**Issue種類:** 移行作業用Sub-issue案（#1配下）<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex + user review; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** なし（移行運用作業）<br>
**親Issue候補:** Issue #1 (proposed)<br>
**依存Issue候補:** MIG-PHASE-ALIGN-001<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

本格移行承認後、安定仮IDを使い未完了WBS候補をissue/register/reconcileし、必要なSub-issueとdependencyを構成する。

### 作業範囲

最終WBS freeze/diff、stable MIG id search、逐次Issue登録、親子/依存設定、#4 duplicate resolution、対応表反映、all-WBS mapping audit。

### 対象外

承認前は作成しない。完了642項目は新規Closed issueへ変換しない。

### 参照仕様

- `現時点でWBSにspec参照なし。関連する仕様判断を先行させる。`

### 関連実装・テスト

- `該当する既存実装/テスト参照はWBSに未登録。作業開始前に最新workツリーを再確認。`

### 成果物

移行記録、逐次登録台帳、GitHub再取得結果、未完了131 ID全件の移行先、完了642 IDの履歴参照と既存Human証跡、Human未完了作業の担当/条件/証跡手順をまとめる。ゲーム開発作業自体の完了は要求しない。

### 受入条件

GitHubの全Open/Closed対象Issueを再取得し、未完了131 ID（task110/group21）すべての移行先・担当・完了条件・証跡条件を照合する。完了642 IDと既存Human証跡は履歴参照可能に保持し、未完了Human作業は本人結果未提供の状態のままIssueへ移す。登録結果と対応表の同期・全件照合を記録し、移行結果のレビューを受ける。BGM制作/試聴、未実装機能の実機確認、研究完了、ゲームreleaseはこの移行Issueの受入条件にしない.

### 自動検証条件

API GET後に行ごとにID/number/status/parent/depsを照合。API limit handling.

### Human確認条件

Human tasksは本文内に明確な手順を保持し、Human結果前に閉じない。

### 必要な証跡

各API create response/GET number, activity log, CSV SHA, final query results.

### 未確定事項

Issue #4に部分包含されるweb-specific portionを登録候補から除く/リンクする範囲を先行承認する。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PHASE-ALIGN-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-PHASE-CUTOVER-001` — GitHub Issues正本への切替とWBS履歴化を実施する

**仮ID:** `MIG-PHASE-CUTOVER-001`<br>
**Issue種類:** 移行作業用Sub-issue案（#1配下）<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `documentation`（既存ラベル）<br>
**担当区分案:** Codex + user approval; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** なし（移行運用作業）<br>
**親Issue候補:** Issue #1 (proposed)<br>
**依存Issue候補:** MIG-PHASE-REGISTER-001<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

登録済みIssueとWBSの最終照合をfreeze下で完了し、切替前検証とユーザー承認を得た後、進捗管理の正本を一度だけ安全に切り替える。

### 作業範囲

WBSと移行先ゲームIssueの進捗freeze、WBS最終SHA/ハッシュと全Issue API snapshot、全件/親子/依存/Human条件/証跡/テスト/運用文書の切替前検証、ユーザー切替承認、承認済み運用文書の通常commit反映、成立記録作成。

### 対象外

仕様正本 `docs/*.md`の移管、WBS削除、validator/CIの先行廃止。

### 参照仕様

- `現時点でWBSにspec参照なし。関連する仕様判断を先行させる。`

### 関連実装・テスト

- `AGENTS.md`
- `PROJECT.md`
- `wbs/schema.md`
- `reports/wbs.md`
- `tools/validate_wbs.py`
- `tools/generate_wbs_markdown.py`

### 成果物

移行記録、逐次登録台帳、GitHub再取得結果、未完了131 ID全件の移行先、完了642 IDの履歴参照と既存Human証跡、Human未完了作業の担当/条件/証跡手順をまとめる。ゲーム開発作業自体の完了は要求しない。

### 受入条件

ユーザー承認後に限り、WBS/Issue双方をfreezeし、基準SHA・ハッシュ/API snapshot・全件照合・Human条件/既存証跡・親子/依存・運用変更案を検証して運用文書を反映する。成立記録にUTC日時、対象branch/commit SHA、WBS最終SHA/全ファイルSHA-256、mapping commit/blob SHA/SHA-256、GitHub API取得日時/件数/Open-Closed/グラフ監査結果、承認permalink、未完了Human作業一覧と進捗再開時刻を含める。未完了ゲーム作業や新規Human実施結果は切替条件にしない。すべて揃い、Issues唯一の進捗正本を宣言してからゲーム進捗を再開する。

### 自動検証条件

validate final WBS snapshot and CSV, issue GET/search, CI checks, `git diff --check`, archived link tests.

### Human確認条件

移行内容のレビューとは別に、cutover前検証結果を示してユーザーの明示切替承認を得る。未完了ゲームの実機/GUI/試聴結果は要求せず、既存Human証跡の保持と未完了Human条件の正確なIssue移行を確認する。

### 必要な証跡

成立UTC日時、対象branchと運用文書commit SHA、WBS最終commit SHA/総合SHA-256、mapping commit/blob SHA/SHA-256、GitHub API snapshot日時・ページ/Issue件数・状態/親子/依存の照合結果、既存Human証跡の履歴参照、未完了Human作業一覧、ユーザー承認permalink、進捗更新再開時刻。

### 未確定事項

切替日・停止期間・移行後の担当体制。切替成立とIssue #1 closeは別判定とし、#1は親固有受入とユーザー承認を得るまでcloseしない。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PHASE-REGISTER-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-PHASE-ACCEPT-001` — 移行結果の最終検証・ユーザー受入を完了する

**仮ID:** `MIG-PHASE-ACCEPT-001`<br>
**Issue種類:** 移行作業用Sub-issue案（#1配下）<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex + Human user acceptance; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** なし（移行運用作業）<br>
**親Issue候補:** Issue #1 (proposed)<br>
**依存Issue候補:** MIG-PHASE-CUTOVER-001<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

登録と切替後にGitHubから実体を全件取得し、Mapping, hierarchy, dependencies, human evidence, user approvalを確認する。

### 作業範囲

全WBS rows vs issue numbers/checklists/history; all open/closed status; parent/dep graph cycles; docs/tests/branch SHA; user review.

### 対象外

親Issue closeや状態切替をCodexが先に行うこと。

### 参照仕様

- `現時点でWBSにspec参照なし。関連する仕様判断を先行させる。`

### 関連実装・テスト

- `該当する既存実装/テスト参照はWBSに未登録。作業開始前に最新workツリーを再確認。`

### 成果物

移行記録、逐次登録台帳、GitHub再取得結果、未完了131 ID全件の移行先、完了642 IDの履歴参照と既存Human証跡、Human未完了作業の担当/条件/証跡手順をまとめる。ゲーム開発作業自体の完了は要求しない。

### 受入条件

切替後に全Issue/WBS ID/状態/担当/条件/証跡/親子/依存/台帳を再取得・監査し、完了642 IDと既存Human証跡を保持、未完了Human作業を未完了として維持した移行結果をユーザーが受け入れる。未完了ゲーム作業のHuman結果は条件にしない。Issue #1のcloseは独立した親受入・承認判断とする。

### 自動検証条件

re-run final audit scripts, validation/generator/suite; API re-fetch all created issues.

### Human確認条件

ユーザーは移行記録・例外・運用切替成立をレビューする。ゲーム側Human作業が未完了でも移行受入を妨げない。

### 必要な証跡

監査報告、全件対応表、GitHub API snapshot、検証/CI SHA、既存Human証跡の参照、未完了Human条件の保持結果、ユーザー移行受入permalink。

### 未確定事項

Humanが実施すべき未完了ゲーム作業は結果がなくても正確な受入条件/手順/証跡/担当を保持して未完了で引き継げばよい。移行受入にゲーム作業の結果を要求しない。Issue #1のCloseは本Issueの切替成立と別判定であり、親固有受入と明示的ユーザー承認後だけ行う。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PHASE-CUTOVER-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## 候補間の親子関係と依存関係の一覧

### WBS parentから提案するSub-issue階層

設計レビュー反映後の正式Sub-issue候補は32 edge（WBS候補38件中の親子関係）。6件はroot。parentとdependencyは別に扱う。`MIG-MUSIC-RESEARCH-001` は独立rootで `MIG-BGM-001` とは関連Issueのみ。
- `MIG-PUZZLE-001` ← children: `MIG-PUZZLE-MODE-SPEC-001`, `MIG-PUZZLE-DATA-SPEC-001`, `MIG-PUZZLE-GEN-001`, `MIG-PUZZLE-CONTENT-001`, `MIG-PUZZLE-RUNTIME-001`, `MIG-PUZZLE-VERIFY-001`
- `MIG-PUZZLE-VERIFY-001` ← children: `MIG-PUZZLE-VERIFY-CODEX-001`, `MIG-PUZZLE-VERIFY-HUMAN-001`
- `MIG-SOUND-001` ← children: `MIG-BGM-001`, `MIG-SFX-001`, `MIG-SOUND-RUNTIME-001`
- `MIG-BGM-001` ← children: `MIG-BGM-CODEX-SUPPORT-001`, `MIG-BGM-HUMAN-CREATE-001`, `MIG-BGM-HUMAN-REVIEW-001`, `MIG-BGM-CODEX-INTEGRATE-001`, `MIG-BGM-HUMAN-LISTEN-001`
- `MIG-MUSIC-RESEARCH-001` ← children: `MIG-MUSIC-ARRANGEMENT-001`, `MIG-MUSIC-16SEC-LISTEN-001`
- `MIG-MUSIC-ARRANGEMENT-001` ← children: `MIG-MUSIC-ARRANGEMENT-LISTEN-001`, `MIG-MUSIC-STRUCTURE-LISTEN-001`, `MIG-MUSIC-FULLSONG-E2E-001`, `MIG-MUSIC-FULLSONG-LISTEN-001`, `MIG-MUSIC-ROM-LAYOUT-001`, `MIG-MUSIC-TEMPO-RETEST-001`
- `MIG-MUSIC-ROM-LAYOUT-001` ← children: `MIG-MUSIC-ROM-LAYOUT-CODEX-001`, `MIG-MUSIC-ROM-LAYOUT-LISTEN-001`
- `MIG-SOUND-RUNTIME-001` ← children: `MIG-SOUND-RUNTIME-BGM-001`, `MIG-SOUND-RUNTIME-SFX-001`
- `MIG-RELEASE-001` ← children: `MIG-RELEASE-TEST-PLAN-001`, `MIG-RELEASE-TEST-001`, `MIG-RELEASE-FLASHCART-001`, `MIG-RELEASE-README-001`

### 明示WBS `depends_on` の移行判断

| WBS relation | Candidate target | Proposed representation |
|---|---|---|
| `WBS-001-01734` → `WBS-001-01733` | `MIG-MUSIC-ARRANGEMENT-001` → `履歴` | 完了済みWBSのhistory link。GitHub blocked-byなし。 |
| `WBS-001-01740` → `WBS-001-01739` | `MIG-MUSIC-ARRANGEMENT-LISTEN-001` → `履歴` | 完了済みWBSのhistory link。GitHub blocked-byなし。 |
| `WBS-001-01746` → `WBS-001-01745` | `MIG-MUSIC-STRUCTURE-LISTEN-001` → `履歴` | 完了済みWBSのhistory link。GitHub blocked-byなし。 |
| `WBS-001-01752` → `WBS-001-01751` | `MIG-MUSIC-FULLSONG-E2E-001` → `履歴` | 完了済みWBSのhistory link。GitHub blocked-byなし。 |
| `WBS-001-01753` → `WBS-001-01752` | `MIG-MUSIC-FULLSONG-LISTEN-001` → `MIG-MUSIC-FULLSONG-E2E-001` | 異なる未完了Issueへのformal blocked-by候補。 |
| `WBS-001-01754` → `WBS-001-01752` | `MIG-MUSIC-ROM-LAYOUT-001` → `MIG-MUSIC-FULLSONG-E2E-001` | 異なる未完了Issueへのformal blocked-by候補。 |
| `WBS-001-01754` → `WBS-001-01752` を実作業へ明示 | `MIG-MUSIC-ROM-LAYOUT-CODEX-001` → `MIG-MUSIC-FULLSONG-E2E-001` | 親group依存は子に継承されないため、実作業Issueにも必須依存を設定。 |
| `WBS-001-01757` → `WBS-001-01756` | `MIG-MUSIC-ROM-LAYOUT-CODEX-001` → `履歴` | 完了済みWBSのhistory link。GitHub blocked-byなし。 |
| `WBS-001-01758` → `WBS-001-01757` | `MIG-MUSIC-ROM-LAYOUT-CODEX-001` → `MIG-MUSIC-ROM-LAYOUT-CODEX-001` | 同一Issue内のchecklist順序。self-dependencyは作らない。 |
| `WBS-001-01759` → `WBS-001-01758` | `MIG-MUSIC-ROM-LAYOUT-CODEX-001` → `MIG-MUSIC-ROM-LAYOUT-CODEX-001` | 同一Issue内のchecklist順序。self-dependencyは作らない。 |
| `WBS-001-01760` → `WBS-001-01759` | `MIG-MUSIC-ROM-LAYOUT-LISTEN-001` → `MIG-MUSIC-ROM-LAYOUT-CODEX-001` | 異なる未完了Issueへのformal blocked-by候補。 |
| `WBS-001-01764` → `WBS-001-01763` | `MIG-MUSIC-TEMPO-RETEST-001` → `履歴` | 完了済みWBSのhistory link。GitHub blocked-byなし。 |
| `WBS-001-01768` → `WBS-001-01767` | `MIG-MUSIC-TEMPO-RETEST-001` → `履歴` | 完了済みWBSのhistory link。GitHub blocked-byなし。 |
| `WBS-001-01771` → `WBS-001-01770` | `MIG-MUSIC-16SEC-LISTEN-001` → `履歴` | 完了済みWBSのhistory link。GitHub blocked-byなし。 |

- WBS `blocked_by` は全773件でなし。WBS `source_wbs` は全773件で空であり、現行のparent/depends_onやIssue hierarchyに使用しない。
- 完了済みWBS prerequisite はsha固定されたhistory reference。WBS `parent` はIssue階層案を決める独立入力。
- Fixed puzzleのspec→generator→content/runtime→verificationに追加する段階依存は作業順序案であり、現在のWBSに明記されたdependencyではない。approvalで依存要否を決めてからAPI登録する。
- `MIG-MUSIC-FULLSONG-LISTEN-001`と`MIG-MUSIC-ROM-LAYOUT-001`は明示WBS dependencyに基づくblocked-by候補。ROM layout実作業の`MIG-MUSIC-ROM-LAYOUT-CODEX-001`にもE2E dependencyを直接設定し、parentからの自動継承は仮定しない。01757→01758→01759は同一issue checklist順、Human 01760はCodex layout後。

## 後続Sub-issue案（Issue #1配下）

| 仮ID | タイトル | 目的/受入条件 | 依存 |
|---|---|---|---|
| `MIG-PHASE-ALIGN-001` | main/workの変更を保全して作業基準ブランチを整える | 承認された方針に沿ってmain固有2コミットとwork固有8コミットを失わず、統合候補を再現可能に検証する。 Acceptance: 両branchのunique commitが到達可能で、最新WBS 773件を保持し、main既存migration recordを歴史として残し、統合した場合のテスト/validator結果が記録される。 | ユーザー承認 |
| `MIG-PHASE-REGISTER-001` | 承認済み移行計画からIssueを登録して全件照合する | 本格移行承認後、安定仮IDを使い未完了WBS候補をissue/register/reconcileし、必要なSub-issueとdependencyを構成する。 Acceptance: GitHubの全Open/Closed対象Issueを再取得し、未完了131 ID（task110/group21）すべての移行先・担当・完了条件・証跡条件を照合する。完了642 IDと既存Human証跡は履歴参照可能に保持し、未完了Human作業は本人結果未提供の状態のままIssueへ移す。移行結果に対するユーザー承認を保存する。BGM制作/試聴、未実装機能の実機確認、研究完了、ゲームreleaseはこの移行Issueの受入条件にしない。 | MIG-PHASE-ALIGN-001 |
| `MIG-PHASE-CUTOVER-001` | GitHub Issues正本への切替とWBS履歴化を実施する | Cutover前にWBS/移行先のゲーム進捗をfreezeし、final SHA/hashとIssue snapshotを固定、差分/全件/階層/依存/Human条件/既存Human証跡/運用文書を検証する。ユーザーが切替を承認した後に限り、source-of-truth文書を反映し、記録項目一式を残して切替成立を宣言する。ゲーム側の未完了Human作業結果は要求しない。 | MIG-PHASE-REGISTER-001 |
| `MIG-PHASE-ACCEPT-001` | 移行結果の最終検証・ユーザー受入を完了する | Cutover後の全件監査を行い、WBS履歴/既存Human証跡/未完了Human条件・担当/受入・証跡・Issue状態/階層/依存/台帳を照合し、移行結果をユーザーが受入する。ゲーム開発の完了や新規Human実施結果は移行受入に含めない。Issue #1のCloseは別途、親固有条件の評価とユーザー承認を得た後に行う。 | MIG-PHASE-CUTOVER-001 |

- 今回、実際に作成するのはIssue #3の設計成果だけ。上記4件は承認後に#1配下へ登録する後続Issue案であり未登録。

## Issue本文標準と状態管理案

### 作業依頼

標準依頼は「Issue #NNを実施してください。」とし、Codexは着手時にIssue本文・全コメント・正式な親issue・blocked-by/blocking dependencies・参照仕様・実装/テスト・現在のGitブランチ/SHAを取得する。依存が未完了なら実行を開始せず状態を報告する。

### Issue body fields

すべてのIssueに目的、背景、範囲、対象外、参照仕様、作業チェックリスト、成果物、受入条件、自動検証、Human確認、依存、関連Issue/旧WBS IDを含める。MIG仮IDはIssue本文先頭に保持し、CSVでは正式Issue番号へ同期する。

### 状態運用

| 運用状態 | GitHub表示 | 運用 |
|---|---|---|
| 未着手 | Open、状態ラベルなし | Issueを実行可能な状態に保つ |
| 作業中 | Open、assignee/作業開始コメント | assigneeはユーザー/実行者。Codex/Human種別とは別 |
| 依存作業待ち | Open + 公式 blocked-by関係 | blockerが閉じるまで着手しない |
| 仕様判断待ち | Open + `question`（必要な場合のみ） | 問いと選択肢を本文/commentへ書く |
| レビュー待ち | Open + PR/commit/link | 自動テスト結果とレビュー対象を投稿 |
| Human確認待ち | Open + 作業開始/準備コメント | 手順/ROM SHAを提示。人の結果前はCloseしない |
| 完了 | Closed | 受入条件/検証/証跡を揃えてからClose |

Labels are not required as a state machine. Use repository stock labels only: `enhancement`, `documentation`, `question` as applicable; do not create role/status labels until need is shown. Assignee indicates a GitHub user who owns the next action; body states Codex/Human task type.

### Close policy

Close an individual issue only after scope/acceptance, required auto tests, Human results, GitHub commit/push, saved evidence, and review/approval are present. Codex may close a purely Codex implementation issue only when all conditions are machine-verifiable, evidence posted, and repo instructions allow it. Human decisions, hardware/audio/GUI/operation feel, public release, branch/default switch, and source-of-truth cutover require user confirmation. Parent issue also needs its own acceptance; all children closed alone are insufficient.

## 移行実施手順・安全な再開

1. 本Issueの移行計画、候補本文、CSV、Issue #4の境界、未確定事項をユーザーがレビューする。
2. ユーザーが候補件数・本文・担当分離・親子・依存・main/work整合方針・登録/切替手順を承認する。承認前は作業Issueを大量登録しない。
3. 承認後、Issue #1配下に移行運営用Sub-issue 4件を登録し、GETで正式parentを検証する。
4. 専用のbranch整合作業でmain/work固有履歴を保全し、ユーザー承認済みの通常merge方針のみ実施する。rebase/force/resetは行わない。今回は統合しない。
5. 移行直前のwork WBS最終SHAを承認基準`051282e0a28a69c07f7295579cbee37959c73506`と比較する。ID/status/actor/parent/dependency/本文/完了条件/証跡に差があれば登録を止め、CSV/候補/集計を更新して基準変更の影響を示しユーザー再承認を得る。
6. 登録用の短期freezeに入り、WBSと候補Issueのゲーム進捗更新を双方停止する。commit/blob SHA、WBSファイル一覧/hash、対応表hash、全対象IssueとOpen/Closed/本文/comments/assignee/親子/依存のAPI snapshotをページ総数付きで固定する。移行運営Issueの監査コメントのみ進捗更新と分離して許可する。
7. 候補ごとにstable MIG ID/WBS IDs/body hash/親依存を台帳へ`intent`として保存し、commitする。Issue searchとOpen/Closed全件listをページネーションして候補ID・旧WBS・作業範囲を照合し、二重登録がないことを確認する。
8. 親候補/rootから1件ずつPOSTする。各成功直後にissue number/URL/response/timeを台帳commitし、GET本文と状態を検証する。台帳への記録を完了してから次候補へ進む。同時登録は禁止する。
9. Issue #4はWeb固有test/READMEの部分重複として照合し、同一task全体を#4へ二重登録しない。#4で完了済みと確認されていない範囲は別Issueに残し、既存Issue番号を実在確認後のみ記録する。
10. Sub-issue/依存登録前にGETし、欠落している合意済み関係だけを追加して再GETする。WBS parentをSub-issue、depends_onをdependencyとして別々に扱い、parent dependencyの子への継承を仮定しない。自己依存/循環なしを確認する。
11. 実Issue番号/URL/状態/親/依存をAPIの再取得結果からCSVへ同期してcommitする。POST後CSV更新失敗時は登録を再実行せず、既存Issue/ledgerから番号と関係を復元する。
12. 全IssueをOpen/Closed両状態・全ページから再取得し、仮ID/WBS IDs/本文/状態/親子/依存/コメント/証跡リンクを照合する。全件、完了履歴、既存Human証跡、未完了131 ID/110 task/21 group、Human未完了条件、統合/分割/#4境界を監査する。
13. 登録結果をユーザーがレビューする。不一致や要件不足はIssue/CSVを監査付きで修正し、ユーザーが登録状態を承認する。ここでもWBSは唯一の進捗正本であり、候補Issueをゲーム進捗更新に使わない。
14. 別のcutover freezeを開始し、WBSと対象Issueのゲーム進捗を停止。再び最終SHA/hash/API snapshotと差分を固定し、親子/依存/Human条件/証跡/運用文書/必要な検証を照合する。結果をユーザーが明示承認するまで切替しない。
15. 承認済み運用文書を通常commitで更新し、A-Eに記載した成立記録を保存する。切替成立はIssue #1のCloseと別判定。
16. 承認された方法でWBSを履歴化し、旧WBS ID・状態・Human証跡・commitへのリンクを保つ。schema/reports/tools/tests/CIの停止・履歴化は承認済み変更に限る。docs/*.mdは仕様正本のまま。
17. GitHub Issuesを全ページ再取得して切替後監査を行い、Issueを唯一の進捗正本として運用開始する。未完了ゲーム/Human作業は未完了のまま保つ。
18. 移行結果と切替後監査をユーザーが受入れた後、親固有受入を別評価する。Issue #1のCloseは明示的なユーザー承認後のみ行う。

### 大量登録台帳・重複防止・再実行

登録台帳案は`reports/wbs-github-issues-migration-ledger.csv`（Issue #3では作成しない）。一行にmigration batch、stable MIG ID、旧WBS ID list、normalized body SHA-256、親/依存、状態（intent/post-response/verified/relations-verified/mapping-synced）、試行日時、API issue number/URL、GET結果、response class、CSV反映commit、pagination cursor/全ページ件数を記録する。秘密情報は台帳へ含めない。POST前にintent rowを通常commitし、POST結果ごとにledgerをcommitする。registrarは単一担当/lockとし同じ候補の並行POSTを防ぐ。

POST応答が失われた場合は、stable MIG IDでOpen/Closedを含むIssue検索をし、続けて公式Issue list APIを`state=all`かつ全ページpaginationで再取得する。MIG ID、旧WBS IDs、本文scope/body hash、親/関係を照合し、既存候補を確認できたらGETの番号・URL・状態を台帳とCSVへ復旧し、再POSTしない。検索に出ないことだけでは不存在とみなさない。全ページが成功し最新一覧を照合しても登録有無が曖昧、権限/応答/ページが欠ける場合はPOSTを再試行せず停止し、GitHub状態とledgerを保全して判断を得る。再POSTできるのは全ページ取得・検索・仮ID/WBS/scope照合のすべてが成功し、候補の不存在を確定できたときだけとする。

CSV更新失敗時はGitHub API/ledgerから実Issue番号を再同期する。親子/依存追加失敗時はGETで実状態を取得してから不足関係だけを冪等に追加する。rate limitはRetry-Afterを尊重し、network/proxy、401/403 authentication/permission、422 validation、partial responseを区別する。解消しない場合は再試行せず停止する。作成済みIssueを部分成功時に自動close/deleteしない。

## 正本切替条件とWBS履歴（レビュー修正版）

### A. 移行準備

`wbs/tasks/*.md` は唯一の進捗正本。登録済みの移行先Issueは候補・照合準備状態であり、ゲーム開発進捗の更新には使わない。移行運営Issueへの登録ログ/監査コメントはゲーム進捗から分離する。完了642 WBSと既存Human証跡は履歴として保持し、未完了131 IDのHuman作業は未完了のまま条件・担当・証跡をIssueへ移す。

### B. 切替準備・freeze

合意したfreeze時点でWBSと移行先候補Issue双方のゲーム進捗更新を停止する。移行Issueへの監査報告だけは許可し、ゲーム側の進捗、受入条件、Human結果更新とは区別する。次を固定する。

- 対象ブランチ名、Git commit SHA、`wbs/tasks/`全体のファイル名一覧と各blob SHA/総合SHA-256。
- 対応表のSHA-256とcommit/blob SHA、候補本文・運用文書のSHA。
- GitHub APIで取得した対象Issue全件（Open/Closed）、本文、コメント、assignee、labels、親子、依存、取得時刻、ページ総数/件数。
- 移行基準SHAとの差分、完了642履歴・既存Human証跡・未完了131 IDの対応関係。

freeze中にWBSまたはゲームIssueが更新されたらfreezeは無効。登録を停止し、更新前後のSHA/API snapshotを保存、差分を対応表と候補本文へ反映し、ID/状態/担当/親/依存/完了条件/Human条件を再検証する。基準に影響する変更はユーザーの再承認を得た後で新しいfreezeを開始する。登録後レビュー期間中もWBSは唯一の正本であり、変更があれば該当Issueを特定して修正し、全体の差分監査と必要なユーザー再承認が済むまでcutoverしない。

### C. 切替前検証と承認

cutover前に、全WBS対応、完了642履歴、既存Human証跡、未完了Human条件/担当/証跡、全task/group作業項目、統合/分割、#4境界、親子・依存・cycle、Open/Closed状態、Issue本文・コメント・台帳を照合する。AGENTS/PROJECT/関連文書の切替案、WBS履歴化案、CI/validator/testsの扱いもレビュー対象とする。必須自動検証が通り、例外が明記され、ユーザーが切替を明示承認するまでcutoverしない。ゲーム側の未完了BGM制作/試聴、固定機能・未実装機能の実機確認、研究、ゲームreleaseは移行cutoverの条件ではない。

### D. 正本切替と成立記録

ユーザー承認後、通常commitで承認済みAGENTS/PROJECT等の運用文書を反映する。二重更新を避け、cutover成立記録を同一commit/記録に残す。最低限の記録項目は以下。

1. 成立日時（UTC）。
2. 対象branch名と運用文書反映commit SHA。
3. WBS最終commit SHA、全ファイル総合SHA-256。
4. 移行対応表のcommit/blob SHAとSHA-256。
5. GitHub Issues snapshot取得日時、全ページ総数、Open/Closed件数、全ID照合/親子/依存/Human条件/証跡監査結果。
6. 切替前に残る未完了作業とその担当区分、Human証跡待ち状態。
7. ユーザー承認のGitHub comment/Issue permalinkと承認範囲。
8. ゲーム進捗更新を再開した日時とGitHub Issuesが唯一の進捗正本である宣言。

上記のいずれかが欠けた場合は切替不成立。成立記録の完了まではゲーム進捗更新を再開しない。切替成立はIssue #1のClose判定とは別であり、#1は親固有受入と別途ユーザー承認を得るまでOpenのまま。

### E. 切替後監査

GitHub Issuesを唯一の進捗正本として運用開始し、WBSは変更せず履歴として扱う。切替後監査でIssue状態・関係・証跡と固定WBS/対応表を照合する。例外は監査Issue/commentに記録し、WBS履歴を書き換えない。Issue #1の最終受入・Close判断はこの監査後に独立して行う。

旧WBS snapshot/SHAは保持するが、通常の復旧を理由に古い状態へ強制復元しない。`wbs/schema.md`、`reports/wbs.md`、validator/generator、test、CIの履歴化/停止は別途承認された運用変更でのみ実施する。仕様正本は引き続き `docs/*.md`。

## 正本切替後のロールバック設計

重大障害が切替後に見つかっても、過去WBS snapshotを単純に復元しない。次を順に行う。

1. GitHub Issuesへのゲーム進捗更新を停止し、停止時刻を記録する。移行監査コメントは別扱いで許可する。
2. 全Open/Closed Issueの最新本文、全コメント、state、assignee、labels、親子、依存、関連リンクをページネーション込みで取得して保全する。
3. cutover後に発生した進捗、着手/完了、新規作業、受入条件変更、担当変更、Human試聴/GUI/実機証跡を抽出する。
4. cutover時WBS/対応表snapshotと現在状態を旧WBS ID/仮ID単位で差分照合する。
5. 分割/統合されたIssue、WBSチェックリストに戻せない状態・コメント・条件、WBSに表現できない履歴を列挙する。
6. 新規Issue/更新/作業証跡を失わない復旧案を作る。安全にWBSへ逆変換できない情報はGitHub側の状態を保持する。
7. 差分、損失リスク、候補となる復旧後の正本・対応表をユーザーへ提示し、明示承認を得る。
8. 承認済み案を通常の前進commitで反映する。履歴巻戻し、force push、切替前 snapshot の上書きは禁止。
9. 復旧後の正本と全Issue/WBS ID・状態・証跡・親子・依存・対応表を再検証する。
10. ユーザーが復旧記録と正本を承認した後にだけ更新停止を解除する。

情報を安全に復元できない場合はWBSへ戻さず、GitHub Issuesとsnapshotを保全したままユーザー判断を待つ。
## Issue #3完了条件との対応

1. **移行対象件数、Issue粒度/階層、順序、正本切替条件、運用、検証、中断方法**: 本計画書と候補本文に設計案を記載。各候補はユーザー判断待ちを明記。
2. **全WBS ID・分割/統合の追跡**: primary CSVは773 ID一意行。完了642を履歴保持し、未完了131 IDを候補へ、5 split task IDsを複数仮IDとcheckbox識別子で追跡。
3. **GitHub Sub-issue/依存登録の可否と権限・操作手段**: #3の#1親登録をGETで確認。Sub-issue API read/write contextとdependency GET endpointsを記載。候補Issue/依存POSTは未実施で、その制約も記載。
4. **大量登録前のレビュー可能性**: all 38 WBS candidates/4 phase candidates (42 draft bodies) are prepared; no bulk issue was registered. User review/approval is pending.
5. **計画/CSV・issue links, duplicate, validation**: mapping verifier report and issue search show no duplicate candidate IDs or fictitious new issue numbers. Existing #4 partial overlap is open decision.
6. **git diff --check**: run before publication.
7. **Issue #1 Open and parent relation re-fetch**: #1 Open, #3 parent relation present under #1 GET and #3 is Open.

### Users review/approval before migration

- Approve 38 WBS issue candidates plus four migration phase Sub-issues (42 future issue drafts); 32 formal child edges under 9 parent candidates and 6 roots; exact milestone/labels.
- Approve actor proposal for WBS-001-01608–01611 and the WBS-001-01612 Codex integration/Human listening split. The Codex file-tracking/input-check support remains a candidate work unit; no game progress or WBS actor/status has been changed.
- Confirm #4 partial overlap boundary for 01660/01664; no WBS ID is considered fully fulfilled by #4.
- Confirm fixed puzzle product decisions and generic test/README acceptance scope; do not invent these.
- Approve the future work/main branch alignment sequence and whether/when to merge `main` into `work`.
- Approve formal WBS-derived Sub-issue relationship and proposed additional stage dependencies after reviewing that they do not make optional research block production unexpectedly.
- Approve the registration process, final baseline-change stop rule, freeze window, and later cutover before any bulk issue creation.

### Current status correction (preserved Issue #2 historic report)

The Issue #2 report text below/above preserves its time-of-investigation notes. Current GitHub state as at this Issue #3 design is: Issue #2 is **Closed**; its fixed-count condition was updated to the approved `work` baseline (773 IDs); and work SHA `051282e0a28a69c07f7295579cbee37959c73506` is the approved migration baseline. Lines saying #2 was Open, the old fixed count was unresolved, or work was only a candidate are historical notes, not current state. The final acceptance comment is linked above.

## User review decision requested

This design reaches the review stage only. The current reviewed scope is 38 WBS-backed candidate issues (29 work issues + 9 group parents; 32 child edges and 6 roots) plus 4 migration process issue drafts, 42 draft issue bodies total, not 131 issues. The 131 unfinished WBS IDs map to 115 task checklist work entries plus 21 group acceptance records; the 642 complete WBS IDs remain searchable historical records. Five split task IDs create five extra checklist entries and remain one row each in the primary mapping CSV. No new candidate issue was created and WBS/project implementation/specification were not changed.

## 追加依存関係・推奨順序（WBS明示dependencyとは区別）

以下はcandidate design上の追加関係で、WBSの`depends_on`ではありません。「必須」は後続Issue自身の正式blocked-by候補、「推奨順序」は作業開始は並行可能だが、記載理由が満たされるまで最終受入をしない関係です。parentの依存はchildへ継承されません。正式な書込は移行実施時の権限確認とユーザー承認後に限定します。

| 先行Issue候補 | 後続Issue候補 | 種別 | 理由 | 先行未完了時の影響 |
|---|---|---|---|---|
| `MIG-BGM-HUMAN-CREATE-001` | `MIG-BGM-CODEX-INTEGRATE-001` | 必須 | ROMへ組み込む曲データが存在し、Humanによる制作確定が済んでいる必要がある。 | 組込みを開始・受入できない。 |
| `MIG-BGM-HUMAN-CREATE-001` | `MIG-BGM-HUMAN-REVIEW-001` | 必須 | 実曲がなければ音色/音量/channelの比較判断ができない。 | Human品質判断は未完了となり、production曲を確定できない。 |
| `MIG-BGM-CODEX-SUPPORT-001` | `MIG-BGM-CODEX-INTEGRATE-001` | 必須 | 検査済み入力/資産追跡情報を使ってデータ変換・配置・ROM組込みを行う。 | 入力追跡/機械検査が未確定のままではROM統合を受入しない。 |
| `MIG-BGM-HUMAN-REVIEW-001` | `MIG-BGM-CODEX-INTEGRATE-001` | 必須 | production曲のHuman品質判断後にROMへ入れる。 | 未承認曲をproduction ROMに組み込まない。 |
| `MIG-BGM-CODEX-INTEGRATE-001` | `MIG-SOUND-RUNTIME-BGM-001` | 推奨順序 | game-state event routingは先行開発可能だが、実assetを使うsystem validationは統合後。 | routing codeは進められるが、実音end-to-end受入は後続。 |
| `MIG-BGM-CODEX-INTEGRATE-001` | `MIG-BGM-HUMAN-LISTEN-001` | 必須 | SameBoy listenerは統合済みROMの音を確認する。 | 試聴対象ROMがなくHuman確認不可。 |
| `MIG-SOUND-RUNTIME-BGM-001` | `MIG-BGM-HUMAN-LISTEN-001` | 必須 | title/game/clear event routingがなければ状態別試聴ができない。 | Human最終試聴は保留し、WBS-001-01612を完了にしない。 |
| `MIG-PHASE-ALIGN-001` | `MIG-PHASE-REGISTER-001` | 必須 | 移行対象branch/SHAを決めてから大量登録する。 | 誤基準への登録を防ぐため登録を開始しない。 |
| `MIG-PHASE-REGISTER-001` | `MIG-PHASE-CUTOVER-001` | 必須 | 登録済みIssues/ID照合なしに正本を切り替えない。 | WBSを唯一の進捗正本として維持する。 |
| `MIG-PHASE-CUTOVER-001` | `MIG-PHASE-ACCEPT-001` | 必須 | 切替後の状態を監査してから移行を受入する。 | 移行受入と#1最終判断を保留する。 |
| `MIG-PUZZLE-MODE-SPEC-001` | `MIG-PUZZLE-DATA-SPEC-001` | 必須 | data contractは承認されたmode/transitionを表す必要がある。 | データ形式を確定しない。 |
| `MIG-PUZZLE-MODE-SPEC-001` | `MIG-PUZZLE-RUNTIME-001` | 必須 | runtime flowは未確定mode仕様に依存する。 | runtime受入を止め、推測実装を避ける。 |
| `MIG-PUZZLE-DATA-SPEC-001` | `MIG-PUZZLE-GEN-001` | 必須 | generatorは承認済みdata schemaを使う。 | 生成形式を検証できない。 |
| `MIG-PUZZLE-DATA-SPEC-001` | `MIG-PUZZLE-CONTENT-001` | 必須 | 問題コンテンツはdata contractに従う。 | 受入可能な問題assetを作らない。 |
| `MIG-PUZZLE-DATA-SPEC-001` | `MIG-PUZZLE-RUNTIME-001` | 必須 | runtimeが読むdata formatを先に確定する。 | runtime受入は未確定形式に依存する。 |
| `MIG-PUZZLE-GEN-001` | `MIG-PUZZLE-CONTENT-001` | 必須 | 問題assetを確定validatorで検査する。 | content受入を実施できない。 |
| `MIG-PUZZLE-GEN-001` | `MIG-PUZZLE-RUNTIME-001` | 必須 | runtime用dataを再現可能に生成・検査する。 | build/runtime testを完了できない。 |
| `MIG-PUZZLE-CONTENT-001` | `MIG-PUZZLE-RUNTIME-001` | 必須 | 実際の承認済み問題assetがruntimeに必要。 | feature受入を保留する。 |
| `MIG-PUZZLE-RUNTIME-001` | `MIG-PUZZLE-VERIFY-001` | 必須 | group受入は完成したfeatureを対象とする。 | 全体verificationを始めない。 |
| `MIG-PUZZLE-RUNTIME-001` | `MIG-PUZZLE-VERIFY-CODEX-001` | 必須 | 自動/機械testは実装後に対象ROMを検証する。 | Codex acceptanceを保留する。 |
| `MIG-PUZZLE-VERIFY-CODEX-001` | `MIG-PUZZLE-VERIFY-HUMAN-001` | 必須 | Human試聴/操作対象は機械検証済みbuildに固定する。 | 人へ安全な検証buildを渡せない。 |
| `MIG-SFX-001` | `MIG-SOUND-RUNTIME-SFX-001` | 必須 | runtime eventは生成済みSFX asset/IDを使う。 | 正しい音/IDでevent wiringを受入できない。 |
| `MIG-RELEASE-TEST-PLAN-001` | `MIG-RELEASE-TEST-001` | 必須 | 実行範囲・期待値を承認した後で最終検証を行う。 | test runは開始しない。計画Issue自体はfeature完成を待たない。 |
| `MIG-PUZZLE-001` | `MIG-RELEASE-TEST-001` | 必須 | fixed-puzzle親Issue固有の受入を最終対象機能へ含める。 | fixed-puzzle group固有条件が未確定のまま最終結果を採用しない。 |
| `MIG-SOUND-001` | `MIG-RELEASE-TEST-001` | 必須 | sound親Issue固有の全体受入を最終対象機能へ含める。 | sound group条件を含む最終受入を保留する。 |
| `MIG-BGM-001` | `MIG-RELEASE-TEST-001` | 必須 | production BGM親Issue固有の制作・統合受入を最終対象機能へ含める。 | BGM group条件を含む最終受入を保留する。 |
| `MIG-GAME-BOARD-001` | `MIG-RELEASE-TEST-001` | 必須 | 盤面の完成状態を最終テストする。 | 機能test結果が暫定となる。 |
| `MIG-UI-001` | `MIG-RELEASE-TEST-001` | 必須 | 入力/UIの完成状態を最終テストする。 | 入力/表示の受入を完了できない。 |
| `MIG-PUZZLE-RUNTIME-001` | `MIG-RELEASE-TEST-001` | 必須 | release対象runtimeを全体matrixに含める。 | fixed puzzle結果が最終版を代表しない。 |
| `MIG-PUZZLE-VERIFY-001` | `MIG-RELEASE-TEST-001` | 必須 | fixed-puzzle group固有受入を完了して最終検証へ渡す。 | group acceptance漏れの恐れがある。 |
| `MIG-PUZZLE-VERIFY-HUMAN-001` | `MIG-RELEASE-TEST-001` | 必須 | 独立Human checkがrelease matrixの前提。 | Human未確認をゲーム受入と誤認する。 |
| `MIG-SOUND-RUNTIME-001` | `MIG-RELEASE-TEST-001` | 必須 | BGM/SFX共存・制御方針のsound-group受入を先に終える。 | sound systemの最終動作を評価できない。 |
| `MIG-SOUND-RUNTIME-BGM-001` | `MIG-RELEASE-TEST-001` | 必須 | title/game/clear BGM routingを全体testに含む。 | release testが音楽eventを確認できない。 |
| `MIG-SOUND-RUNTIME-SFX-001` | `MIG-RELEASE-TEST-001` | 必須 | input/game event SFX routingを全体testに含む。 | release testがSFX/eventを確認できない。 |
| `MIG-BGM-HUMAN-LISTEN-001` | `MIG-RELEASE-TEST-001` | 必須 | Humanが実音を受け入れた統合ROMを最終検証する。 | BGM未確認のまま全体受入にしない。 |
| `MIG-RELEASE-FLASHCART-001` | `MIG-RELEASE-TEST-001` | 必須 | 利用可能な実機/flashcartに合わせて承認済みmatrixの実行方法を確定する。 | 実機部分の期待範囲が曖昧なためfinal acceptanceを保留する。 |
| `MIG-RELEASE-TEST-001` | `MIG-RELEASE-README-001` | 必須 | 最終READMEは確定したtest scope/results/limitationsを反映する。 | READMEの結果・制限は確定できず、最終化を保留する。 |

追加順序は37関係（うち必須36、推奨1）。WBS由来の既存依存とは別集計する。WBS group 01754→task 01752の明示依存はgroup candidateに残し、同じgateを実装子 `MIG-MUSIC-ROM-LAYOUT-CODEX-001` 自身にも直接設定する。release final testは実装・Human受入だけをblockし、音楽研究・Maple Leaf Rag実験やIssue #4全体には依存しない。計画Issueは先行して準備でき、最終test実行Issueは承認済みrelease scopeに含まれる対象機能/Human gate完了後に開始する。


## 設計レビュー修正履歴（2026-12-01）

公開SHA `6751bb25821b91db915a7e6b7c3fd383e16992ed` のIssue #3設計を基礎に部分修正した。WBS元データ、状態、担当、既存Issueは変更しない。

| 集計 | 公開時 | レビュー後 | 変更理由 |
|---|---:|---:|---|
| WBS対応Issue案 | 37（親9/作業28） | 38（親9/作業29） | WBS-001-01660の事前テスト計画と最終実行を別Issueに分離。 |
| 移行実施Issue案 | 4 | 4 | 変更なし。 |
| 全仮Issue本文 | 41 | 42 | テスト計画案を1件追加。登録実績ではなく下書き数。 |
| WBS候補の親子辺 / root | 32 / 5 | 32 / 6 | 01684研究をBGM親から独立rootへ移し、追加TEST-PLANをRELEASE親配下へ置いた。 |
| 親候補 / 作業候補 | 9 / 28 | 9 / 29 | 親Issue数は維持。 |
| task checklist work units | 114 | 115 | WBS-001-01660を計画/実行へ分割（unique taskは110のまま）。 |
| group受入条件 | 21 | 21 | 変更なし。 |
| Human担当/確認を含む候補Issue / Human work units | 11 / 14 | 11 / 14 | BGM責務の再配置だけでHuman単位は増減しない。 |
| WBS依存のIssue blocker提案 | 3 | 4 | WBS-001-01754の親依存を実作業ROM-layout childにも直接設定。 |
| WBSにない追加順序関係 | 20 | 37 | BGM asset制作・統合/再生/試聴、feature/group受入→release-test/READMEの関係を明示。不要なHuman-create→Codex-support blockerは設けず、作曲→ROM統合と対象group固有受入→最終テストを必須化。 |

仮IDの追加は `MIG-RELEASE-TEST-PLAN-001` のみ。統合/削除したWBS候補Issueはない。WBS-001-01660の唯一の主対応表行は維持し、移行先を計画Issueと実行Issueへ分割、チェック項目IDも両方記録する。BGMの01612はCodex data integrationとHuman final listeningに分割済みの2 relationを維持し、01643/01648/01649/01650はevent routingの単一runtime Issueに保持する。


## Issue #6 登録実施時の追補（2026-12-01）

上記の候補本文と設計はIssue #3最終受入コメントにより承認された。Issue #3での「承認待ち」「未登録」はその公開時点の履歴記録であり、Issue #6の登録実施承認後の状態を示さない。Issue #6ではWBS対応38件だけを登録し、既存移行Issue #5〜#8は再登録しない。以下のBGMとIssue #4の部分重複に関する最小修正を、承認済み設計の範囲でIssue本文に反映する。

### BGM受入境界の最終修正

- `MIG-BGM-CODEX-INTEGRATE-001`（WBS-001-01612 Codex側）: 承認済み曲データの変換、ROM配置/組込み、機械検証/build検証、入力資産・生成物・ROM SHAの記録を担当する。楽曲制作とゲーム状態イベント接続は対象外。
- `MIG-SOUND-RUNTIME-BGM-001`（WBS-001-01643/01648/01649/01650）: title/play/clearと再生イベント接続、再生routine呼出、遷移/再開/停止の機械検証、RGBDS buildと必要な自動テストを担当する。曲データ制作/ROM配置は対象外。後続Human試聴の完了をこのIssueの受入条件にしない。曲データ統合とruntime開発は並行可能で、実資産を使うend-to-end検証は両実装完了後に行う。
- `MIG-BGM-HUMAN-LISTEN-001`（WBS-001-01612 Human側）: 両実装完了後、統合済みROMをSameBoyで試聴する。title/play/clearの実音、音質、音量、切替、音切れ、重複再生を確認し、実施者・環境・ROM SHA・結果・未解決事項を記録する。

この修正でHuman関係候補11 Issue/14作業単位、WBS分割5 ID、未完了task110 IDに対する115作業単位の集計は変わらない。

### Issue #4との部分重複境界

Issue #4はWeb版固有の固定ROM起動、ROM読込、ブラウザ/実機入力、Pages公開、公開artifactと公開設定、Web公開の構成/URL/ライセンス/更新説明、Web固有自動テストとブラウザ検証を担当する。WBS-001-01660はゲーム全体（GB ROM/build、ゲーム機能、通常/固定パズル、サウンド等）のテスト計画と実行を残し、#4のWeb固有起動/読込/ブラウザ入力/公開検証を重複しない。WBS-001-01664はゲーム全体のREADME最終版を残し、Web公開固有の説明文書だけを#4側へ分ける。いずれも#4への完全移行ではなく、Issue #4は変更しない。


> **登録状況注記:** 以下の各候補本文に残る「未登録・ユーザー承認待ち」は候補作成時点の履歴である。Issue #6の実施承認後、WBS対応38件は登録済みOpenとなった。実Issue番号・担当・親子・依存・statusの一覧は本書末尾の「Issue #6登録結果」に記録する。本文の仮ID・旧WBS ID・受入条件・チェックリストは登録時の承認済み候補を保持し、完了642 IDのIssue化はしていない。


## Issue #6登録結果（2026-12-01）

各候補は登録時点の既存labelを使用し、GitHub assigneeは未設定。全38件はOpen。本文の旧WBS checklist、実番号による正式関係、同時点のbody hashは台帳と照合記録を参照する。下表は候補時の「未登録」表示を現在の登録状態に更新する索引で、過去の設計受入/レビュー記録を上書きしない。

| 仮ID | 実Issue | タイトル | 担当区分 | 旧WBS ID数 | 実親Issue | 必須blocked-by | label |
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

対応表[`reports/wbs-github-issues-mapping.csv`](../reports/wbs-github-issues-mapping.csv)は全773 WBS IDを保持し、[`docs/wbs-github-issues-registration-verification.md`](wbs-github-issues-registration-verification.md)はAPI snapshot/全件照合/差分/Issue #7引継ぎを記録する。Issue #2/#3/#5/#6当時の未登録・未承認は履歴として保持し、Issue #6の現状は上記参照先を正とする。
