# WBS履歴案内

> **適用条件:** Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録されるまでは、WBSが進捗正本でありfreezeを維持します。両方の記録がそろった後は、このページとWBSを固定履歴として参照し、進捗更新しません。実際の成立日時と反映SHAはIssue #7の成立記録を参照します。

## WBSの役割と固定案

WBSは切替前の進捗・担当・受入条件・Human結果・証跡の正本です。切替成立時点で以下を現在のpathに保持し、固定履歴として読み取り参照します。

- [`tasks/*.md`](tasks/): 773件のWBS IDと作業本文
- [`schema.md`](schema.md): WBS項目の記述規則
- [`../reports/wbs.md`](../reports/wbs.md): generatorで作成する一覧

正式切替後はWBS本文・状態・担当・完了条件・証跡を進捗更新しません。IDや証跡を変更せず、物理移動・削除・圧縮もしません。Issue進捗との恒常的な二重更新をしません。

## 承認済みWBS基準とPhase A照合スナップショット

- 承認済みWBS基準commit: `051282e0a28a69c07f7295579cbee37959c73506`
- Issue #6成果・Phase A開始元: `7de95ecedea15b74c6c58d0dd86f591a75b03b53`
- WBS全ファイル一覧・path/hash: [Phase A manifest](../reports/wbs-github-issues-cutover-wbs-manifest.txt)
- task Markdown 773件の`path + NUL + file SHA-256 + newline` manifest SHA-256: `ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`
- 集計: 全773 ID、完了642、未完了131、group 128、task 645、未完了group 21、未完了task 110（Codex 100、Human 10）。
- generator実行後の`reports/wbs.md`はスナップショット時のSHA `b18e814162b176a8dc5368bfa046d5cb8bca2725a42e4c6114eb8747ca734106`と一致しました。

切替成立記録には、切替時にGitHubから取得した実SHAとmanifestを記録します。ここに記載した基準SHAやPhase A照合値を成立日時・運用文書反映commit SHAとして流用しません。

## 旧WBS IDの参照

[移行対応表](../reports/wbs-github-issues-mapping.csv)は進捗表ではなく、旧IDと移行先・登録記録を結ぶ履歴です。

- 完了642 IDはWBS原本の完了状態と記録を履歴として保持し、新規Issue化しません。
- 未完了131 IDは対応表にある実Issue番号、URL、checklist識別子から追跡します。未完了task 110 IDは115作業単位、未完了group 21件は固有受入条件へ対応します。
- 分割移行は`01608`→#27/#28、`01609`→#27/#28、`01610`→#27/#28、`01612`→#30/#31、`01660`→#43/#44です。複数移行先がある場合、全ての範囲を確認してください。
- `WBS-001-01660`と`01664`はIssue #4とのWeb固有範囲の部分重複です。ゲーム全体testまたはREADME全体をWeb Issueへ移行した意味ではありません。

### 既知の履歴要約差: WBS-001-01755

承認済みWBS原本 [`WBS-001-01755`](https://github.com/ak-sekine/pocket-sweeper/blob/051282e0a28a69c07f7295579cbee37959c73506/wbs/tasks/WBS-001-01755.md) は完了済みで、「作業内容」と「入力」の見出しが各2回あります。対応表の単一要約欄にはそれぞれ先頭の記述があり、後半2節はその欄に再現されていません。固定原本のfile SHA-256は `a49a2314ead2d3a67340feda5c2043e68b0eedb9143cd9b15bf702e740789f94`です。

ユーザーは2026-12-02のPhase B1指示で、この履歴要約差を問題ないと受容しました。これは完了済みWBSの要約欄に限る例外であり、全件完全一致を意味しません。WBS原本・対応表は変更せず、完了項目をIssue化しません。未完了131 IDの移行漏れではありません。受容の記録はIssue #7のPhase B1報告コメントに残し、Issue #8の独立監査へ引き継ぎます。

## Human証跡

既存作曲・GUI・エミュレータ聴取・実機確認・判断結果は対応するWBS原本、`docs/`の評価記録、Issueコメントに保持します。移行時の集計は未完了Human作業14単位、Human関係Issue 11件です。本人結果が未提供のHuman作業は未完了です。対象ROM SHAと実施者・環境・結果を原記録に従って参照し、AI判断だけで完了にしません。

## 登録台帳

[登録台帳](../reports/wbs-github-issues-migration-ledger.csv)は登録時の38 Issue・190行の操作証跡です。現在のIssue進捗に同期する用途はありません。

## validatorとgenerator

[`../tools/validate_wbs.py`](../tools/validate_wbs.py)は必要に応じて旧WBSの履歴整合性を検証します。[`../tools/generate_wbs_markdown.py`](../tools/generate_wbs_markdown.py)は既存一覧の再現性確認に使えます。通常のIssue進捗更新ではWBS更新、一覧再生成、validator実行は不要です。既存test・標準test・CIを削除・除外・緩和する場合は依存関係、影響、代替検証を提示し、別途承認を得ます。
