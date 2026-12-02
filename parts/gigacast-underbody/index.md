---
title: "一体鋳造アンダーボディ（ギガキャスト）の製造工程｜鋳造から切削まで6工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/gigacast-underbody/
description: "一体鋳造アンダーボディ（ギガキャスト）は鋳造→切削の流れでつくられる。全6工程の内容と、使う工作機械・検査機、水素量などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[ボディ部品](https://ygms3208.github.io/systems/body/)

# 一体鋳造アンダーボディ（ギガキャスト）の製造工程

一体鋳造アンダーボディ（ギガキャスト）

非熱処理型Al-Si合金

（図：一体鋳造アンダーボディ（ギガキャスト）のイメージ（模式図））

- 工程：6
- 加工・生産設備：8
- 検査・測定：4
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

数十点のプレス部品で構成していたリアフロアやフロントの骨格を、超大型ダイカストで一体成形する。部品点数と溶接工程を大幅に減らせるが、鋳造欠陥と修理性が課題。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 一体鋳造アンダーボディ（ギガキャスト）の工程と設備

### OP10 溶解・溶湯処理（鋳造）

熱処理しなくても伸びと強度が出る専用合金を溶かし、脱ガスで水素と介在物を除く。

- **設備**：[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)、[溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)
- **検査**：[溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)
- **管理ポイント**：水素量、介在物、Fe等の不純物、溶湯温度

### OP20 超大型ダイカスト（鋳造）

型締力6,000〜12,000t級のマシンで、1ショットで車体の大物骨格を鋳造する。真空ダイカストで巻き込みガスを減らす。

- **設備**：[ダイカストマシン](https://ygms3208.github.io/equipment/die-casting-machine/)、[ハンドリングロボット](https://ygms3208.github.io/equipment/material-handling-robot/)
- **検査**：—
- **管理ポイント**：鋳巣・湯境、金型温度分布、射出速度、離型剤

### OP30 トリミング（鋳造）

湯口・オーバーフローを切断する。

- **設備**：[トリミングプレス](https://ygms3208.github.io/equipment/trim-press/)
- **検査**：—
- **管理ポイント**：切断面のバリ、変形

### OP40 X線CT検査（検査）

大型鋳物の内部欠陥を3Dで確認する。立上げ時は全数、量産では抜取とX線透過の併用。

- **設備**：—
- **検査**：[X線CT](https://ygms3208.github.io/equipment/industrial-ct-scanner/)、[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)
- **管理ポイント**：鋳巣の大きさ・位置、割れ

### OP50 機械加工（取付面・穴）（切削）

サスペンション取付面や基準穴を加工する。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)、[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：—
- **管理ポイント**：取付面の位置度、基準穴

### OP60 形状検査・車体接合（検査）

全体形状を3Dスキャンで確認し、車体の鋼板部品とはSPR・FDS・接着で接合する。

- **設備**：[機械的接合装置（SPR・FDS）](https://ygms3208.github.io/equipment/mechanical-joining-system/)
- **検査**：[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)
- **管理ポイント**：反り・ねじれ、異材接合部の腐食対策

## この部品で使う設備

加工・生産設備

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)

- [ダイカストマシン](https://ygms3208.github.io/equipment/die-casting-machine/)

- [トリミングプレス](https://ygms3208.github.io/equipment/trim-press/)

- [機械的接合装置（SPR・FDS）](https://ygms3208.github.io/equipment/mechanical-joining-system/)

- [ハンドリングロボット](https://ygms3208.github.io/equipment/material-handling-robot/)

検査・測定・試験機

- [非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [X線CT](https://ygms3208.github.io/equipment/industrial-ct-scanner/)

- [溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)

## 一体鋳造アンダーボディ（ギガキャスト）の加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[ロボットによるワーク着脱の構造と仕組み](https://ygms3208.github.io/machine-tools/automation/robot-loading/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

---
出典：製造工程図鑑「一体鋳造アンダーボディ（ギガキャスト）の製造工程」https://ygms3208.github.io/parts/gigacast-underbody/（更新 2026-10-19、CC BY-NC 4.0）
