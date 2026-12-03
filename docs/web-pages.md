# GitHub Pages 開発版

Issue #4 の候補実装。これは正式ROMの代替ではなく、同じソースから毎回生成したROMをブラウザで確認する開発版である。Pages公開はこの候補では実行せず、`main` へ承認・反映されたworkflowだけが公開jobの条件を満たす。

## 構成

- `web/index.html`: 160×144 canvas、binjgbのタッチ操作領域、開発メタデータ表示。
- `web/vendor/`: binjgbの固定WebAssembly配布物とMIT notices。
- `web/vendor/binjgb-simple.js`: binjgb `666cb0c8cd52b9a34fcea8f4b3ff00f26dcba447` のsimple embeddingを基に、ROM pathを相対 `./rom/pocket-sweeper.gb` へ固定。ROM file picker/uploadは提供しない。
- `web/metadata.js`: `build-info.json` のsource SHA、ROM SHA-256、UTC build時刻をcanvas外へ表示する。
- Pages staging: `make clean && make` の `build/pocket-sweeper.gb` を `staging/rom/` へコピーし、同じbytesのhashをmetadataへ記録する。生成ROMはGit履歴へ追加しない。

GitHub Pagesのsubpathからも動くよう、HTML、script、WASM、ROM、metadataの参照は相対pathにする。PWA、offline cache、任意ROM指定、第三者ROM、link通信は対象外である。音声はbinjgbのAudioContextとブラウザのgesture制約に従い、必要な場合は最初のユーザー操作で解除される。

## エミュレータ比較と採用候補

| 観点 | binjgb | Cartouche | 候補判断 |
|---|---|---|---|
| 固定ROM自動起動 | upstream `docs/simple.js` に `ROM_FILENAME` があり、fetchして起動する。今回 `./rom/pocket-sweeper.gb` へ固定できる | library/cartridge UIが中心で、固定ROMだけを自動起動する標準設定/APIと除外方法は未確認 | binjgb候補 |
| touch / keyboard / audio | simple embeddingにon-screen gamepad、keyboard、AudioContextがある | touch、keyboard、audioの機能をREADMEで確認できる | binjgbで今回の小規模UIを実装 |
| iPhone Safari | upstream READMEはtouch対応を明記するが、この候補でSafari実機は未確認 | READMEにiPhone install/touch記載あり。ただし本候補の固定構成で未確認 | Human確認待ち |
| license / 配布物 | upstream `LICENSE` MIT、`docs/LICENSE.gbstudio` noticeをvendorへ保持 | MIT。依存・collection・UIの除外範囲確認が必要 | binjgbの固定配布物を採用候補 |
| 将来link拡張 | READMEに標準link機能の記載なし。非対応とは断定しない | `docs/ONLINE_LINK.md` にWebRTC online linkがある | link通信は今回対象外。将来要件なら再評価 |
| pinned source | commit `666cb0c8cd52b9a34fcea8f4b3ff00f26dcba447`、MIT | main `3a01e3054f4819fdfb4c5599940db298b082cf91`、MIT | binjgbを固定候補 |

採用候補の根拠は、固定ROMのfetch起動、相対path、既存のtouch/keyboard/audio、公開物を最小化できること。binjgbのiPhone Safari実機、音声開始、Canvas互換性は未確認であり、Cartoucheの固定ROM専用化と配布物削減方法も未確認である。正式な第三者license採用判断は、必要なnoticeと依存一覧を確認してから行う。

## CI / Pagesの公開境界

`.github/workflows/pages.yml` は全branchで `verify`（ROM build、Web contract test、既存standard suite、staging artifact）を行う。`publish` は `refs/heads/main` のpushだけに限定し、次を検査してから `actions/upload-pages-artifact@v3` と `actions/deploy-pages@v4` を使う。

1. 同一runの検証済みartifactだけをdownloadする。
2. GitHub APIでmainの現在SHAがrun SHAと一致することを確認する。
3. `build-info.json` のsource SHAとROM SHA-256を、実際のartifactと照合する。
4. ROM directoryにあるファイルが固定ROM一つだけであることを確認する。
5. concurrencyをrun単位で排他し、古いrunをcancelせず順序を保つ。main tip照合に失敗したrunは公開しない。

候補branchでは`publish`条件を満たさないため、Pages設定・公開URL・Secrets・正式ROM・Release/tagは変更しない。Pages初回有効化時には、ユーザーがPages source/environmentを承認し、`github-pages` environmentの保護ルールと公開URLを確認する必要がある。

## 確認範囲

自動で確認する項目は、RGBDS ROM build、既存standard suite、固定ROM path、ROM picker不在、相対path、160×144 canvas、controls、license notice、artifact provenanceである。既知のmain baselineと同じサウンド生成物不足12 errorsは、テスト除外・緩和せず、正規のJSON生成またはhUGETracker export準備後に再評価する。

Human確認が必要な項目は、Chromium/WebKitの実ブラウザ操作、iPhone Safariのtouch・表示比、audio gesture、SameBoy/実機との差、操作感である。Safari・実機確認はこの候補では完了扱いにしない。#9の3×3安全領域は、将来配信するROMのsource SHAとROM SHA-256を固定してから別途確認する。
