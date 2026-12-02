# 正式Game Boy ROMを承認後にGitHub Releasesで配布する — Issue候補

> **未登録案:** GitHub Issue番号、安定移行ID、assignee、labels、正式な親子・依存関係は割り当てていません。Issue登録、依存関係の作成、Release/Workflow実装は別途判断後に行います。

## 目的

ユーザーが明示的に公開を承認した正式Game Boy ROMを、承認済みの検証結果と一致することを確認してGitHub Releasesから配布する。通常のmain開発pushやGitHub PagesのWeb開発版公開からReleaseを自動作成しない。

## 作業範囲

- #14で確定した正式ROMリリース対象機能、受入範囲、既知制限、公開条件を参照する。
- #44で受入検証した対象commit SHAとROM SHA-256を固定する。
- リリースversion/tagを決め、tagが承認済みsource commitを指すことを検証する。
- 正確な検証済みROM artifactを取得する。Release時に未承認の再build/差し替えをしない。
- ROM SHA-256とartifact digestを再検証する。
- Release notesにversion、source commit SHA、検証環境/結果への参照、既知制限、ROM SHA-256を記載する。
- ユーザーの明示的な公開承認を得た後にGitHub Releaseを作成し、検証済みROMとhash manifestを添付する。
- GitHub APIで作成したRelease、tag target、asset名、asset size、SHA-256を再取得して検証結果を記録する。
- Release作成・添付に使う手順を再現可能にし、権限、Workflow/手動操作、承認境界を文書化する。

## 対象外

- mainへの通常反映とGitHub Pages上のWeb開発版公開。
- main pushでの自動正式Release。
- ユーザー承認前のtag作成またはRelease作成・公開。
- Issue #44のROM機能受入検証を代替すること。
- 実機確認必須との推測。実機要否は#43/#45にあるユーザー判断と承認済みtest planに従う。
- Maple Leaf Ragなど独立した音楽研究の完了をRelease条件に追加すること。

## 受入条件

- 対象機能とReleaseの受入範囲、version、source commit SHA、tag名が明示される。
- 必要な自動/Human確認が承認済みtest planに従って完了している。未実施必須確認や未解決重大事項があれば公開しない。
- Releaseで配るROMは受入済みROM artifactそのものであり、source SHA/Workflow run/artifact digest/ROM SHA-256との対応を検証できる。
- tagがsource commit SHAを指し、別commitや未検証branchを指さない。
- Release notesと添付ROMのSHA-256が記録される。
- ユーザーの明示的な公開承認permalinkが公開前に記録されている。
- 公開後にGitHub ReleaseとassetをGETし、tag target、asset、ROM hashが承認値と一致する。

## 自動検証と証跡

Tag target SHA、承認済みcommit、検証runとROM artifact digestを機械照合する。artifactを一時保存してSHA-256を計算し、公開assetを再取得できる環境では同じhashを比較する。証跡にはsource commit、tag、run URL、test/Human結果、ROM SHA-256、artifact digest、Release URL、asset name/size/hash、ユーザー承認permalinkを含める。

GitHub Actions `environment`承認機能や保護条件が実際に使えるかは登録・実装時に管理者権限で確認する。確認前に利用可能と断定しない。利用できない場合、明示承認なしで実行できない別手順を定める。

## Human確認・承認

Humanによる仕様・品質判断、必要なSameBoy/実機確認は#43〜#45の承認済み条件を参照する。実機を必須にするかはユーザー判断に従い、Web動作確認だけで必要なROM/Human確認を完了扱いしない。公開承認は受入レビューとは別の明示的なユーザー判断として記録する。

## 親子・依存関係候補（未登録）

- 親候補: #14。正式ROM対象と公開判断を親のrelease管理に含める案。
- 必須blocked-by候補: #44。承認済みROMの対象SHAと検証artifactを受け取るため。
- #45は実機確認をrelease gateに選んだ場合のみ依存候補として検討する。
- #14 parent関係から依存が自動継承されるとはみなさない。正式な親子・依存はユーザー判断後にAPIで別途登録・GET照合する。
