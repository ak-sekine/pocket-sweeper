# Pocket Sweeper

初代ゲームボーイ（DMG）向けのマインスイーパーです。開いたマスの数字は周囲8マスの地雷の数を示します。その数字を手がかりに、地雷のないマスをすべて開けばクリアです。

## 遊ぶ

| 言語 | Web開発版 | Web版に同梱のROM（.gb） |
| --- | --- | --- |
| 日本語 | [ブラウザーで遊ぶ](https://ak-sekine.github.io/pocket-sweeper/) | [日本語ROM](https://ak-sekine.github.io/pocket-sweeper/rom/pocket-sweeper.gb) |
| English | [Play in browser](https://ak-sekine.github.io/pocket-sweeper/en/) | [English ROM](https://ak-sekine.github.io/pocket-sweeper/en/rom/pocket-sweeper.gb) |

Web版はゲーム画面をタップまたはクリックすると、音とともに起動します。ROMの選択やインストールは不要です。日英版でルール・操作・問題・音源は共通で、遊び方、ポーズメニュー、パズル選択の操作案内が異なります。

- **RANDOM MODE**：地雷の配置が毎回変わります。EASY／NORMAL／HARDで盤面サイズと地雷数が変わり、最初に開くマスとその周囲は安全です。
- **PUZZLE MODE**：固定の50問（01〜50）から選びます。一部のマスが開いた状態で始まり、数字を手がかりに勘に頼らず解けます。地雷を踏んでも他の地雷は表示されず、同じ問題に再挑戦できます。
- **HOW TO PLAY**：ゲーム内でルール・操作方法・各モードを確認できます。

プレイ中は十字キーで移動、Aで開く、Bでフラグの設置・解除、STARTでポーズです。SELECTにゲーム内機能は割り当てていません。

## 動作確認と配布

- **Web開発版**は検証を通過した `main` からGitHub Pagesに更新されます。公開版で読み込まれるROMを上のリンクから取得できます。配信のソースとROMの照合は[日本語版ビルド情報](https://ak-sekine.github.io/pocket-sweeper/build-info.json)・[英語版ビルド情報](https://ak-sekine.github.io/pocket-sweeper/en/build-info.json)を参照してください。
- **正式なGame Boy ROMリリース（v1.0.0）**：[GitHub Releases（日英ROM・SHA-256）](https://github.com/ak-sekine/pocket-sweeper/releases/tag/v1.0.0)と[itch.io（日英ROM・無料、寄付は任意）](https://ak-sekine.itch.io/pocket-sweeper)で配布しています。上のWeb開発版とは別の配布先です。
- **最終検証（2026-12-12）**：日英両ROMで全50問をクリアできること、操作・勝敗・再挑戦、遊び方の表示、音の開始・停止を確認しました。[検証結果とROMのSHA-256（#44）](https://github.com/ak-sekine/pocket-sweeper/issues/44#issuecomment-7642250976)に、使用した環境と確認範囲を記録しています。
- **確認範囲**：Web版はiPhone Safari／PC Edgeでのユーザー確認とChromium／WebKitの自動検証を使用しています。ROMはDMG向けで、今回の最終検証では初代実機での追加確認は行っていません。実機や別エミュレーターとの表示・音の完全一致は未確認です。

Webエミュレーターの第三者ライセンス：[binjgb](web/vendor/BINJGB-LICENSE.txt)、[GB Studio関連](web/vendor/GB-STUDIO-LICENSE.txt)。

## ソースからビルドする

検証に使用した環境はRGBDS 1.0.4、GNU Make 4.3以降、Python 3です。Ubuntu（WSL2を含む）では、RGBDSをインストールしてPATHに通し、次を実行します。

```bash
git clone https://github.com/ak-sekine/pocket-sweeper.git
cd pocket-sweeper
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
make PYTHON=python3 roms
```

- `build/pocket-sweeper-ja.gb`：日本語版
- `build/pocket-sweeper-en.gb`：英語版
- `build/pocket-sweeper.gb`：日本語版の互換ファイル

SameBoyをインストール済みなら、生成した `.gb` を直接開けます。`sameboy` コマンドが使える環境では、`make run` で日本語版を起動できます。[言語別ROMのビルド詳細](docs/rom-languages.md)も参照してください。

### 開発ツール

VS CodeではRGBDS拡張を使用し、`rgbdsz80.includePath` にワークスペース相対の `include` と `src` を設定します。`.vscode` はGit管理対象外です。Pythonツールは[開発ツールの手順](tools/README.md)を参照してください。

## 開発管理と仕様

進捗は[GitHub Issues](https://github.com/ak-sekine/pocket-sweeper/issues)で管理し、`main` を開発基準とします。[正本の切替記録（#7）](https://github.com/ak-sekine/pocket-sweeper/issues/7#issuecomment-7336662245)、[作業ガイド](AGENTS.md)、[プロジェクト概要](PROJECT.md)を参照してください。旧WBSは[固定履歴](wbs/README.md)として保存し、旧IDは[WBS移行対応表](reports/wbs-github-issues-mapping.csv)から追跡できます。

- [ゲーム仕様](docs/game-spec.md)
- [システム設計](docs/system-design.md)
- [画像・描画仕様](docs/graphics-spec.md)
- [サウンド仕様](docs/sound-spec.md)・[楽曲定義JSON仕様](docs/json-format.md)
- [Web版の構成と運用](docs/web-pages.md)
