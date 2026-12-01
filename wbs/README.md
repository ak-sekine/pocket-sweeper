# WBS履歴案内（切替候補）

> **状態:** Issue #7 Phase A候補。正式な正本切替は未成立です。成立日時や正式反映SHAはまだありません。Issue #7の切替成立記録が確定するまで、WBSが現行の進捗正本です。

## 役割と履歴化案

WBSは切替前の進捗・担当・受入条件・証跡を記録する履歴です。案では、正式切替時点で以下を現在のpathのまま固定し、通常の進捗更新対象から外します。

- [`tasks/*.md`](tasks/): 773件のWBS IDと各作業本文
- [`schema.md`](schema.md): WBS項目の記述規則
- [`../reports/wbs.md`](../reports/wbs.md): WBS履歴を一覧表示する生成物

ID、本文、状態、担当、証跡を変更しません。ファイルの移動、削除、圧縮もしません。

## Phase Aで確認したWBSスナップショット

- 承認済みWBS基準commit: `051282e0a28a69c07f7295579cbee37959c73506`
- Phase A監査元work SHA: `7de95ecedea15b74c6c58d0dd86f591a75b03b53`
- 775 WBS履歴ファイル（tasks + schema + generated report）の全path/hash一覧: [cutover manifest](../reports/wbs-github-issues-cutover-wbs-manifest.txt)
- 773 task Markdownの `path + NUL + file SHA-256 + newline` manifest: `ba5ed15c79404dc04428ae6a79680aa130b7fcd5636c4b15140474265f3bec24`
- Phase A時点でtask Markdownは承認済み基準と全773件一致。generator後の[`../reports/wbs.md`](../reports/wbs.md)も変化なし。
- 773 ID: complete 642 / incomplete 131、group 128 / task 645。

正式切替時には、反映先branchの実SHAと当時の全ファイルmanifestをIssue #7の成立記録へ追記してください。この候補の値を将来の成立commit SHAや日時として流用しません。

## 旧WBS IDからの参照

[WBS移行対応表](../reports/wbs-github-issues-mapping.csv)は進捗管理表ではなく、旧IDからIssueまたは履歴証跡への移行対応記録です。

- 完了642 IDは旧WBS本文・完了条件・証跡を固定履歴として参照します。完了項目をIssueへ再登録しません。
- 未完了131 IDは対応表の実Issue番号・実URL・checklist識別子から移行先を参照します。未完了task 110 IDは115作業単位へ、group 21 IDは固有受入21件へ追跡します。
- `WBS-001-01608`〜`01610`、`01612`、`01660`は複数Issueへ分割されています。対応表の全移行先を確認してください。
- `WBS-001-01660`と`01664`はIssue #4とWeb固有範囲の部分重複があります。ゲーム全体テストまたはREADMEの完全移行として扱いません。

## Human証跡

既存の試聴・GUI・実機結果は該当する`wbs/tasks/*.md`と[`docs/`](../docs/)の評価記録、およびIssueコメントに保持します。未完了Human作業を新規Human結果なしに完了扱いしません。旧WBS ID、ROM SHA、試聴評価を保ち、必要な証跡は対応するIssueから参照します。

## 登録台帳

[`../reports/wbs-github-issues-migration-ledger.csv`](../reports/wbs-github-issues-migration-ledger.csv)はIssue登録時の操作証跡です。現行のIssue進捗と同期する用途には使いません。

## validator / generator

[`../tools/validate_wbs.py`](../tools/validate_wbs.py)と[`../tools/generate_wbs_markdown.py`](../tools/generate_wbs_markdown.py)は削除せず、履歴監査・整合性・生成一覧の再現性確認に残します。通常のIssue進捗更新ではWBSの更新、一覧再生成、validator実行は不要です。既存test・CIの除外や削除は別の承認事項です。
