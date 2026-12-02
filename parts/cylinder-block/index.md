---
title: "シリンダーブロックの製造工程｜鋳造から研削まで14工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/cylinder-block/
description: "シリンダーブロックは鋳造→熱処理→切削→表面処理→…の流れでつくられる。全14工程の内容と、使う工作機械・検査機、水素量などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[エンジン](https://ygms3208.github.io/systems/engine/)

# シリンダーブロックの製造工程

シリンダーブロック

アルミ合金（ADC12・AC2B等）／ねずみ鋳鉄（FC250）

（図：シリンダーブロックのイメージ（模式図））

- 工程：14
- 加工・生産設備：13
- 検査・測定：11
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

エンジンの骨格。ボア、クランクジャーナル、油路・水路を持つ。乗用車はアルミの高圧ダイカスト＋鋳鉄ライナーまたはボア溶射が主流。4気筒アルミで15〜25kg前後。

## 部位と断面

1. 1
**ボア（シリンダ）**内径φ80前後。真円度・円筒度は数μm、ホーニングで仕上げる
2. 2
**デッキ面**ヘッドとの合わせ面。平面度0.05mm以下・面粗さ管理
3. 3
**ウォータジャケット**ボアを囲む冷却水路（オープンデッキ）
4. 4
**ヘッドボルト穴**めねじ M10〜11。塑性域締結に耐えるねじ精度
5. 5
**クランクジャーナル穴**5か所を一直線に共加工（同軸度 数μm）
6. 6
**オイルギャラリ**全長を貫く深穴の油路（ガンドリル）
7. 7
**オイルパン合わせ面**加工の基準面、液状ガスケットのシール面
8. 8
**マウント取付ボス**エンジンマウント・補機の取付座面とねじ

## 14の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## シリンダーブロックの工程と設備

### OP10 溶解・溶湯処理（鋳造）

アルミ地金とリターン材を溶かし、脱ガスで水素と酸化物を除く。

- **設備**：[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)、[溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)
- **検査**：[溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)
- **管理ポイント**：水素量、介在物、成分、溶湯温度（700℃前後）

### OP20 鋳造（高圧ダイカスト）（鋳造）

鋳鉄ライナーを金型にセットし、溶湯を高速で射出して鋳ぐるむ。高強度品は低圧鋳造や砂型を使う。

- **設備**：[ダイカストマシン](https://ygms3208.github.io/equipment/die-casting-machine/)、[ハンドリングロボット](https://ygms3208.github.io/equipment/material-handling-robot/)
- **検査**：—
- **管理ポイント**：鋳巣（ガス巻込み・引け巣）、金型温度、高速射出（4〜6m/s）、ライナー密着

### OP30 トリミング・ショット（鋳造）

湯口・オーバーフロー・バリを除き、ショットで表面を整える。

- **設備**：[トリミングプレス](https://ygms3208.github.io/equipment/trim-press/)、[ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)
- **検査**：—
- **管理ポイント**：切断面の欠け、変形

### OP40 熱処理（T5／T6）（熱処理）

強度と寸法安定性のために時効または溶体化＋時効処理を行う。

- **設備**：[溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さ、熱処理ひずみ

### OP50 鋳物検査（検査）

内部の鋳巣と外形を確認する。

- **設備**：—
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)、[X線CT](https://ygms3208.github.io/equipment/industrial-ct-scanner/)、[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)
- **管理ポイント**：鋳巣の大きさと位置（加工面・シール面）、取り代

### OP60 基準加工（切削）

以降の全工程の基準となる面と基準穴（ロケートピン穴）を加工する。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：—
- **管理ポイント**：基準穴の位置・径、基準面の平面度

### OP70 荒加工（面削・ボア荒・穴あけ）（切削）

6面の荒加工、ボア荒、ボルト穴、油路・水路を加工する。量産ラインは横形MCを10〜20台並べてガントリーローダでつなぐ。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)、[トランスファーマシン・専用機](https://ygms3208.github.io/equipment/transfer-machine/)
- **検査**：—
- **管理ポイント**：穴位置、油路の貫通、切粉の残留

### OP80 クランクジャーナル穴ラインボーリング（切削）

ベアリングキャップを組み付けた状態で、5つのジャーナル穴を一直線に仕上げる。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)
- **管理ポイント**：同軸度（数μm〜10μm）、真円度、表面粗さ

### OP90 仕上げ加工（デッキ面・ボア・ねじ）（切削）

ヘッドとの合わせ面（デッキ面）とボアを仕上げ、ねじを加工する。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：デッキ面の平面度・粗さ、ボア位置、ねじの深さ

### OP100 ボア溶射（ライナーレス仕様）（表面処理）

ライナーの代わりに、ボア内面へ鉄系の溶射皮膜をつける。冷却性と軽量化に有利。

- **設備**：[溶射装置](https://ygms3208.github.io/equipment/thermal-spray-system/)
- **検査**：—
- **管理ポイント**：皮膜の密着強度、気孔率、膜厚

### OP110 ボアホーニング（研削）

砥石を回転・往復させてボアを仕上げ、油を保持するクロスハッチを付ける。荒→中→仕上げの3段が一般的。

- **設備**：[ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)、[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：真円度・円筒度（数μm）、プラトー粗さ、クロスハッチ角

### OP120 洗浄・バリ取り（表面処理）

油路の交差部バリと切粉を高圧水で取り、洗浄する。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)
- **管理ポイント**：残留異物の重量・最大粒径、バリの残り

### OP130 リークテスト（検査）

水路と油路に圧力をかけ、漏れ（鋳巣の貫通）を確認する。

- **設備**：—
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：リーク量、偽不良の管理（温度影響）

### OP140 最終検査（検査）

抜取で全寸法を測定し、2次元コードで履歴を記録する。

- **設備**：—
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：寸法の工程能力、トレーサビリティ

## この部品で使う設備

加工・生産設備

- [横形マシニングセンタ ×4](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [トランスファーマシン・専用機](https://ygms3208.github.io/equipment/transfer-machine/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)

- [ダイカストマシン](https://ygms3208.github.io/equipment/die-casting-machine/)

- [トリミングプレス](https://ygms3208.github.io/equipment/trim-press/)

- [ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)

- [溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [溶射装置](https://ygms3208.github.io/equipment/thermal-spray-system/)

- [ハンドリングロボット](https://ygms3208.github.io/equipment/material-handling-robot/)

検査・測定・試験機

- [三次元測定機 ×2](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [自動計測機（エア・電気マイクロ） ×2](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [X線CT](https://ygms3208.github.io/equipment/industrial-ct-scanner/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)

- [溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)

## シリンダーブロックの加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[ロボットによるワーク着脱の構造と仕組み](https://ygms3208.github.io/machine-tools/automation/robot-loading/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[専用機・トランスファーマシンの構造と仕組み](https://ygms3208.github.io/machine-tools/transfer-machine/)

---
出典：製造工程図鑑「シリンダーブロックの製造工程」https://ygms3208.github.io/parts/cylinder-block/（更新 2026-10-19、CC BY-NC 4.0）
