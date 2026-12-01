# GitHub Issues移行設計：登録候補と本文案

> すべて仮IDの未登録案です。実Issue番号ではありません。承認前にIssue作成・更新は行いません。
> WBS source: work `051282e0a28a69c07f7295579cbee37959c73506`（承認済み）。最新work `fc1919f850d3f933d314ee880a3d0de0441e2fe6`との `wbs/tasks/` 差分なし。
> WBS移行候補Issue **37件**（うち親Issue候補 9件）、別途移行実施用Sub-issue候補 **4件**。重複WBS mappingを含むtask checklist relationshipは114件。Human担当/確認を含むWBS候補Issueは **11件**。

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
| MIG-BGM-CODEX-SUPPORT-001 | 人が作る初版BGMの機械的な追跡・ビルド確認を整える | work | Codex | 3 | MIG-BGM-001 | MIG-BGM-HUMAN-CREATE-001 | enhancement |
| MIG-BGM-HUMAN-CREATE-001 | 初版3曲をhUGETrackerで作曲・確定する | work | Human | 3 | MIG-BGM-001 | なし | enhancement |
| MIG-BGM-HUMAN-REVIEW-001 | 初版3曲の音色・音量・チャンネル構成を人が比較する | work | Human | 1 | MIG-BGM-001 | MIG-BGM-HUMAN-CREATE-001 | enhancement |
| MIG-BGM-CODEX-INTEGRATE-001 | 確定した初版BGMをゲーム本体へ組み込む | work | Codex | 1 | MIG-BGM-001 | MIG-BGM-CODEX-SUPPORT-001, MIG-BGM-HUMAN-CREATE-001 | enhancement |
| MIG-BGM-HUMAN-LISTEN-001 | ゲームへ組み込んだ初版BGMをSameBoyで最終確認する | work | Human | 1 | MIG-BGM-001 | MIG-BGM-CODEX-INTEGRATE-001 | enhancement |
| MIG-MUSIC-RESEARCH-001 | PD曲のGame Boy自動編曲方式を段階的に検証する | parent | none（親Issue） | 1 | MIG-BGM-001 | なし | enhancement |
| MIG-MUSIC-ARRANGEMENT-001 | NormalizedScoreからArrangementPlanを説明可能に検証する | parent | none（親Issue） | 1 | MIG-MUSIC-RESEARCH-001 | なし | enhancement |
| MIG-MUSIC-ARRANGEMENT-LISTEN-001 | 新ArrangementPlan ROMを人がSameBoyで試聴する | work | Human | 1 | MIG-MUSIC-ARRANGEMENT-001 | なし | enhancement |
| MIG-MUSIC-STRUCTURE-LISTEN-001 | Structure-aware ArrangementPlan ROMを人がSameBoyで試聴する | work | Human | 1 | MIG-MUSIC-ARRANGEMENT-001 | なし | enhancement |
| MIG-MUSIC-FULLSONG-E2E-001 | full-song JSONからUGE・ASM・ROMまでを機械検証する | work | Codex | 1 | MIG-MUSIC-ARRANGEMENT-001 | なし | enhancement |
| MIG-MUSIC-FULLSONG-LISTEN-001 | full-song ROMを人がSameBoyで試聴する | work | Human | 1 | MIG-MUSIC-ARRANGEMENT-001 | MIG-MUSIC-FULLSONG-E2E-001 | enhancement |
| MIG-MUSIC-ROM-LAYOUT-001 | full-song ROMのsong data配置を解決する | parent | none（親Issue） | 1 | MIG-MUSIC-ARRANGEMENT-001 | MIG-MUSIC-FULLSONG-E2E-001 | enhancement |
| MIG-MUSIC-ROM-LAYOUT-CODEX-001 | full-song song dataの配置を実装・機械検証する | work | Codex | 3 | MIG-MUSIC-ROM-LAYOUT-001 | なし | enhancement |
| MIG-MUSIC-ROM-LAYOUT-LISTEN-001 | full-song layout ROMを人がSameBoyで試聴する | work | Human | 1 | MIG-MUSIC-ROM-LAYOUT-001 | MIG-MUSIC-ROM-LAYOUT-CODEX-001 | enhancement |
| MIG-MUSIC-TEMPO-RETEST-001 | tempo修正版抜粋ROMを人が再試聴する | work | Human | 2 | MIG-MUSIC-ARRANGEMENT-001 | なし | enhancement |
| MIG-MUSIC-16SEC-LISTEN-001 | 承認済み16秒Maple Leaf Rag単旋律ROMを人が試聴する | work | Human | 2 | MIG-MUSIC-RESEARCH-001 | なし | enhancement |
| MIG-SFX-001 | 初版ゲーム効果音のJSON資産を作成する | work | Codex | 9 | MIG-SOUND-001 | なし | enhancement |
| MIG-SOUND-RUNTIME-001 | BGM/SFXのゲーム内再生を完了する | parent | none（親Issue） | 1 | MIG-SOUND-001 | なし | enhancement |
| MIG-SOUND-RUNTIME-BGM-001 | タイトル・プレイ・クリア時のBGMを再生する | work | Codex | 4 | MIG-SOUND-RUNTIME-001 | なし | enhancement |
| MIG-SOUND-RUNTIME-SFX-001 | ゲーム操作イベントへ決定/キャンセル/マス/SFXを接続する | work | Codex | 8 | MIG-SOUND-RUNTIME-001 | MIG-SFX-001 | enhancement |
| MIG-RELEASE-001 | ゲームの最終検証・公開準備を完了する | parent | none（親Issue） | 1 | なし | なし | enhancement |
| MIG-RELEASE-TEST-001 | ゲーム本体の最終テスト範囲を確定して実施する | work | Codex（範囲要判断） | 1 | MIG-RELEASE-001 | なし | question |
| MIG-RELEASE-FLASHCART-001 | 実機検証用フラッシュカートの有無と方針を判断する | work | Human | 1 | MIG-RELEASE-001 | なし | question |
| MIG-RELEASE-README-001 | README最終版をゲーム全体の受入後に整備する | work | Codex | 2 | MIG-RELEASE-001 | なし | documentation |
| MIG-PHASE-ALIGN-001 | main/workの変更を保全して作業基準ブランチを整える | 後続Sub-issue | Codex + user review | 0 | Issue #1 (proposed) | なし | documentation |
| MIG-PHASE-REGISTER-001 | 承認済み移行計画からIssueを登録して全件照合する | 後続Sub-issue | Codex + user review | 0 | Issue #1 (proposed) | MIG-PHASE-ALIGN-001 | enhancement |
| MIG-PHASE-CUTOVER-001 | GitHub Issues正本への切替とWBS履歴化を実施する | 後続Sub-issue | Codex + user approval | 0 | Issue #1 (proposed) | MIG-PHASE-REGISTER-001 | documentation |
| MIG-PHASE-ACCEPT-001 | 移行結果の最終検証・ユーザー受入を完了する | 後続Sub-issue | Codex + Human user acceptance | 0 | Issue #1 (proposed) | MIG-PHASE-CUTOVER-001 | enhancement |

### 集計の読み方

- WBS対応は131の一意ID。うち642 complete IDは履歴保存だけで、候補Issueへ変換しない。
- 37件のWBS候補Issue間で親を持つchild nodeは32件、正式Sub-issue edge案も32本。残る5 rootは通常の作業Issue。
- 4 WBS task（01608–01610、01612）はCodex支援とHuman実作業/確認へ分割するため両方のIssueに対応する。primary CSVはID一行を維持し、仮IDを複数列挙する。
- WBS task checklist relationshipは114件（unique task 110 + 4 split work items）。WBS group 21件は親Issue独自条件またはgroup acceptance checklistで保持する。
- Candidate parent / child relationships are proposals. WBS `parent` and `depends_on` are carried separately below; completed `depends_on` targets remain history references.
- #4との部分重複候補は01660/01664のみ。既存Issue #4に既に含まれると確定したWBS IDは0。Web-specific test/doc scope must not drop the residual game test/README scope.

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

初版title/game/clearのhUGETracker曲、3曲の整合性、人の統合/試聴に加え、WBS階層にある自動編曲研究を追跡する。

### 作業範囲

BGM作成・機械支援・一貫性レビュー・本体統合・最終聴取を子issueにし、WBS-001-01441の目的/集約条件を保持する。

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01441-ACCEPTANCE` — `WBS-001-01441`: BGM制作。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

**Sub-issue候補チェックリスト**

- [ ] `MIG-BGM-CODEX-SUPPORT-001` — 人が作る初版BGMの機械的な追跡・ビルド確認を整える
- [ ] `MIG-BGM-HUMAN-CREATE-001` — 初版3曲をhUGETrackerで作曲・確定する
- [ ] `MIG-BGM-HUMAN-REVIEW-001` — 初版3曲の音色・音量・チャンネル構成を人が比較する
- [ ] `MIG-BGM-CODEX-INTEGRATE-001` — 確定した初版BGMをゲーム本体へ組み込む
- [ ] `MIG-BGM-HUMAN-LISTEN-001` — ゲームへ組み込んだ初版BGMをSameBoyで最終確認する
- [ ] `MIG-MUSIC-RESEARCH-001` — PD曲のGame Boy自動編曲方式を段階的に検証する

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

3曲の `.uge` 正本が追跡され、仕様に沿うexport/buildとHuman品質確認が記録され、子Issueの結果を含むBGM受入を行う。

### 自動検証条件

asset path / export / `make` の検証結果と子issue状況。

### Human確認条件

SameBoyの音楽品質・一貫性はHuman承認必須。

### 必要な証跡

3曲のasset SHA、export/build情報、ROM SHA、Human試聴記録。

### 未確定事項

WBS groupの集約には01684の研究も含むため、親Issueの完了に必要な範囲をユーザーがレビューする。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-BGM-CODEX-SUPPORT-001` — 人が作る初版BGMの機械的な追跡・ビルド確認を整える

**仮ID:** `MIG-BGM-CODEX-SUPPORT-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01608`, `WBS-001-01609`, `WBS-001-01610`<br>
**親Issue候補:** MIG-BGM-001<br>
**依存Issue候補:** MIG-BGM-HUMAN-CREATE-001<br>
**分割・統合理由:** 01608〜01610はWBS actor=codexだが本文の作業主体は人。入力資産作成と機械支援を分離する提案。

### 目的・背景

HumanがhUGETrackerで作る3つの正本 `.uge` に対して、Codexはファイル追跡、export/build接続、機械的整合の確認を行う。作曲・音楽的修正を代行しない。

### 作業範囲

各3曲の正本の存在・Git追跡、指定名、既存export手順/Makefileとの接続、ビルド可能性を確認する。

**作業チェックリスト**

- [ ] `CODEX-SUPPORT-WBS-001-01608` — `WBS-001-01608` 初版用タイトルBGMのhUGETracker正本データ `assets/bgm_title.uge` を人が作成・確定する
- [ ] `CODEX-SUPPORT-WBS-001-01609` — `WBS-001-01609` 初版用プレイ中BGMのhUGETracker正本データ `assets/bgm_game.uge` を人が作成・確定する
- [ ] `CODEX-SUPPORT-WBS-001-01610` — `WBS-001-01610` 初版用クリアBGMのhUGETracker正本データ `assets/bgm_clear.uge` を人が作成・確定する

### 対象外

曲作り、音色/音量判断、HumanのSameBoy試聴。

### 参照仕様

- `docs/graphics-spec.md`
- `docs/sound-spec.md`
- `docs/json-format.md`

### 関連実装・テスト

- `Makefile`
- `docs/sound-spec.md`
- `docs/json-format.md`
- `assets/ (BGM `.uge` が未登録)`

### 成果物

WBS front matterのoutputsは未登録。Issueの作業チェックリストと受入条件に対応した変更/判断結果および必要な検証記録を保存する。具体的な出力パスを推測せず、成果物の保存先が必要な作業は実施時に合意して記録する。

### 受入条件

3つの正本が仕様の所定pathにあり、export後のROM buildに入り、追跡可能なcommitと検証ログがある。

### 自動検証条件

`make` と存在する validation/test を実行。現状Makefileは `obj/bgm_*.asm` を使うが `.uge` を自動exportするruleは見当たらないため手順を記録する。

### Human確認条件

UGe作成/聴取はHuman issueで実施。

### 必要な証跡

asset/ROM SHA、export方法、make/test output。

### 未確定事項

hUGETracker GUI操作の自動化/使用可能版、export ASMの保管/再生成条件を実施時に確定する。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-BGM-HUMAN-CREATE-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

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

3つの正本ファイルと人の確定結果が存在し、各ファイル名/用途が追跡できる。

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
**依存Issue候補:** MIG-BGM-HUMAN-CREATE-001<br>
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

Humanが比較確認を記録し、問題の有無と次アクションを判断する。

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

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-BGM-HUMAN-CREATE-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-BGM-CODEX-INTEGRATE-001` — 確定した初版BGMをゲーム本体へ組み込む

**仮ID:** `MIG-BGM-CODEX-INTEGRATE-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Codex; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01612`<br>
**親Issue候補:** MIG-BGM-001<br>
**依存Issue候補:** MIG-BGM-CODEX-SUPPORT-001, MIG-BGM-HUMAN-CREATE-001<br>
**分割・統合理由:** WBS-001-01612をCodex実装とHumanの実音確認へ分割。

### 目的・背景

人が確定した3曲を仕様のexport/ROM build手順で本体へ接続する。

### 作業範囲

各曲の出力をゲーム状態へ対応させ、タイトル/プレイ中/クリアで起動するためのコード/資産リンクを実装する。

**作業チェックリスト**

- [ ] `CODEX-INTEGRATE-WBS-001-01612` — `WBS-001-01612` 初版BGM3曲をゲームへ組み込み、SameBoyで最終確認する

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

3曲の対応するゲーム状態で正しいBGMが開始し、build/testが成功する。

### 自動検証条件

ROM build、サウンド関連tests、状態ごとの開始イベント確認。

### Human確認条件

SameBoy音声の品質受入はHuman listen issue。

### 必要な証跡

変更SHA、build/test logs、ROM SHA、曲/状態対応表。

### 未確定事項

WBS-01612の広い本文は「組み込みとSameBoy確認」。実装と聴取を分ける提案。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-BGM-CODEX-SUPPORT-001` を先行作業として提案。
- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-BGM-HUMAN-CREATE-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-BGM-HUMAN-LISTEN-001` — ゲームへ組み込んだ初版BGMをSameBoyで最終確認する

**仮ID:** `MIG-BGM-HUMAN-LISTEN-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** Human; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01612`<br>
**親Issue候補:** MIG-BGM-001<br>
**依存Issue候補:** MIG-BGM-CODEX-INTEGRATE-001<br>
**分割・統合理由:** 一つのWBSにCodex integrationとHuman listeningが混在するため分割。

### 目的・背景

本体ROMでtitle/game/clearの各BGMが意図した状態で鳴ることと聴感を本人が確認する。

### 作業範囲

3状態を実際に操作して再生し、再生開始/遷移/終了に問題がないか記録する。

**作業チェックリスト**

- [ ] `HUMAN-LISTEN-WBS-001-01612` — `WBS-001-01612` 初版BGM3曲をゲームへ組み込み、SameBoyで最終確認する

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

Human本人のSameBoy確認結果が報告される。

### 自動検証条件

Codex buildと関連testsが成功し、ROM SHAが固定されていることを確認する。

### Human確認条件

SameBoyでゲームを操作し、3曲と切替を試聴する。

### 必要な証跡

実施者・SameBoy version・ROM SHA・操作手順・曲別結果。

### 未確定事項

WBSのactor humanを維持しつつCodex部分を新issueとして提案。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-BGM-CODEX-INTEGRATE-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## `MIG-MUSIC-RESEARCH-001` — PD曲のGame Boy自動編曲方式を段階的に検証する

**仮ID:** `MIG-MUSIC-RESEARCH-001`<br>
**Issue種類:** 親Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `enhancement`（既存ラベル）<br>
**担当区分案:** none（親Issue）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01684`<br>
**親Issue候補:** MIG-BGM-001<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

パブリックドメイン曲を入力としてGame Boy BGMへ自動編曲する方式を、既存の完了済み研究から続けて検証する。これはproduction BGM完成を目的としない。

### 作業範囲

`docs/generated-pd-*`等の既存成果を履歴保持し、未完了の説明可能Plan・full-song・tempo・16秒単旋律作業を子issueとして進める。

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01684-ACCEPTANCE` — `WBS-001-01684`: パブリックドメイン曲を入力としてGame Boy向けBGMへ自動編曲する方式を、要件整理、入力・権利確認、4ch編曲設計、prototype、end-to-end生成、Human試聴、実用性評価まで段階的に検証する。Humanが選択した方式を具体化するgroupであり、production版BGM完成や新方式の先行決定は目的としない。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

**Sub-issue候補チェックリスト**

- [ ] `MIG-MUSIC-ARRANGEMENT-001` — NormalizedScoreからArrangementPlanを説明可能に検証する
- [ ] `MIG-MUSIC-16SEC-LISTEN-001` — 承認済み16秒Maple Leaf Rag単旋律ROMを人が試聴する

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

各未完了研究項目の目的と機械/Human結果が保存され、結果が採用済み仕様と混同されない。

### 自動検証条件

各子issueのtests / pipeline resultsを再取得。

### Human確認条件

Human listen項目は実際の本人のSameBoy結果が必要。

### 必要な証跡

各研究doc、コード/ROM SHA、比較ログ、Human評価の実施者と結果。

### 未確定事項

group本文に明記のとおりproduction版BGM完成や新方式の先行決定は目的外。front-matter parentを採用する。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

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
**依存Issue候補:** なし<br>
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

- `WBS-001-01757` → `WBS-001-01756`: 承認済み基準SHA時点で完了済み。履歴参照として保持し、GitHub blocked-byは作らない。
- `WBS-001-01758` → `WBS-001-01757`: 同一Issue内の作業順として保持。self-dependencyは作らない。
- `WBS-001-01759` → `WBS-001-01758`: 同一Issue内の作業順として保持。self-dependencyは作らない。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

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
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

ゲーム状態に応じてBGM開始処理を本体から呼ぶ。

### 作業範囲

BGM start routine、タイトル、通常play、clear/jingleの3 eventを実装/確認する。

**作業チェックリスト**

- [ ] `WBS-001-01643` — `WBS-001-01643` BGM再生開始処理を実装する
- [ ] `WBS-001-01648` — `WBS-001-01648` タイトル画面でタイトルBGMを再生する
- [ ] `WBS-001-01649` — `WBS-001-01649` 通常プレイ中にプレイ中BGMを再生する
- [ ] `WBS-001-01650` — `WBS-001-01650` クリア時にクリアBGMまたはクリアジングルを再生する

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

タイトル/ゲーム/クリア状態で正しい用意済み曲が開始し、終了/再入が仕様に従う。

### 自動検証条件

`src/game.asm`/`src/sound.asm` testsとRGBDS build。sound routine exists, but the callsites around game flow need verification.

### Human確認条件

SameBoyで3状態の再生と切替を確認。

### 必要な証跡

event mapping、ROM SHA、build/tests、Human result。

### 未確定事項

clear時にfull BGMかjingleかの細部はsound specで確認。

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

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

各候補の結果を集約し、親固有のリリース準備状態をレビューする。

**group固有の目的・受入条件**

- [ ] `GROUP-WBS-001-01659-ACCEPTANCE` — `WBS-001-01659`: 検証・公開準備。このgroupの目的/受入条件を親Issue自身の完了判断で確認する。

**Sub-issue候補チェックリスト**

- [ ] `MIG-RELEASE-TEST-001` — ゲーム本体の最終テスト範囲を確定して実施する
- [ ] `MIG-RELEASE-FLASHCART-001` — 実機検証用フラッシュカートの有無と方針を判断する
- [ ] `MIG-RELEASE-README-001` — README最終版をゲーム全体の受入後に整備する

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

ゲーム本体の一般受入・README・実機確認計画を確認し、Release group固有の受入を行う。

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

## `MIG-RELEASE-TEST-001` — ゲーム本体の最終テスト範囲を確定して実施する

**仮ID:** `MIG-RELEASE-TEST-001`<br>
**Issue種類:** 作業Issue案<br>
**移行登録:** 未登録・ユーザー承認待ち<br>
**推奨ラベル:** `question`（既存ラベル）<br>
**担当区分案:** Codex（範囲要判断）; GitHub assigneeはアカウント対応をユーザーが決めるまで空欄。Codex/Human区分とassigneeを同一視しない。<br>
**旧WBS ID:** `WBS-001-01660`<br>
**親Issue候補:** MIG-RELEASE-001<br>
**依存Issue候補:** なし<br>
**分割・統合理由:** 同一の成果物・実行担当・検証受入に属するWBS群を、個別WBS IDを残したissue checklistへまとめる。

### 目的・背景

リリース前に実施するゲーム全体テストを定義し、仕様・対応ゲーム状態ごとに結果を記録する。

### 作業範囲

WBS「テスト」の実行範囲を先に明確化し、ROM build、通常モード、難易度、ゲームオーバー/clear/restart/音声等の該当対象を整理する。

**作業チェックリスト**

- [ ] `WBS-001-01660` — `WBS-001-01660` テスト

### 対象外

Issue #4で指定されたWeb app browser/Pages testsだけで全ゲームテストを完了扱いしない。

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

範囲と方法が合意され、対象ケースの結果が記録され、失敗が追跡される。

### 自動検証条件

`python3 -m unittest discover -s tests`; `make` with RGBDS; test harness may need game-ROM integration coverage.

### Human確認条件

Human手動テストが含まれる場合は本人が実施。

### 必要な証跡

test matrix, logs, build SHA, manual results.

### 未確定事項

WBS title/fieldsに範囲がない。issue #4との重複範囲は確認後に狭める。

### 既存Issueとの関係

Issue #4とはWeb向けテスト/公開説明の範囲だけが部分重複候補。#4の対象だけでゲーム全体のテスト・READMEを完了扱いしない。残存範囲と対応する重複タスクは実施前に確認する。

### 依存関係の解釈

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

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
**依存Issue候補:** なし<br>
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

目的の利用者がsetup/build/run/operation/source-of-truth informationを誤解なく参照し、ユーザーが求めた最終版内容が揃う。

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

WBSに明示された未完了の別Issue依存はなし。frontmatter `parent`は階層情報として別に保持しdependencyにしない。完了済みWBS prerequisiteは履歴リンク、同じIssue内の前後作業はchecklist順にする。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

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

移行Sub-issueの作業結果と、以下に記載する受入/証跡をまとめた監査記録。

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

移行Sub-issueの作業結果と、以下に記載する受入/証跡をまとめた監査記録。

### 受入条件

新規Issue件数と作成番号を再取得し、未完了131 ID/110 task/21 groupを漏れなく対応、完了642 IDsをhistory only保持する。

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

最終登録/照合済みのIssue setを使って、進捗管理の正本をWBSからGitHub Issuesへ一度だけ安全に切り替える。

### 作業範囲

freeze window、WBS hash/ID/state diff、AGENTS/PROJECT workflow update, WBS archive link, generated report/validator/test/CI history handling and docs policy.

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

移行Sub-issueの作業結果と、以下に記載する受入/証跡をまとめた監査記録。

### 受入条件

WBS final snapshot is immutable/history-reachable; mapping fully matches open/closed candidate issues; no dual updating remains; the new source-of-truth directions are accurate.

### 自動検証条件

validate final WBS snapshot and CSV, issue GET/search, CI checks, `git diff --check`, archived link tests.

### Human確認条件

切替そのものにユーザーの明示承認を得る。

### 必要な証跡

before/after SHA, frozen WBS archive commit, updated operation docs, check logs, approval record.

### 未確定事項

切替日/停止期間/Issue states and permissions owner; only after complete migration registration.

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

移行Sub-issueの作業結果と、以下に記載する受入/証跡をまとめた監査記録。

### 受入条件

一致率100%、例外が明示、必要なHuman結果あり、レビュー/承認を保存し、Issue #1をユーザーがClose可能と判断する。

### 自動検証条件

re-run final audit scripts, validation/generator/suite; API re-fetch all created issues.

### Human確認条件

Human実機/GUI/listening and final release assessment must be submitted by reviewer.

### 必要な証跡

audit report, result table, issue API snapshot, test/CI SHA, human acceptance record.

### 未確定事項

final acceptance authority stays with user; Issue #1 is never auto-closed.

### 既存Issueとの関係

2026-12-01の全Issue検索では同一作業は検出されていない。#1–#3は移行管理Issueであり、このゲーム実作業と同一ではない。

### 依存関係の解釈

- 追加の作業順序案（WBSに明記なし、正式登録はユーザー承認待ち）: `MIG-PHASE-CUTOVER-001` を先行作業として提案。
blocked-byのAPI登録は移行実施時に機能・権限を再確認し、承認後だけ行う。
---

## 候補間の親子関係と依存関係の一覧

### WBS parentから提案するSub-issue階層

正式Sub-issue候補は、この表の32 edge。parentとdependencyは別に扱う。
- `MIG-PUZZLE-001` ← children: `MIG-PUZZLE-MODE-SPEC-001`, `MIG-PUZZLE-DATA-SPEC-001`, `MIG-PUZZLE-GEN-001`, `MIG-PUZZLE-CONTENT-001`, `MIG-PUZZLE-RUNTIME-001`, `MIG-PUZZLE-VERIFY-001`
- `MIG-PUZZLE-VERIFY-001` ← children: `MIG-PUZZLE-VERIFY-CODEX-001`, `MIG-PUZZLE-VERIFY-HUMAN-001`
- `MIG-SOUND-001` ← children: `MIG-BGM-001`, `MIG-SFX-001`, `MIG-SOUND-RUNTIME-001`
- `MIG-BGM-001` ← children: `MIG-BGM-CODEX-SUPPORT-001`, `MIG-BGM-HUMAN-CREATE-001`, `MIG-BGM-HUMAN-REVIEW-001`, `MIG-BGM-CODEX-INTEGRATE-001`, `MIG-BGM-HUMAN-LISTEN-001`, `MIG-MUSIC-RESEARCH-001`
- `MIG-MUSIC-RESEARCH-001` ← children: `MIG-MUSIC-ARRANGEMENT-001`, `MIG-MUSIC-16SEC-LISTEN-001`
- `MIG-MUSIC-ARRANGEMENT-001` ← children: `MIG-MUSIC-ARRANGEMENT-LISTEN-001`, `MIG-MUSIC-STRUCTURE-LISTEN-001`, `MIG-MUSIC-FULLSONG-E2E-001`, `MIG-MUSIC-FULLSONG-LISTEN-001`, `MIG-MUSIC-ROM-LAYOUT-001`, `MIG-MUSIC-TEMPO-RETEST-001`
- `MIG-MUSIC-ROM-LAYOUT-001` ← children: `MIG-MUSIC-ROM-LAYOUT-CODEX-001`, `MIG-MUSIC-ROM-LAYOUT-LISTEN-001`
- `MIG-SOUND-RUNTIME-001` ← children: `MIG-SOUND-RUNTIME-BGM-001`, `MIG-SOUND-RUNTIME-SFX-001`
- `MIG-RELEASE-001` ← children: `MIG-RELEASE-TEST-001`, `MIG-RELEASE-FLASHCART-001`, `MIG-RELEASE-README-001`

### 明示WBS `depends_on` の移行判断

| WBS relation | Candidate target | Proposed representation |
|---|---|---|
| `WBS-001-01734` → `WBS-001-01733` | `MIG-MUSIC-ARRANGEMENT-001` → `履歴` | 完了済みWBSのhistory link。GitHub blocked-byなし。 |
| `WBS-001-01740` → `WBS-001-01739` | `MIG-MUSIC-ARRANGEMENT-LISTEN-001` → `履歴` | 完了済みWBSのhistory link。GitHub blocked-byなし。 |
| `WBS-001-01746` → `WBS-001-01745` | `MIG-MUSIC-STRUCTURE-LISTEN-001` → `履歴` | 完了済みWBSのhistory link。GitHub blocked-byなし。 |
| `WBS-001-01752` → `WBS-001-01751` | `MIG-MUSIC-FULLSONG-E2E-001` → `履歴` | 完了済みWBSのhistory link。GitHub blocked-byなし。 |
| `WBS-001-01753` → `WBS-001-01752` | `MIG-MUSIC-FULLSONG-LISTEN-001` → `MIG-MUSIC-FULLSONG-E2E-001` | 異なる未完了Issueへのformal blocked-by候補。 |
| `WBS-001-01754` → `WBS-001-01752` | `MIG-MUSIC-ROM-LAYOUT-001` → `MIG-MUSIC-FULLSONG-E2E-001` | 異なる未完了Issueへのformal blocked-by候補。 |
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
- `MIG-MUSIC-FULLSONG-LISTEN-001`と`MIG-MUSIC-ROM-LAYOUT-001`は明示WBS dependencyに基づくblocked-by候補。ROM layout codex issue内の01757→01758→01759は同一issue checklist順。Human 01760はCodex layout後。

## 後続Sub-issue案（Issue #1配下）

| 仮ID | タイトル | 目的/受入条件 | 依存 |
|---|---|---|---|
| `MIG-PHASE-ALIGN-001` | main/workの変更を保全して作業基準ブランチを整える | 承認された方針に沿ってmain固有2コミットとwork固有8コミットを失わず、統合候補を再現可能に検証する。 Acceptance: 両branchのunique commitが到達可能で、最新WBS 773件を保持し、main既存migration recordを歴史として残し、統合した場合のテスト/validator結果が記録される。 | ユーザー承認 |
| `MIG-PHASE-REGISTER-001` | 承認済み移行計画からIssueを登録して全件照合する | 本格移行承認後、安定仮IDを使い未完了WBS候補をissue/register/reconcileし、必要なSub-issueとdependencyを構成する。 Acceptance: 新規Issue件数と作成番号を再取得し、未完了131 ID/110 task/21 groupを漏れなく対応、完了642 IDsをhistory only保持する。 | MIG-PHASE-ALIGN-001 |
| `MIG-PHASE-CUTOVER-001` | GitHub Issues正本への切替とWBS履歴化を実施する | 最終登録/照合済みのIssue setを使って、進捗管理の正本をWBSからGitHub Issuesへ一度だけ安全に切り替える。 Acceptance: WBS final snapshot is immutable/history-reachable; mapping fully matches open/closed candidate issues; no dual updating remains; the new source-of-truth directions are accurate. | MIG-PHASE-REGISTER-001 |
| `MIG-PHASE-ACCEPT-001` | 移行結果の最終検証・ユーザー受入を完了する | 登録と切替後にGitHubから実体を全件取得し、Mapping, hierarchy, dependencies, human evidence, user approvalを確認する。 Acceptance: 一致率100%、例外が明示、必要なHuman結果あり、レビュー/承認を保存し、Issue #1をユーザーがClose可能と判断する。 | MIG-PHASE-CUTOVER-001 |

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

1. Issue #3 design review, including this candidate document and mapping CSV.
2. User approves candidate count, content, human role splits, existing #4 overlap, dependencies, and work/main policy.
3. Create four migration-operation Sub-issues under #1; record their official numbers and order.
4. If approved, preserve main/work branches with backup refs and a non-destructive worktree. Integrate main history into work only by a normal merge on an integration branch; resolve migration-doc add/add by retaining main version in history and current work report as current, without losing any unique commits. Validate the 5 old-main errors are corrected by the work validator on the integrated tree.
5. Re-read WBS at the final target SHA. No WBS diff from approved `051282e` to current `fc1919f`; if state/ID/actor/parent/dependency/criteria changes at migration time, stop, recalculate, and request approval for new baseline/impact.
6. Freeze WBS changes for an agreed short window. Store final SHA/ID list; inspect ID/status/type/actor and candidate vs issue mapping diff.
7. Search exact `MIG-...` IDs in all Open/Closed issues before each POST. Create the parent/work issues sequentially only after approval. Put stable MIG ID, old WBS IDs, user-facing issue body, and history references in each issue.
8. Immediately append each response number to a staging migration ledger/CSV and re-fetch the created issue. After timeout, search/re-fetch by stable MIG ID before retrying POST. Never blind-retry a create.
9. GET subissue list before POST; add only if missing and if existing parent is correct. Verify each `parent_issue_url`. Add dependency with official endpoint only after GET check; no self/cycle. If write capability is not available at execution, retain relationship in body and stop for permission/user decision.
10. Update CSV issue numbers from re-fetched GitHub state; re-sync created issue body hashes, labels, parent/dependency and Open/Closed status.
11. Compare 773 unique base WBS IDs: 642 complete → history only, 131 incomplete → candidate issue/checklist, including 110 tasks/21 groups and split mapping; reconcile #4 exact web-specific overlap separately.
12. User reviews resulting issues, group acceptance, human steps, issue states/links. Do not cut over progress source before explicit acceptance.
13. In a separate cutover window, freeze and hash WBS; compare to approved baseline; only after successful full reconciliation update AGENTS/PROJECT and archive WBS by normal commit. Keep docs specifications as source of truth. Do not dual update WBS/Issues during the window.
14. Run final API, graph, WBS archive/hash, CI/tests, links, human evidence checks. User accepts. Close #1 only with explicit user approval.

### Partial success, retry and recovery

- Stable MIG ID + WBS IDs are duplicate keys. Before each creation, search all states and inspect exact stable ID/body; a title match alone is not sufficient.
- Record create operation response immediately in a durable ledger/CSV. Store final target issue number and server URL, current state, parent and dependencies. Commit ledger checkpoints per batch if approved.
- If create POST response is lost, do GET/search on all issue pages and exact MIG ID; do not re-send until absence is confirmed. Respect rate limit/Retry-After and back off. Separate HTTP network/proxy failure, 401/403 permission, validation 422, and rate-limit errors.
- For successful issue create but failed CSV update: reconstruct the CSV from exact MIG ID and API GET; preserve the issue number, do not recreate. For CSV update but failed subissue/dependency: GET relationship, add idempotently only when absent.
- Before cutover: pause and preserve all created open issues and mappings; post an audit comment that migration batch is paused. Correct issue body/update in place. Detach a demonstrably wrong relation only after review, preserving audit. Do not delete/close automatically.
- If cutover validation fails before switch, keep WBS as authoritative and postpone switch. If a post-cutover blocking defect appears, stop issue updates, restore the immutable archived WBS snapshot as a temporary source by a normal forward commit, record why, and require user approval before restarting; do not force-push or keep two authoritative trackers.

## 正本切替条件とWBS履歴

Until explicit user acceptance, `wbs/tasks/*.md` remains progress source. After migration, GitHub Issues only becomes progress source; `docs/*.md` remains specification source. Proposed history treatment: keep `wbs/tasks/` unchanged in an archival path/commit or preserve the exact source tree and SHA; keep WBS IDs as searchable references in every issue; retain `wbs/schema.md`, `reports/wbs.md`, tools/tests/CI until final switch verification and a separate user-approved cleanup/change. Disable dual updates at an announced freeze point, store final WBS snapshot hash/SHA, compare full ID/status/actor/parent/dependency/data before switch, and record switch approval. No deletion or tool/CI retirement in Issue #3.

## Branch alignment recommendation

- Current progress/migration source stays `work` because it has approved WBS and latest sound/validator/doc artifacts. Keep `main` as existing public/default/release ref until user approves a separate integration/release decision.
- Record existing refs: common ancestor `fdad97ff2d0710b79b627a47fcbda1c883ada27a`, main unique commits `e43f291...`, `2a5fbcbc...` (2), work unique commits 8 including validator fixes, current Issue #2 docs, music and WBS additions. Do not replace work with main.
- When aligned, make backup refs, merge main into a temporary integration branch based on current work with ordinary merge, retain both commit sets and work-only WBS/music/assets/tests/workflow. Resolve docs with current work report + explicit provenance of main historic document, not by overwrite.
- Compare commit reachability/changed files, re-run work validator/generator/full tests; confirm the five old-main reference errors are no longer present. Only after accepted validation push a normal fast-forward on work; switch main/default or Pages settings only via separate approval and PR/merge plan.
- If merge cannot cleanly preserve both versions, stop without deleting branches; save merge tree in a review branch and resolve through a user-approved patch. Restore from refs using new commits, never rebase/reset/force-push.

## GitHub functionality / permission recheck

- Repository issue search returned only #1–#4 (Open #1/#3/#4; Closed #2). #3 is Open. #2 is Closed. All current states fetched from GitHub, not inferred from the CSV.
- Current repository label GET returned nine stock labels: `bug`, `documentation`, `duplicate`, `enhancement`, `good first issue`, `help wanted`, `invalid`, `question`, `wontfix`. Candidate labels use only existing `enhancement`, `documentation`, or `question`; label creation/assignment was not exercised because no issue was being created.
- GitHub connector exposes issue create/update/comment, search/status fetch and label add tools; actual creation/update/label write is deliberately not exercised in design phase. Comments are the only new write planned for this task.
- Official REST Sub-issues GET shows #2 Closed and #3 Open under #1; both have parent URL #1. #3 association was already created with official REST POST in this task context and was re-read. Repository GitHub App metadata reports `issues: write`; comment posting will also validate current comment-write path.
- Official REST dependency GET for #3 `blocked_by` and `blocking` returned empty arrays. Official GitHub docs describe GET/POST dependency endpoints and label, issue, and sub-issue endpoints. No dependency write was tested because no meaningful issue relationship should be created just to test permissions.
- GitHub REST read endpoints used in this task succeeded. If an actual write later returns 403, distinguish permission from network/transport failure; do not claim dependency creation capability based on GET.

## Verification evidence

- Latest refs fetched: `main=2a5fbcbc396c38c3ced8983751dd93b4f8583897`, `work=fc1919f850d3f933d314ee880a3d0de0441e2fe6`; local Issue3 worktree HEAD/`origin/work` both `fc1919f...`.
- Approved WBS basis: work `051282e0a28a69c07f7295579cbee37959c73506`. `git diff 051282e..fc1919f -- wbs/tasks reports/wbs.md` is empty. Therefore no new baseline SHA request is needed; do final WBS re-scan at execution time.
- Work base: 773 unique items; complete 642, incomplete 131, group 128/task 645, incomplete group/task 21/110; incomplete Codex/Human tasks 100/10. Main `2a5fb...`: 769, complete 640/incomplete 129, group127/task642, incomplete group/task20/109, Codex/Human task100/9.
- Incomplete WBS: 21 group and 110 task; current incomplete task fields have generic completion condition 110/110, no registered evidence 110/110, and `evidence_required=true` with no registered evidence 110/110. Work issue2 historical all-task counts: 517 generic completion, 514 evidence unregistered, 100 evidence_required true+unregistered.
- WBS `actor_review_required` key is absent in all 773 items (0 present, 0 true); `blocked_by` and `source_wbs` arrays empty in all items. Do not read absence as `false`/a current dependency.
- Existing work tree shows partial implementation risk: first-mine call passes cursor index but excludes only that cell; fixed puzzle implementation is not in `src/`; sound manager/BGM/SFX low-level routines and cursor SFX exist, while production cue wiring and specified outputs still need verification. Several supporting music pipeline tools/tests exist for work already underway. WBS status not changed.
- Issue #4 is `[Web]` and requires fixed ROM browser load, PC/iPhone controls, Pages deployment, web-specific auto tests and web publication docs. WBS 01660 is generic and 01664 is final README; only the web-specific subset may overlap. Both remain separately tracked pending exact scope; Issue #4 was not changed.
- Related Issue #2 final acceptance is [issuecomment-7311018009](https://github.com/ak-sekine/pocket-sweeper/issues/2#issuecomment-7311018009): #2 completed/closed, work baseline `051282e...` approved; old 769 condition adjusted. Historic contrary status lines in the Issue2 report refer to the time of its initial task.

## Issue #3完了条件との対応

1. **移行対象件数、Issue粒度/階層、順序、正本切替条件、運用、検証、中断方法**: 本計画書と候補本文に設計案を記載。各候補はユーザー判断待ちを明記。
2. **全WBS ID・分割/統合の追跡**: primary CSVは773 ID一意行。完了642を履歴保持し、未完了131 IDを候補へ、4 task splitsを複数仮IDとcheckbox識別子で追跡。
3. **GitHub Sub-issue/依存登録の可否と権限・操作手段**: #3の#1親登録をGETで確認。Sub-issue API read/write contextとdependency GET endpointsを記載。Actual dependency POST/issue candidate writesは未実施で、その制約も記載。
4. **大量登録前のレビュー可能性**: all 37 WBS candidates/4 phase candidates have body drafts; no bulk issue was registered. User review/approval is pending.
5. **計画/CSV・issue links, duplicate, validation**: mapping verifier report and issue search show no duplicate candidate IDs or fictitious new issue numbers. Existing #4 partial overlap is open decision.
6. **git diff --check**: run before publication.
7. **Issue #1 Open and parent relation re-fetch**: #1 Open, #3 parent relation present under #1 GET and #3 is Open.

### Users review/approval before migration

- Approve 37 WBS issue candidates plus four migration phase Sub-issues (41 future issue drafts); 32 formal child edges under 9 parent candidates; exact milestone/labels.
- Approve actor proposal for WBS-001-01608–01611 and split of 01612; decide if codex support is needed for 01608–10.
- Confirm #4 partial overlap boundary for 01660/01664; no WBS ID is considered fully fulfilled by #4.
- Confirm fixed puzzle product decisions and generic test/README acceptance scope; do not invent these.
- Approve the future work/main branch alignment sequence and whether/when to merge `main` into `work`.
- Approve formal WBS-derived Sub-issue relationship and proposed additional stage dependencies after reviewing that they do not make optional research block production unexpectedly.
- Approve the registration process, final baseline-change stop rule, freeze window, and later cutover before any bulk issue creation.

### Current status correction (preserved Issue #2 historic report)

The Issue #2 report text below/above preserves its time-of-investigation notes. Current GitHub state as at this Issue #3 design is: Issue #2 is **Closed**; its fixed-count condition was updated to the approved `work` baseline (773 IDs); and work SHA `051282e0a28a69c07f7295579cbee37959c73506` is the approved migration baseline. Lines saying #2 was Open, the old fixed count was unresolved, or work was only a candidate are historical notes, not current state. The final acceptance comment is linked above.

## User review decision requested

This design reaches the review stage only. The recommended scope is 37 WBS-backed candidate issues (32 child issue nodes under 9 group parent candidates plus 5 root issues) and 4 additional migration process issue drafts, not 131 issues. The 131 unfinished WBS IDs map to 114 task checklist work entries plus 21 group acceptance records; the 642 complete WBS IDs remain searchable historical records. The four split task IDs create 4 extra checklist entries and remain one row each in the primary mapping CSV. No new candidate issue was created and WBS/project implementation/specification were not changed.

## 追加の作業順序案（WBS depends_onに明記されていない関係）

以下の関係は候補Issue案から導いた作業順序です。WBS正本には依存として記録されていません。正式な GitHub blocked-by 登録はユーザー承認後に限ります。

| 先行Issue案 | 後続Issue案 | 根拠 |
|---|---|---|
| `MIG-BGM-CODEX-INTEGRATE-001` | `MIG-BGM-HUMAN-LISTEN-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-BGM-CODEX-SUPPORT-001` | `MIG-BGM-CODEX-INTEGRATE-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-BGM-HUMAN-CREATE-001` | `MIG-BGM-CODEX-INTEGRATE-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-BGM-HUMAN-CREATE-001` | `MIG-BGM-CODEX-SUPPORT-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-BGM-HUMAN-CREATE-001` | `MIG-BGM-HUMAN-REVIEW-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-PHASE-ALIGN-001` | `MIG-PHASE-REGISTER-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-PHASE-CUTOVER-001` | `MIG-PHASE-ACCEPT-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-PHASE-REGISTER-001` | `MIG-PHASE-CUTOVER-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-PUZZLE-CONTENT-001` | `MIG-PUZZLE-RUNTIME-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-PUZZLE-DATA-SPEC-001` | `MIG-PUZZLE-CONTENT-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-PUZZLE-DATA-SPEC-001` | `MIG-PUZZLE-GEN-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-PUZZLE-DATA-SPEC-001` | `MIG-PUZZLE-RUNTIME-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-PUZZLE-GEN-001` | `MIG-PUZZLE-CONTENT-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-PUZZLE-GEN-001` | `MIG-PUZZLE-RUNTIME-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-PUZZLE-MODE-SPEC-001` | `MIG-PUZZLE-DATA-SPEC-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-PUZZLE-MODE-SPEC-001` | `MIG-PUZZLE-RUNTIME-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-PUZZLE-RUNTIME-001` | `MIG-PUZZLE-VERIFY-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-PUZZLE-RUNTIME-001` | `MIG-PUZZLE-VERIFY-CODEX-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-PUZZLE-VERIFY-CODEX-001` | `MIG-PUZZLE-VERIFY-HUMAN-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
| `MIG-SFX-001` | `MIG-SOUND-RUNTIME-SFX-001` | 候補本文で成果物/仕様の先行順として提案。WBS外の案。 |
