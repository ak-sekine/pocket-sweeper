# main一本化・Web開発版・正式ROM配布の運用方針と切替設計

> **適用条件:** ここに記す運用方針は、Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録された時点から適用します。それまではWBSを進捗正本とし、freezeを維持します。この文書は方針と実施設計を記録するものであり、Web公開や正式ROM配布の実績を表しません。

## 1. 方針と承認履歴

Issue #5の最終受入で承認された当時の運用は「workを通常開発とCodex作業の基準、mainを公開/release用」としていました（[Issue #5最終受入](https://github.com/ak-sekine/pocket-sweeper/issues/5#issuecomment-7318015138)）。Issue #5をreopenせず、その成果・本文・承認記録を歴史として保持します。

2026-12-02のユーザー決定では恒常的な開発基準をmainへ一本化し、Web版を開発版、Game Boy ROMを正式リリース版とします。この新方針はPhase A候補と将来運用設計の更新を許可していますが、正本切替実行、main反映、Pages公開、Release公開を許可するものではありません。新方針は切替成立後から有効にする条件付き規定です。

## 2. main一本化

切替成立後の`main`はGitHub既定branchかつ唯一の恒常的な開発基準、Codex作業の通常基準、実装・仕様・test・開発文書の更新先、自動検証/buildの起点、Web版と正式ROM候補の作成元です。検証成功後、Issue単位の変更を通常commit/pushまたは必要なPR/review経由でmainへ反映します。PR必須等のbranch protection/rulesetがある場合はその規則に従います。

一時branch・隔離worktreeによる調査・実装・検証は許可します。恒常的なwork基準は終了予定ですが、workは今回削除・更新停止しません。mainへのpushは正式ROM releaseの許可ではありません。

### Phase A開始時のbranch関係（履歴）

取得したGitHub実SHAはmain `ada211e852e33d76a3cce5595a66b4bcbe4c304f`、work `7de95ecedea15b74c6c58d0dd86f591a75b03b53`、既存候補 `ed04e63921d896cb6c188a0fba3c6939deded2b4`です。mainはworkの祖先で、mainからworkへは157 commitの差があります。main・work・Phase A候補SHAのすべてが今回候補の祖先であり、今回候補はmain/work双方の履歴を含みます。mainから候補へのfast-forwardは可能な形です。

候補とmain間の既存差分はPhase A移行・運用資料です。ゲーム実装、詳細仕様、test、音楽資産は差分に含まれていません。最終承認前に最新SHA・差分・fast-forward条件を再取得します。

## 3. Web開発版（Issue #4候補）

Web版はゲーム動作・操作確認を行う開発版です。正式ROM配布の代替ではなく、Web版の完成・受入を正式ROM公開の自動的な必須条件にしません。Web版とROM版は同じゲームソース・生成ROMを使い、別のゲームロジックを実装しません。ブラウザ/Pages/エミュレータ固有の問題とゲーム本体の不具合を切り分けます。

GitHub Pagesは現時点で無効で、Issue #4は未実施です。したがって候補資料は公開済みと記載せず、実装と公開を行いません。

Web画面のGB 160×144表示領域の外に、`Development Build`または「開発版」、完全なsource commit SHA、build日時、ROM識別情報を表示する案です。公開artifactにはROMのSHA-256をmanifestまたはsidecar metadataとして含め、Pagesから配布されたROMを再hashできるようにします。Web UIに任意ROM選択・uploadを設けず、固定ROMを自動起動します。

## 4. Issue #4本文の変更案

Issue #4本文には現行の固定ROM、binjgb/Cartouche比較、Pages、iPhone Safariタッチ、PCキーボード、160×144比率、音声、license、ROM生成物をsource Git履歴へ追加しない要件、自動検証とHuman確認を保持します。下記を本文へ加える別対象の候補とし、ライブ本文は更新しません。

- **位置付け:** GitHub PagesのWeb版は開発版・動作確認環境。正式リリースはGame Boy ROM配布。Web受入を正式ROM公開の必須条件としない。
- **ソース共有と切り分け:** WebとROMは同一ゲームソースを使い、ゲームロジックを重複実装しない。ゲーム本体とWeb/ブラウザ/Pages固有の不具合を分けて記録する。
- **公開起点とgate:** 必要な変更を含むmainへのpushを起点とし、必須自動test、RGBDS ROM build、ROM検証、Web固有test、Pages artifact生成のすべてが成功した場合だけdeployする。失敗時は直前の正常公開版を維持する。
- **成果物同一性:** ROMを一度だけbuild・検証し、同じartifactをWeb packageへ渡す。source SHA、ROM SHA-256、artifact digestを検証し、別のbuild成果物で置き換えない。
- **順不同run対策:** main deployを単一concurrency groupで直列化し、古いrunをcancelする。deploy直前に対象SHAとGitHub上の最新main SHAを照合し、対象が古ければdeployをskipする。最新runの結果を確認し、古いrunの後完了で公開を巻き戻さない。GitHub Pages deploy完了後に公開元SHAとROM hashを検査する。
- **画面表示・追跡:** GB画面の外にDevelopment Build/開発版、完全なcommit SHA、build UTC日時、ROM識別情報を表示。artifact内metadataに完全なROM SHA-256を記録する。
- **既存受入保持:** binjgb/Cartouche比較、固定ROM自動起動、任意ROM UIなし、iPhone Safariタッチ、PCキーボード、160×144比率、音声、license、ソースGitへ生成ROMを追加しない、自動検証とHuman確認を維持する。
- **対象外を維持:** 通信対戦、PWA、save同期を追加しない。

Issue #4の現行checklist・acceptance本文は履歴維持し、この候補は必要項目を追加する案です。既存checklistや正式依存を削除・更新しません。Pages実装・設定変更はIssue #4で別途行います。

## 5. 正式ROMリリース関連Issue候補

| Issue | 候補上の責務 | 保持する判断・境界 |
|---|---|---|
| #14 | 正式ROMリリースの対象機能、acceptance、成果物、ユーザー判断を管理 | 独立音楽研究・Web開発版の完成を自動でROM gateにしない |
| #43 | ROM用test plan/matrixを作成 | 対象環境、auto test、SameBoy等のHuman確認、実機範囲、証跡を整理。実機必須かはユーザー判断 |
| #44 | 対象commitとROM SHAを固定して受入検証 | Webでの動作確認をROM/実機検証の無条件な代替にしない。実機範囲は承認済みplanと#45判断に従う |
| #45 | 実機検証機材・実施範囲のHuman判断 | 購入や実機必須を推測しない。既存Human条件と証跡を保持 |
| #46 | ゲーム全体READMEの最終化 | Web開発版とROM正式リリース版、公開先、更新方法、動作環境、既知制限を区別。Web要件だけで全体READMEを完了にしない |

現行#14/#43〜#46本文の責務は検証計画・受入・実機判断・READMEであり、承認済みROMをGitHub Releasesへ添付し、tag/release note/hashを公開・検査する配布作業は明示的に含まれていません。次の新規Issue本文を登録せず、番号も仮定しません。

### 新規Issue候補（未登録・ID/番号未割当）

**仮タイトル:** `正式Game Boy ROMを承認後にGitHub Releasesで配布する`。提案本文は[`reports/rom-release-issue-candidate.md`](../reports/rom-release-issue-candidate.md)。

対象commitとversion/tagの固定、承認済みの検証済みROM artifact取得、ROM SHA-256再検証、release notes作成、ユーザーの明示公開承認、GitHub ReleaseへのROM添付、公開後asset/hash/source tag照合を扱う独立作業Issue案です。main pushでは起動しません。リリースWorkflow実装も同じIssueまたは先行する小Issueとして範囲をレビューします。

既存#44はROMの受入検証、#46は利用者向けREADMEです。正式な配布操作には独立のcommit/tag/asset公開と追加承認・検証があり、受入検証やREADMEと異なるリスク・完了条件です。よって#14のchildとして独立Issueにする案を推奨します。#44を依存候補として検討し、#45の実機確認要否はユーザーがrelease gateに選んだ場合だけ関係を確定します。#14親や#44の依存を子へ自動継承しません。親子/blocked-by関係の新規登録は別途承認後に行います。

## 6. GitHub Actions・配布pipeline案

今回の確認では `.github/workflows/maple-leaf-rag-rom.yml`のみを確認しました。同workflowはMaple Leaf Rag比較ROMのartifact生成用で、正式ROM Release/Pages配信ではありません。candidate docs/report pathではworkflowのpush path filterに一致せず、前回candidate pushにもrunはありませんでした。新candidate push前に条件を再確認します。Actions workflow一覧APIはGitHub fetch connectorで取得できませんでしたが、clone上の`.github/workflows/`は当該workflowのみでした。

### A. 通常開発検証

main pushを起点に変更箇所に対応した自動test、標準test、RGBDS buildを実施します。成功時に検証ROMとlog/manifestをWorkflow artifactとして保存し、source commit SHA、ROM SHA-256、toolchain/version、artifact digestを記録します。失敗時は失敗を記録し、Web公開やReleaseを行いません。

### B. Web開発版

必要な変更がmainへ反映された際に、Aで検証した同じROM artifactを取得します。ROMを再buildして別byte列にしないようhashを照合し、固定ROM入りWeb appを組み立て、Web固有testとartifact検証を実施します。すべて成功したartifactだけをPagesへdeployします。失敗したrunはdeploy jobに到達せず直前の正常公開版を維持します。

順不同run対策としてPages専用concurrency、cancel-in-progress、deploy直前のGitHub main ref再取得、対象SHAがcurrent mainであることの検証を組み合わせます。古いrunをdeployしない条件をjob-levelとdeploy直前の両方で確認し、deploy後にPages artifactのsource SHAとROM SHA-256を再検査します。concurrency設定だけを完全な直列transactionと仮定しません。

### C. 正式ROM Release

ユーザーがrelease対象と公開を明示承認した後の`workflow_dispatch`等の明示操作を起点とします。承認済みsource SHAを固定し、tag/versionの指すcommitがそのSHAであることを確認します。既に検証済みのROM artifactをcommit/run IDとartifact digestから取得してSHA-256を再確認し、承認対象ROMと同じであることを確認します。release notesにversion、source SHA、toolchain、test/Human証跡の参照とROM SHA-256を含め、GitHub ReleaseへROMを添付した後、tag・assetのGETとhashを照合します。main pushでは作成・公開しません。

GitHub Actions `environment`によるapproval gateの現在の利用可否・設定は確認できていません。repository APIがenvironment一覧を返さず、現在の権限・設定も確認できなかったため、利用可能とは断定しません。実装前に設定可否・利用条件を管理者権限で確認し、使えない場合でも承認前にworkflow実行できない手動運用/権限境界を別途確立します。

## 7. main反映承認とwork廃止

正式切替時の反映先はmainです。workを新candidate SHAへ揃えることは必須条件にしません。

1. main/work/candidateの最新GitHub SHAとlocal/remote-tracking refを再取得する。
2. work固有commitと成果を調べ、承認済み最終候補がmain、work、Phase A候補の全履歴・成果を含むことを確認する。
3. mainからcandidateへのfast-forward可否、branch protection/ruleset、必要review、Actions/Pages/Releaseの影響、全必須検証を直前確認する。
4. ユーザーが最終candidate SHAと差分を承認し、main正式反映を別途承認した後、branch規則に沿ってPRまたはfast-forwardでmainへ反映する。force pushやcommit構造の未承認変更は行わない。
5. Issue #7の切替成立手順・全Issue更新を実施する。main/workが一致することは必須にしない。
6. workの現行依存をAGENTS/PROJECT/README/tools/WBS案内/Issues/Workflow/script/config/developer procedure/release procedure/Codex環境ごとに調査し、履歴参照と現行依存を分ける。
7. Issue #8でwork成果の到達可能性、main運用文書、Issue正本、Web/ROM方針、work参照依存、証跡、旧WBSを独立監査する。
8. ユーザーが明示的に承認した後、workを削除する場合は別作業として、GitHub上のreachabilityだけでなくlocal未commit/unpushed commit、全worktree、リンク、branch保護を再確認する。

今回main、work、`codex/issue-5-integration`を更新・削除せず、branch保護設定も変更しません。

## 8. GitHub設定確認の限界

GitHub repository metadataで既定branch `main`、`has_pages=false`、Release API上のprerelease試験Release 2件を確認しました。安定版の正式ROM Releaseは確認されていません。branch一覧では4 branchすべて`protected:false`、rulesets APIは空配列でした。branch protection endpointは管理権限不足で403を返したためbranch protection detailsは確認できていません。Actions environment設定は未確認です。main反映直前に十分な権限で再取得し、現行値・レビュー要件を確認する必要があります。


## 9. Phase B1開始時の最新状態（2026-12-02）

この節はPhase A後の再取得値で、上記「Phase A開始時のbranch関係」を履歴として残したまま最新の基準を示します。GitHub API実SHAとlocal/remote-tracking refは別々に確認しました。

- `main`: `ada211e852e33d76a3cce5595a66b4bcbe4c304f`（default branch）
- `work`: `7de95ecedea15b74c6c58d0dd86f591a75b03b53`
- `codex/issue-5-integration`: `ada211e852e33d76a3cce5595a66b4bcbe4c304f`
- Phase B1開始時の`codex/issue-7-cutover`: `fe4525b79a4e0f284315b4f0d857b560966c2682`。これは前Phase A候補`ed04e63921d896cb6c188a0fba3c6939deded2b4`の通常commit後のSHAです。

最新候補はmain、work、前Phase A候補の全履歴を含み、mainからfast-forward可能です。Phase A時点のmain...candidate差分は159 commits/21 filesで、移行・運用・監査資料に限定されます。Phase B1の追加差分はこの基準SHAから別途通常commitし、main/work/Issue #5 branchを変更しません。WBS、mapping、ledgerはPhase B1で変更しません。

GitHub全state Issue APIは46 issue、PR 0、Open42/Closed4。前Phase A snapshot以降のupdated_at/comment差分は許可済みの#1/#7報告だけで、本文・状態・担当・label・親子・依存に予期しない差分はありません。

Repository metadataではdefault branch `main`、GitHub Pages無効、Releaseはtest用prerelease 2件、branch list `protected=false`、rulesets空配列を確認しました。`branches/main/protection` は403 `Resource not accessible by integration`、Actions permissions取得は拒否/非対応、environment approvalsは未確認です。403を保護がない根拠として扱わず、main反映直前に管理者権限で再確認します。既存workflowはMaple Leaf Rag比較ROM artifact用で、通常のWeb配信や正式Releaseを行うworkflowではありません。

WBS-001-01755の履歴要約差は本Phase B1指示でユーザーが受容しました。詳細な例外記録は[`cutover verification`](wbs-github-issues-cutover-verification.md) §24およびIssue #7のB1 report commentに残します。正本切替、main反映、ライブIssue本文更新、Pages/ROM公開はこの状態記録時点で未実施です。
