---
title: "バッテリケース（電池パック筐体）の製造工程｜切削から表面処理まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/battery-case/
description: "バッテリケース（電池パック筐体）は切削→接合→表面処理の流れでつくられる。全8工程の内容と、使う工作機械・検査機、長さなどの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[電動化ユニット](https://ygms3208.github.io/systems/electrified-powertrain/)

# バッテリケース（電池パック筐体）の製造工程

バッテリケース（電池パック筐体）

アルミ押出形材（6000系）・アルミダイカスト・超ハイテン鋼板

（図：バッテリケース（電池パック筐体）のイメージ（模式図））

- 工程：8
- 加工・生産設備：9
- 検査・測定：4
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

数百kgの電池を床下で守る長さ2m級の箱。衝突からセルを守る強度、冷却水路の気密、IP67相当の防水を両立させる。アルミ押出材を摩擦攪拌接合（FSW）で組む構造が主流で、一体ダイカストや鋼板プレスの筐体もある。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## バッテリケース（電池パック筐体）の工程と設備

### OP10 押出形材の切断（素材）

中空の押出形材（6000系アルミ）を所定の長さと角度で切断する。

- **設備**：[ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)
- **検査**：—
- **管理ポイント**：長さ、切断角度、切断バリ

### OP20 形材の穴あけ・端部加工（切削）

長尺の形材に取付穴・水路の口・端部の段付けを加工する。

- **設備**：[アルミ形材加工機（長尺）](https://ygms3208.github.io/equipment/aluminum-profile-machining-center/)
- **検査**：—
- **管理ポイント**：穴位置、端面の直角度

### OP30 底板・フレームの摩擦攪拌接合（接合）

押出形材を突き合わせ、回転ツールで溶かさずに接合して底板と枠をつくる。ひずみが小さく、水路の気密を取りやすい。

- **設備**：[摩擦攪拌接合機（FSW）](https://ygms3208.github.io/equipment/friction-stir-welding-machine/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：接合深さ、トンネル欠陥、平面度

### OP40 枠・クロスメンバの接合（接合）

側枠とクロスメンバをアーク溶接、セルフピアスリベット、構造用接着で組み付ける。

- **設備**：[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)、[機械的接合装置（SPR・FDS）](https://ygms3208.github.io/equipment/mechanical-joining-system/)
- **検査**：—
- **管理ポイント**：溶接ひずみ、溶込み、リベットの締結状態

### OP50 冷却プレート接合（接合）

冷却水路をもつプレートをろう付けまたはFSWでつくり、底板と一体化する。

- **設備**：[ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)、[摩擦攪拌接合機（FSW）](https://ygms3208.github.io/equipment/friction-stir-welding-machine/)
- **検査**：—
- **管理ポイント**：水路のつぶれ、ろう付け不良

### OP60 取付面・シール面の仕上げ加工（切削）

溶接ひずみが出た後に、車体への取付穴、蓋のシール面、冷却水の口をまとめて加工する。2m級の大物のため門形の加工機を使う。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：シール面の平面度、取付穴の位置

### OP70 洗浄・シーラー塗布（表面処理）

切粉と油を洗い流し、合わせ部と接合部にシーラーを塗布する。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)、[シーラー・接着剤塗布装置](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)
- **検査**：—
- **管理ポイント**：清浄度、シーラーの塗布量・位置

### OP80 気密・耐圧試験（検査）

筐体の気密と冷却水路の耐圧・漏れを全数確認する。

- **設備**：—
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)、[ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)
- **管理ポイント**：リーク量、水路の耐圧

## この部品で使う設備

加工・生産設備

- [摩擦攪拌接合機（FSW） ×2](https://ygms3208.github.io/equipment/friction-stir-welding-machine/)

- [門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)

- [ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [機械的接合装置（SPR・FDS）](https://ygms3208.github.io/equipment/mechanical-joining-system/)

- [シーラー・接着剤塗布装置](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)

- [アルミ形材加工機（長尺）](https://ygms3208.github.io/equipment/aluminum-profile-machining-center/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)

## バッテリケース（電池パック筐体）の加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

---
出典：製造工程図鑑「バッテリケース（電池パック筐体）の製造工程」https://ygms3208.github.io/parts/battery-case/（更新 2026-10-19、CC BY-NC 4.0）
