## WBS関連ツールの位置付け

Issue #7に正本切替成立記録と実際の進捗更新再開日時の両方が記録されるまでは、現行WBSを進捗正本とし、freezeを維持します。成立後、通常のGitHub Issue進捗更新ではWBSを更新せず、`reports/wbs.md`を再生成せず、進捗更新のたびにWBS validatorを実行しません。

`tools/validate_wbs.py`と`tools/generate_wbs_markdown.py`は旧WBSの履歴監査、保存状態の整合確認、一覧再現性の検証用に保持します。`tests/test_validate_wbs.py`と`tests/test_generate_wbs_markdown.py`、既存の標準testとCIも維持し、無断で除外・緩和しません。通常進捗から外すこととツール・test・CIを廃止することは別判断です。

このREADME内のHuman試聴・実機確認記述は、その時点の評価手順・証跡の履歴です。成立後に進捗を確認する場合は対応するGitHub Issueを参照します。Issue #46のゲーム全体README最終版は別の受入作業です。

---

# 開発ツール

このディレクトリには、ゲーム本体(RGBDS)とは独立した開発支援ツールを配置します。

例:

* フォント画像生成
* タイル画像変換
* マップデータ変換
* 各種アセット生成
* その他の開発補助ツール

## 固定パズルデータツール

`puzzle_tools.py` はIssue #21で確定したJSON v1とROM形式を検証する。実100問の正本やゲーム実装を生成するものではない。

```bash
python3 tools/puzzle_tools.py validate assets/puzzles.json
python3 tools/puzzle_tools.py pack assets/puzzles.json /tmp/puzzles.pz
python3 tools/puzzle_tools.py unpack /tmp/puzzles.pz /tmp/puzzles-roundtrip.json
python3 tools/puzzle_tools.py evaluate assets/puzzles.json --max-models 100000
python3 tools/puzzle_tools.py check assets/puzzles.json --max-models 100000 --max-branches 1000000
python3 tools/generate_puzzles.py assets/puzzles.json
python3 tools/validate_puzzle_deck.py assets/puzzles.json reports/issue23-puzzle-validation.md
```

`pack` は検証成功後だけ一時ファイルから出力を置換し、不正入力では非0終了して利用可能な出力を残さない。`unpack` は `PZ 01 64`、2704バイト、27バイトレコード、LSB先行の行順マスク、各サイズの全盤面外ビットを検査する。JSONでは未知キー・重複キー、型・範囲・座標・ID・初期開封の異常を拒否する。

`evaluate` は開始時の初期開封セルから数字制約と総地雷数を使い、全許容配置に共通する安全セル・地雷セルだけを確定する。真の地雷配置は、確定安全セルを開いたときの数字をシミュレーションするためだけに使う。推論不足、曖昧さ、モデル探索上限は合格にせず、それぞれ `ambiguous` または `unknown` として報告する。出力の `relative_score` は手数・確定地雷数・最大モデル数から計算する候補整理用の暫定指標で、実際の難易度順や採用判断ではない。

`check` は100問すべてが `pass` で、`relative_score` がID順に逆転しないことを判定し、失敗時は終了コード3を返す。同点は許容する。`--max-models` と決定的な `--max-branches` を超えた未探索状態は `unknown` であり、曖昧なまま全探索を完了した `ambiguous` と区別する。評価の手数は初期開封の自動連鎖を含めず、確定安全セルを一度ずつ選ぶ技術的モデルで、実ゲームの操作回数や採用順序を意味しない。

正常・異常・境界fixtureは `tests/test_puzzle_tools.py` が一時的に生成するテスト用データであり、実100問ではない。100問の推測不要性、難易度順、実ROM容量・単一バンク収容、#24の実リンクは後続作業で検証する。

---

# 開発環境

Pythonツールはプロジェクトルートに作成した仮想環境 (`.venv`) を使用します。

## 初回セットアップ

### 1. Python環境を準備

Ubuntuの場合

```bash
sudo apt update
sudo apt install python3 python3-pip python3-venv
```

### 2. 仮想環境を作成

プロジェクトルートで実行します。

```bash
python3 -m venv .venv
```

### 3. 仮想環境を有効化

```bash
source .venv/bin/activate
```

有効化されるとプロンプトの先頭に

```text
(.venv)
```

が表示されます。

### 4. 必要なライブラリをインストール

```bash
pip install -r requirements.txt
```

---

# 仮想環境の有効化

開発を再開するときは、プロジェクトルートで以下を実行してください。

```bash
source .venv/bin/activate
```

終了する場合は

```bash
deactivate
```

を実行します。

---

# フォント画像生成

Nuきなこもちフォントから `assets/font.png` を生成します。

```bash
python tools/generate_font_png.py
```

入力ファイル

```text
assets/NuKinakoMochi-Reg.otf
```

出力ファイル

```text
assets/font.png
```

---

# BG画像タイル変換

Indexed Color PNGを8×8タイルへ分割し、重複タイルを削除したタイルセットPNGと、1タイル1バイトのBGマップファイルを生成します。

```bash
python tools/convert_bg_image.py assets/title.png obj/title_tiles.png obj/title_map.bin
```

入力画像の条件:

* Indexed Color PNG
* 使用パレットインデックスは0〜3の4色
* アルファチャンネルなし
* 幅と高さが8の倍数
* 重複削除後のタイル数が256以下

出力ファイル:

```text
obj/title_tiles.png
obj/title_map.bin
```

`obj/title_map.bin` は元画像を左上から右下へ8×8タイル単位で走査したタイル番号列です。

---

# 楽曲定義JSONからuge生成

ChatGPTで作成した楽曲定義JSONから、hUGETracker v1.0.11向けのSong Version 6 `.uge` ファイルを生成します。

```bash
python tools/json_to_uge.py assets/test_draft.json assets/test_draft.uge
```

入力JSON:

```text
assets/test_draft.json
```

出力ファイル:

```text
assets/test_draft.uge
```

Version 1では、従来形式のJSONを引き続き変換できます。共通の`order`配列でpattern順を指定し、各patternの`channels`内に
`pulse1`、`pulse2`、`wave`、`noise`のセル列を記述します。noteは`C3`〜`B8`と`rest`、`length`は64行固定patternへ展開されます。
Version 1ではVersion 2専用のチャンネル別`order` / `patterns`構造、`loop`、Pulse Instrumentの`length` / `length_enable` / Pulse1専用sweep項目（`sweep_time`、`sweep_direction`、`sweep_shift`）、Wave Instrument、Wave table参照、Noise Instrument、Noise note、note `volume`などは使用できません。
effectは`effect: null`、`effect_param: null`のみ対応します。

Version 1の主な対応範囲:

* `version`, `title`, `type`, `tempo`, `instruments`、共通`order`、`patterns.<name>.channels`を読み込む
* 未使用チャンネルには空patternを出力する
* Instrument IDは1〜15を使用する
* Pulse Instrumentの`duty`, `initial_volume`, `envelope_direction`, `envelope_sweep`を任意指定できる

Pulse Instrument詳細:

```json
{
  "id": 5,
  "name": "cursor_tick",
  "channel": "pulse1",
  "duty": 0,
  "initial_volume": 3,
  "envelope_direction": "down",
  "envelope_sweep": 1
}
```

* `duty`: 0〜3
* `initial_volume`: 0〜15
* `envelope_direction`: `"up"` または `"down"`
* `envelope_sweep`: 0〜7
* 未指定項目は従来のデフォルトInstrument相当の値を使う

Version 2では、4チャンネルを独立した構造として扱います。`order`と`patterns`は
`pulse1`、`pulse2`、`wave`、`noise`ごとに指定します。未使用チャンネルには空pattern参照を補完し、使用チャンネル間のorder数は一致していなければなりません。同じpattern名を異なるチャンネルで使用することもできます。

Version 2の主な対応範囲:

* Pulse Instrument（`duty`、音量envelope、`length`、`length_enable`、CH1専用sweep）
* Wave InstrumentとWave table
* Noise Instrument（音量envelope、`length`、`length_enable`、`width_mode`）
* CH4 / Noise noteの音名からNR43のNoise poly値を生成する処理
* `loop.mode`の`full`、`range`、`none`
* `range`の`start_order` / `end_order`境界とorder数に関する制約。SFXでは`none`以外のloopを使用できない
* note単位の`volume`。省略または`null`はvolume commandなし、`0`は明示的な0、`1`〜`15`は指定値としてCxyへ変換する
* CH1〜CH4のvolume command出力。CH1 / CH2 / CH3は`C0y`、CH4はNoise Instrumentのenvelope direction / sweepを上位nibbleへ反映した`Cxy`
* `length`展開で生成される後続の空行とpattern末尾の補完行にはvolume commandや再triggerを出力しない
* 上記の変換結果をUGEとhUGEDriver用ASMの両方へ出力する

詳細なJSON項目、既定値、境界、CH4のNR43とCxyの規則は[`docs/json-format.md`](../docs/json-format.md)を参照してください。

未対応またはこのツールの対象外:

* 非nullの汎用effect
* Routine編集、Instrument subpattern編集
* 64行を超える単一pattern
* hUGETracker GUIでの読み込み・保存・ASM Exportそのもの

---

# 楽曲定義JSONからhUGEDriver ASM生成

ChatGPTで作成した楽曲定義JSONから、hUGEDriver用のRGBDS ASMを直接生成します。

```bash
python tools/json_to_huge_asm.py assets/test_draft.json obj/test_draft.asm
```

入力JSON:

```text
assets/test_draft.json
```

出力ファイル:

```text
obj/test_draft.asm
```

Version 1 / Version 2のJSON構造に対応し、hUGETracker Export ASMに近いsong descriptor、order、pattern、Instrument、routine、wave構造を出力します。song descriptorのラベル名は出力ASMファイル名から生成します。

Version 1では従来の共通orderと`patterns.<name>.channels`を読み込み、noteを`C_4`、`C#4`、`___`へ変換し、通常行を`$000` effectで出力します。Version 2では、UGE生成と同じチャンネル別order / pattern、Pulse / Wave / Noise Instrument、Wave table、CH4 Noise noteのNR43生成、`full` / `range` / `none`のloop、note volumeのCxyを出力します。volume省略または`null`はeffectなし、CH1〜CH3の指定volumeは`C0y`、CH4はNoise Instrumentのenvelope情報を含む`Cxy`です。length展開後の空行にはCxyや再triggerを出力しません。

Version 2の対応内容はUGE生成と共通です。詳細は[`docs/json-format.md`](../docs/json-format.md)を参照してください。

未対応またはこのツールの対象外:

* 非nullの汎用effect
* Routine編集、Instrument subpattern編集
* 64行を超える単一pattern
* hUGETracker Export ASMとの完全一致を自動保証すること
* サウンド再生確認用テストROMの生成（専用ツール[`build_sound_test_rom.py`](build_sound_test_rom.py)を使用する）

---

# 効果音JSONから本体ROM向けSFX ASM生成

効果音JSONから、APUレジスタ直接制御用のSFX ASMを生成します。

```bash
python tools/json_to_sfx_asm.py assets/se_cursor.json obj/se_cursor_sfx.asm
```

入力JSON:

```text
assets/se_cursor.json
```

出力ファイル:

```text
obj/se_cursor_sfx.asm
```

入力JSONの条件:

* `version = 1`
* `type = "sfx"`
* `priority` は必須で、1〜5の整数
* 初版では `pulse1` または `noise` の単一チャンネルのみ対応
* `pulse2`, `wave`, 複数チャンネル同時SFXは未対応
* `length` は1以上
* `effect` / `effect_param` は `null` のみ対応

出力ASMの概要:

* `SFX_<NAME> EQU 0` 形式の効果音ID定数
* `SFX_CH_PULSE1`, `SFX_CH_NOISE` のchannel kind定数
* `SfxTable` ポインタテーブル
* ヘッダ `channel kind, priority, step count, total frames`
* Pulse1 step: `wait_frames, NR10, NR11, NR12, NR13, NR14`
* Noise step: `wait_frames, NR41, NR42, NR43, NR44`

初版では未対応:

* 複数ファイルをまとめたSFXテーブル生成
* `pulse2`, `wave`
* 複数チャンネル同時SFX
* 非null effect

---

# サウンド確認用テストROM生成

hUGEDriver用RGBDS ASMから、サウンド確認専用の最小Game Boy ROMを生成します。

```bash
python tools/build_sound_test_rom.py obj/test_draft.asm build/test_sound.gb
```

入力ASM:

```text
obj/test_draft.asm
```

出力ファイル:

```text
build/test_sound.gb
```

中間ファイル:

```text
obj/test_sound_sound_test.asm
obj/test_sound_sound_test.o
obj/test_sound_hUGEDriver.o
obj/test_sound.map
obj/test_sound.sym
```

処理内容:

* 入力ASMからsong descriptorラベルを読み取る
* 入力ASMをincludeする最小ROM用ASMを `obj/` に生成する
* hUGEDriverを組み込む
* 起動後に指定曲を自動再生する
* `rgbasm`, `rgblink`, `rgbfix` を呼び出してROMを生成する

このツールはROM生成のみを担当します。SameBoyなどのエミュレータ起動は行いません。

## 生成BGMの一括確認ROM pipeline

明示的なPython profileとseedから、logical generation、JSON Version 2、UGE構造解析、hUGEDriver ASM、確認用ROMを一度に生成します。

```bash
python tools/generate_bgm_test_rom.py \
  --seed 42 \
  --profile tools/generation_profile_fixture.py \
  --output-dir /tmp/generated-song \
  --name generated_seed_42
```

profileは`build_profile(seed)`を実装し、parameters、patterns、allocation、instrument、pitch/noise mappingを明示的に返してください。fixtureは作曲品質や本番defaultを意味しません。出力先にはJSON、UGE、ASM、GB、manifestが作られます。UGEは`analyze_uge.py`で検証してからROM化します。SameBoyは起動しません。

---

# requirements.txt

Pythonライブラリはプロジェクトルートの

```text
requirements.txt
```

で管理します。

ライブラリを追加した場合は

```bash
pip freeze > requirements.txt
```

ではなく、必要なライブラリのみを手動で管理してください。

例

```text
Pillow
```

---

# 開発方針

## CH2ミュート確認用ROM

既存の4チャンネル曲を使い、hUGEDriverのチャンネルミュートAPIでCH2（Pulse2）だけを切り替えるROMを生成する。

```bash
python tools/json_to_huge_asm.py assets/bgm_v2_ch1_ch3_skeleton_test.json obj/bgm_v2_ch1_ch3_skeleton_test.asm
python tools/build_sound_test_rom.py --ch2-mute-toggle obj/bgm_v2_ch1_ch3_skeleton_test.asm build/bgm_v2_ch1_ch3_skeleton_test_ch2_mute.gb
```

起動後に `ALL CHANNELS` が表示されることを確認する。Nintendoロゴ画面が残る場合は不具合である。Aボタンで `CH2 MUTED`、Bボタンで `ALL CHANNELS` に戻る。状態表示を確認してから聴感確認を行う。ボタン群だけを選択し、押下エッジを検出するため、方向キーは状態を変更せず、ボタンを押し続けても1回の操作として扱う。各フレームで `hUGE_dosound` を呼ぶため、ミュート中も曲の再生位置は進み、解除時は現在位置から復帰する。SameBoyでは通常再生を聴いた後、AでCH2をミュートし、複数フレーズとループ境界を確認してからBで復帰する。主旋律、CH1とCH3の調性・コード進行、拍・テンポ、フレーズ・ループ境界が維持され、誤った和音・不自然な空白・遅れて鳴るCH2音がないことを合格基準とする。

## CH4ミュート確認用ROM

CH4確認では、CH2確認結果に影響しない専用の4チャンネル曲を使い、CH4（Noise）だけを切り替える。専用JSONはNoise Instrumentの`initial_volume`を15にし、C4/G4とrestを4行ずつ交互に配置して、ミュート前後を聴き分けやすくしている。

```bash
python tools/json_to_huge_asm.py assets/bgm_v2_ch4_mute_audibility_test.json obj/bgm_v2_ch4_mute_audibility_test.asm
python tools/build_sound_test_rom.py --ch4-mute-toggle obj/bgm_v2_ch4_mute_audibility_test.asm build/bgm_v2_ch4_mute_audibility_test.gb
```

SameBoyで起動し、次の順序で確認する。SelectボタンをCH4 SOLOの切り替えに使う。

1. `ALL CHANNELS` で通常再生を確認する。
2. Selectボタンで `CH4 SOLO` に切り替える。
3. CH4単独のNoiseが明確に聞こえることを確認する。
4. Bボタンで `ALL CHANNELS` に戻す。
5. Aボタンで `CH4 MUTED` にする。
6. SOLOで確認したNoiseだけが消えることを確認する。
7. CH1～CH3で主旋律、調性、テンポ、拍、フレーズ、ループ境界が維持されることを確認する。
8. Bボタンで通常再生へ戻す。
9. CH4が現在位置から自然に復帰し、遅延Noiseがないことを確認する。

CH4 SOLOでもNoiseが聞こえない場合は、このWBSを完了せず、CH4発音経路の不具合として報告する。A/B操作、方向キーの無操作、押下エッジ検出の既存仕様は維持する。

## CH2・CH4同時ミュート確認用ROM

CH1を主旋律、CH3をベースとする4チャンネル曲で、再生中のdriver muteによりCH2とCH4だけを同時に消音する。

```bash
python tools/json_to_huge_asm.py assets/bgm_v2_ch1_ch3_skeleton_test.json obj/bgm_v2_ch1_ch3_skeleton_test.asm
python tools/build_sound_test_rom.py --ch2-ch4-mute-toggle obj/bgm_v2_ch1_ch3_skeleton_test.asm build/bgm_v2_ch1_ch3_skeleton_test_ch2_ch4_mute.gb
```

SameBoyで対象ROMを起動し、次を確認する。

1. `ALL CHANNELS` でCH1〜CH4を再生する。
2. Selectで `CH1 CH3 SOLO` に切り替え、CH1の主旋律とCH3のベース／持続音を聴き分ける。
3. Bで `ALL CHANNELS` に戻し、Aで `CH2 CH4 MUTED` にする。
4. CH2の補助旋律／伴奏とCH4のNoiseリズムだけが消え、CH1/CH3の曲として認識できる主旋律、調性・和声の基準、テンポ、拍、フレーズ進行、ループ境界が維持されることを確認する。
5. 無音、異常音、テンポ停止、位置の巻き戻りがなく、`ALL CHANNELS` へ戻すとCH2/CH4が現在位置から自然に復帰することを確認する。過去のnote／Noiseが遅れてまとめて発音されてはならない。
6. 状態切り替えを複数回繰り返す。方向キーでは状態が変わらず、ボタン長押しでは連続切り替えされないことも確認する。

次の場合は不合格とする：CH1/CH3だけで主旋律や進行を認識できない、CH2/CH4の音が残る、ミュート中にテンポ・ループ位置がずれる、復帰時に過去の発音が遅れて鳴る、異常音・意図しない無音・停止が起きる、またはSOLOと同時ミュートの音が一致しない。人がこの確認を実施するまでWBSを完了にしない。

* ゲーム本体はRGBDSでビルドする。
* Pythonは開発支援ツール専用とする。
* Pythonツールは可能な限り再利用できるよう、ゲーム固有処理への依存を避ける。
* 新しいツールを追加した場合は、このREADMEへ用途と実行方法を追記する。
