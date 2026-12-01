# WBS定義

Pocket SweeperのWBSは、1項目1Markdownファイルを正本とする。IDは `WBS-001-NNNNN`、ファイル名はIDと完全一致させ、親子は `parent`、依存は `depends_on` に完全IDで記録する。プロジェクト番号は文字列 `001` とし、一度使用した番号は別プロジェクトへ再利用しない。

`type` は `group` / `task`、`status` は `complete` / `incomplete`、`actor` は `codex` / `human` / `none` のみとする。groupのactorはnone、実行対象taskはcodexまたはhumanとする。人とCodexの作業は別項目へ分け、確定できない担当は `actor_review_required: true` と移行報告へ記録する。

YAMLの型は、`id/title/type/status/actor/updated` が文字列、`parent` がnullまたは文字列、`depends_on/specs/related_files/outputs/blocked_by/source_wbs` が文字列配列、`evidence_required` が真偽値である。`updated` は `YYYY-MM-DD` 形式とする。`specs` と`related_files` はリポジトリルートからの相対パスで、原則として実在を検証する。`related_files` はファイルまたはディレクトリを指定できる。`*`、`?`、`[`を含む場合はglobとして扱い、一件以上の一致を必須とする。ただしGit管理外かつ任意配置の`local/music-source-candidates/`は、コーパスのルートディレクトリ自体がない環境に限り参照先がない場合も許容する。ルートディレクトリが存在する場合は、同ディレクトリ配下の参照先も通常どおり検証する。

完了済みのWBS-001-01594が記録する3件の候補ROMは、`build/`配下の再生成可能・Git管理外の履歴成果物である。候補ID・seed・ROM SHA-256とHuman SameBoy試聴結果を含む`docs/generated-song-candidates.md`を`specs`で参照している場合に限り、3つの既知ROM pathが存在しなくてもvalidatorは通す。これはこのWBS IDと3つのpathだけの例外である。他のWBS、`specs`、通常の`related_files`参照、未完了状態の同じ項目では存在検証を維持する。

番号はPROJECT.mdの移行時の出現順に1000から連番で採番した。新規項目は既存最大番号の次の空き番号を使い、IDから階層や担当を推測しない。流用元は `source_wbs` に形式だけ正しいIDとして記録し、現行のparent/depends_onには使用しない。

taskは「目的」「作業内容」「入力」「成果物」「完了条件」「完了にしてはいけない条件」「確認結果」「証跡」、groupは「概要」「配下の作業」を必須とする。仕様参照は `specs`、関連対象は `related_files` に記録する。

`type: group` の `status` は配下の子孫WBSの状態を集約する。子孫がすべて `complete` の場合はgroupも `complete` とし、1件でも `incomplete` の子孫が存在する場合は `incomplete` とする。group本文に明示的な追加完了条件がある場合は、その条件も満たす必要がある。

`tools/validate_wbs.py` は不正な構造とgroup status集約の矛盾をエラー、同名・担当確認を警告として出力する。エラー終了は1、警告だけは0である。`tools/generate_wbs_markdown.py` は検証済みWBSを `reports/wbs.md` へ決定的な閲覧用一覧として生成する。生成一覧は直接編集しない。

自己参照と親子・依存関係の循環はエラーであり、循環経路を表示する。`source_wbs` は形式が正しい限り実在不要で、parent/depends_onとは分離する。同一親配下の同名項目は警告、異なる親配下の同名項目は許可する。生成一覧は各WBSを1行のnested listで出力し、statusをcheckbox、parentをindentへ変換する。
