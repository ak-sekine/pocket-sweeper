# 言語別ROMのビルド（#54）

同一ソースから日本語版と英語版を生成します。どちらも初代Game Boy（DMG）向けで、ゲームのルール、操作、パズル50問、音源は共通です。

## 表記範囲

- 言語別：ポーズメニュー、HOW TO PLAY の全5ページと下部案内、パズル選択の十字キー・A/B操作案内。両版のポーズメニューは見出しなしで、パズル選択の案内は ↑↓・←→ で表記します。
- 共通：ゲーム名、タイトルメニューのモード名、難易度、盤面の短いラベル（MINE / TIME 等）、ゲーム終了・結果の短いラベル、数字、ボタン名。パズル番号は両版とも 01～50。
- 翻訳テキストは `assets/help_text.txt`（日本語）、`assets/help_text_en.txt`（英語）。ページ切替、図、タイトルへの復帰処理は両版で共通です。

## 生成と確認

RGBDS 1.0.4（CIと同じ）、GNU Make 4.3以降、Python 3を用意します。

```sh
python3 -m pip install -r requirements.txt
make PYTHON=python3 roms
```

- `build/pocket-sweeper-ja.gb`：日本語版。
- `build/pocket-sweeper-en.gb`：英語版。
- `build/pocket-sweeper.gb`：従来互換の日本語版。通常のWeb開発版は従来通りこれを同梱します。

英語版のゲーム・描画用オブジェクトとシンボルは `obj/en/` に分離し、言語を切り替えても古いオブジェクトを誤使用しません。CIでは日本語版と、同じWebプレイヤーに英語版を載せた確認ページを別々に検証します。英語版の確認先は [Webプレビュー](https://ak-sekine.github.io/pocket-sweeper/en/) です。通常の日本語版URLは変わりません。成功した実行の候補成果物 `pocket-sweeper-roms-<commit SHA>` には、2本のROM、`SHA256SUMS` と `source-sha.txt` が入ります。

この成果物は正式なGitHub Releaseではありません。公開中のWeb版に言語選択は追加しません。
