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

## プロジェクト管理

### 開発進捗（正式切替成立後）

GitHub Issuesを進捗管理の唯一の正本とします。標準的な作業依頼は `Issue #NNを実施してください。` です。未確定の仕様判断は対象Issueに記録し、Issue本文のchecklist、作業結果、commit・検証記録、Human結果で追跡します。

AI作業・Git運用ルールは [`AGENTS.md`](AGENTS.md)、プロジェクト概要と主要方針は [`PROJECT.md`](PROJECT.md) を参照してください。

### 旧WBS履歴

`wbs/tasks/*.md`、`wbs/schema.md`、`reports/wbs.md` は移行前の履歴です。物理的に移動・削除せず、正式切替後は進捗更新しません。旧IDから作業先を探す場合は [WBS移行対応表](reports/wbs-github-issues-mapping.csv) を参照してください。完了済み642 IDは履歴参照、未完了131 IDは対応表から移行先Issueを確認します。詳細は [`wbs/README.md`](wbs/README.md) に記載します。

### ブランチ

- `work`: 通常開発、Codex作業、実装・仕様・テスト・開発文書の基準。
- `main`: GitHub既定branch。レビュー・検証・承認済み変更を反映する公開・release用branch。
- 通常開発をmainへ直接反映せず、workからmainへ必要なレビュー・承認を経て反映します。

> **切替状態:** このREADMEはIssue #7 Phase A候補であり、作成時点では切替未成立です。Issue #7に切替成立記録と進捗更新再開時刻が記録されるまでは、現行WBS運用を維持してください。この内容を正式適用するまでは、旧WBS記述を現行運用と誤認しないようIssue #7の状態を確認してください。

詳細仕様:
- [ゲーム仕様](docs/game-spec.md)
- [システム設計](docs/system-design.md)
- [サウンド仕様](docs/sound-spec.md)
- [楽曲定義JSON仕様](docs/json-format.md)
- [画像・描画仕様](docs/graphics-spec.md)
