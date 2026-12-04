# Pocket Sweeper

Game Boy向けマインスイーパーです。

RGBDSを使用して開発しています。

## 開発環境

* WSL2 (Ubuntu)
* RGBDS
* Python 3
* VS Code
* SameBoy

## セットアップ

### リポジトリを取得

```bash
git clone <repository>
cd pocket-sweeper
```

### Python仮想環境

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### ライブラリをインストール

```bash
pip install -r requirements.txt
```

### RGBDS

RGBDSをインストールしてください。

## ビルド

```bash
make
```

## 実行

```bash
make run
```

## VS Code

RGBDS拡張を使用してください。

includePath はワークスペース相対で設定します。

```json
{
  "rgbdsz80.includePath": [
    "include",
    "src"
  ]
}
```

※ `.vscode` は Git 管理対象外です。

## 開発ツール

Pythonツールは `tools/` にあります。セットアップと各コマンドは [`tools/README.md`](tools/README.md) を参照してください。

## 開発管理

Issue #7にユーザー承認済みの正本切替成立記録と進捗更新再開日時の両方が記録された時点から、GitHub Issuesを進捗管理の唯一の正本とします。それまでは現在のWBS正本とIssue進捗freezeを維持し、GitHub Issuesによる進捗更新を開始しません。

成立後の標準作業依頼は `Issue #NNを実施してください。` です。未確定仕様はIssueで判断を記録し、確定した詳細仕様は [`docs/*.md`](docs/) へ反映します。Issue checklist、作業結果コメント、commit・検証記録、必要なHuman結果で進捗を追跡します。作業ガイドは [`AGENTS.md`](AGENTS.md)、プロジェクト概要は [`PROJECT.md`](PROJECT.md) を参照してください。

### 旧WBS履歴

`wbs/tasks/*.md`、`wbs/schema.md`、`reports/wbs.md`を現在のpathで保持し、切替時点の固定履歴として参照します。切替後は進捗を更新しません。旧IDは[WBS移行対応表](reports/wbs-github-issues-mapping.csv)から移行先へ追跡できます。完了642 IDは履歴参照、未完了131 IDは対応Issue・checklistの参照に使います。対応表・登録台帳も履歴・監査記録であり、進捗表ではありません。詳細は [`wbs/README.md`](wbs/README.md) を参照してください。

### ブランチ

Issue #7成立後は `main` を唯一の恒常的な開発基準、通常の作業・自動検証・buildの起点とします。必要な検証成功後に通常commit/pushまたは規則に沿ったreview経由でmainへ反映します。一時branch・隔離worktreeは利用できます。`work`は旧開発branchとして通常運用から廃止する方針ですが、全成果の統合・監査とユーザー承認前に削除しません。mainへのpushは正式ROMリリースを承認する操作ではありません。

### Web開発版と正式ROM版

Web版は固定ROMを同梱した開発版・動作確認環境としてGitHub Pagesで配信しています。確認URLは https://ak-sekine.github.io/pocket-sweeper/ です。mainの検証成功済みソースから生成し、ゲームロジックをWeb向けに重複実装しません。通常のユーザー確認方法と公開commit/ROM SHAの記録はAGENTS.md「Web開発版と正式ROMリリース」を参照してください。正式ROMの公開資格や受入を意味しません。

正式リリース対象はGame Boy ROMで、GitHub Releasesを配布先の基本案とします。公開には対象commit、必要な検証とHuman確認、version/tag、ROM SHA-256、release notesの固定とユーザーの明示承認が必要です。mainへのpushだけで正式リリースしません。ゲーム全体の説明・build方法等は保持し、Web開発版と正式ROM版それぞれの公開先・更新・動作環境・既知制限を区別します。Issue #46のREADME最終作業は、ゲーム全体の別受入作業として未完了のまま管理します。

詳細仕様:
- [ゲーム仕様](docs/game-spec.md)
- [システム設計](docs/system-design.md)
- [サウンド仕様](docs/sound-spec.md)
- [楽曲定義JSON仕様](docs/json-format.md)
- [画像・描画仕様](docs/graphics-spec.md)
