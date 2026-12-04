# GitHub Pages 開発版

Issue #4 の開発版実装。これは正式ROMの代替ではなく、同じソースから毎回生成したROMをブラウザで確認する開発版である。`main` の検証成功workflowだけがPagesへ公開する。

## 構成

- `web/index.html`: 160×144 canvas、binjgbのタッチ操作領域、開発メタデータ表示。
- `web/vendor/`: binjgbの固定WebAssembly配布物とMIT notices。
- `web/vendor/binjgb-simple.js`: binjgb `666cb0c8cd52b9a34fcea8f4b3ff00f26dcba447` のsimple embeddingを基に、ROM pathを相対 `./rom/pocket-sweeper.gb` へ固定。ROM file picker/uploadは提供しない。
- `web/metadata.js`: `build-info.json` のsource SHA、ROM SHA-256、UTC build時刻をcanvas外へ表示する。
- Pages staging: `make clean && make` の `build/pocket-sweeper.gb` を `staging/rom/` へコピーし、同じbytesのhashをmetadataへ記録する。生成ROMはGit履歴へ追加しない。

GitHub Pagesのsubpathからも動くよう、HTML、script、WASM、ROM、metadataの参照は相対pathにする。PWA、offline cache、任意ROM指定、第三者ROM、link通信は対象外である。ページ表示時はROMを進めず、ゲーム画面（canvas）の最初のクリック・タップ、またはcanvasへフォーカスした標準キーボード操作で一度だけ起動する。画面外の操作は起動トリガーにしない。音声はbinjgbのAudioContextとブラウザのgesture制約に従い、解除が失敗しても短い上限後にゲーム自体を起動する。

## DMG palette

Web版はSameBoy `GB_PALETTE_DMG`相当の緑4階調（`#C6DE8C`, `#84A563`, `#396139`, `#081810`）をbinjgbのBGP/OBP0/OBP1へ適用する。ROM/WASMやゲームデータは変更せず、旧palette hotkey切替は無効化する。初代実機・SameBoyとの画素完全一致は未確認である。

## エミュレータ比較と採用候補

| 観点 | binjgb | Cartouche | 候補判断 |
|---|---|---|---|
| 固定ROM自動起動 | upstream `docs/simple.js` に `ROM_FILENAME` があり、fetchして起動する。今回 `./rom/pocket-sweeper.gb` へ固定できる | library/cartridge UIが中心で、固定ROMだけを自動起動する標準設定/APIと除外方法は未確認 | binjgb候補 |
| touch / keyboard / audio | simple embeddingにon-screen gamepad、keyboard、AudioContextがある | touch、keyboard、audioの機能をREADMEで確認できる | binjgbで今回の小規模UIを実装 |
| iPhone Safari | upstream READMEはtouch対応を明記。現行公開版でゲーム画面表示、十字キー、A/B/STARTを本人確認済み | READMEにiPhone install/touch記載あり。ただし本候補の固定構成で未確認 | binjgb固定構成の実機確認済み。SELECTのゲーム内用途は#10で未確定 |
| license / 配布物 | upstream `LICENSE` MIT、`docs/LICENSE.gbstudio` noticeをvendorへ保持 | MIT。依存・collection・UIの除外範囲確認が必要 | binjgbの固定配布物を採用候補 |
| 将来link拡張 | READMEに標準link機能の記載なし。非対応とは断定しない | `docs/ONLINE_LINK.md` にWebRTC online linkがある | link通信は今回対象外。将来要件なら再評価 |
| pinned source | commit `666cb0c8cd52b9a34fcea8f4b3ff00f26dcba447`、MIT | main `3a01e3054f4819fdfb4c5599940db298b082cf91`、MIT | binjgbを固定候補 |

採用候補の根拠は、固定ROMのfetch起動、相対path、既存のtouch/keyboard/audio、公開物を最小化できること。binjgb固定構成のiPhone Safariでは、現行公開版の表示と十字キー・A/B/START入力を本人確認済み。音声開始の端末別確認、PC実機キーボード、SameBoy/実機との差は別途未確認であり、Cartoucheの固定ROM専用化と配布物削減方法も未確認である。正式な第三者license採用判断は、必要なnoticeと依存一覧を確認してから行う。

## CI / Pagesの公開境界

`.github/workflows/pages.yml` は全branchで `verify`（ROM build、Web contract test、既存standard suite、実stagingへのChromium/WebKit smoke test、staging artifact）を行う。Playwright `1.52.0` とubuntu-24.04 runnerを固定し、公式Chromium/WebKit binaryと依存ライブラリを導入する。取得・起動失敗はskipにせずverifyを失敗させる。`publish` は `refs/heads/main` のpushだけに限定し、次を検査してから `actions/upload-pages-artifact@v3` と `actions/deploy-pages@v4` を使う。

1. artifact名にsource SHA、run ID、run attemptを含め、upload actionのartifact ID/digestをjob outputsでpublishへ渡す。
2. GitHub APIから同一artifact ZIPの実bytesを取得し、upload digestと照合してから解凍する。解凍後もartifact name、run provenance、source SHA、ROM SHA-256、ROM単一性を確認する。stagingは検証後に置換しない。
3. GitHub APIでmainの現在SHAがrun SHAと一致することをartifact download前とdeploy直前に確認する。
4. `build-info.json` のsource SHAとROM SHA-256を、実際のartifactと照合する。
5. deploy後にdeployment URLから `build-info.json` とROMを再取得し、source SHAとROM bytes SHA-256を照合する。失敗時は検証エラーとして止め、rollbackや再公開を自動実行しない。
6. concurrencyをrun単位で排他し、古いrunをcancelせず順序を保つ。main tip照合に失敗したrunは公開しない。

候補branchでは`publish`条件を満たさないため、Pages設定・公開URL・Secrets・正式ROM・Release/tagは変更しない。現在のPages設定は既存のGitHub Actions sourceを使用する。設定変更は行わない。

## 確認範囲

候補 `09d1e3d` のCIでは、正規のmain BGM/サウンドfixture生成をworkflowへ組み込み、標準suite `391 tests OK (skipped=1)` を確認済みである。これは過去候補時点の履歴であり、現行公開版の記録とは区別する。ubuntu-24.04上の公式Chromium/WebKitで実stagingのROM/WASM load、keyboard/touch event、canvas、network、page errorを確認した。以前のbaselineにあったサウンド生成物不足12 errorsは、fixture準備で解消した。成功run: [GitHub Actions #47222842941](https://github.com/ak-sekine/pocket-sweeper/actions/runs/47222842941)。この候補ではpublishはskipされ、Pages公開は行っていない。

Human確認が必要な項目は、iPhone Safariで未確認の音声開始、PC実機キーボード、SameBoy/実機との差、操作感である。iPhone Safariでは現行公開版のゲーム画面表示と十字キー・A/B/STARTを本人確認済み。SELECTはWebから入力を送るがゲーム内用途は未確定のため反応確認対象外（#10）。CIのChromium/WebKit smoke testは実stagingのロード、入力イベント、canvas screenshot上の緑4階調、起動前停止、画面クリック起動を確認するが、iPhone Safari・実機確認の代替ではない。#9の単体候補証跡 `2225fccd` とROM SHA-256 `d58248b733a6324e5044150e4affee4fa6770f665083d50545a52d900a56d738` は#4統合候補のsource/ROMとは別物であり、将来統合時に新しいsource SHAとROM SHA-256を必ず測定する。

## 現行公開記録

- 確認URL: https://ak-sekine.github.io/pocket-sweeper/
- 公開元commit: `aaae6395a6039e59aabf0eaa2d780a98a502bd18`
- 公開workflow: [GitHub Actions #47372275304](https://github.com/ak-sekine/pocket-sweeper/actions/runs/47372275304)
- 配信ROM SHA-256: `ff334c42fdb3dbe267c4e36743e799bc6d7e6d7dee879c3bc051bb8a2271a95`
- ユーザー確認済み: 公開Web版の画面タップ起動とタイトルBGM（この報告の端末・ブラウザーは未報告）。別報告でiPhone Safariのゲーム画面表示、十字キー、A/B/STARTを確認済み。
- 未確認: PC実機キーボード、iPhone Safariでの音声開始、SameBoy/実機との完全一致、SELECTのゲーム内用途、正式ROM受入。
