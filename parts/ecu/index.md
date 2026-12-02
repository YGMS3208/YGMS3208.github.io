---
title: "ECU（電子制御ユニット）の製造工程｜実装から表面処理まで10工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/ecu/
description: "ECU（電子制御ユニット）は実装→表面処理の流れでつくられる。全10工程の内容と、使う工作機械・検査機、読取品質などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[電装・電子](https://ygms3208.github.io/systems/electrical-electronics/)

# ECU（電子制御ユニット）の製造工程

ECU（電子制御ユニット）

ガラスエポキシ基板・電子部品・はんだ・アルミ筐体

（図：ECU（電子制御ユニット）のイメージ（模式図））

- 工程：10
- 加工・生産設備：8
- 検査・測定：7
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

エンジン、ブレーキ、ADASなどを制御するコンピュータ。1台に数十〜100個以上載る。表面実装ラインでつくる。

## 10の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## ECU（電子制御ユニット）の工程と設備

### OP10 基板受入・マーキング（電子）

基板にレーザで2次元コードを刻む。

- **設備**：[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)
- **検査**：—
- **管理ポイント**：読取品質

### OP20 はんだ印刷（電子）

メタルマスクでクリームはんだを印刷する。

- **設備**：[はんだ印刷機](https://ygms3208.github.io/equipment/solder-paste-printer/)
- **検査**：[SPI（はんだ印刷検査装置）](https://ygms3208.github.io/equipment/solder-paste-inspection/)
- **管理ポイント**：印刷量・位置、にじみ

### OP30 部品実装（電子）

チップマウンタで電子部品を高速に載せる。

- **設備**：[チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)
- **検査**：—
- **管理ポイント**：実装位置・極性、欠品

### OP40 リフロー（電子）

炉ではんだを溶かして接合する。

- **設備**：[リフロー炉](https://ygms3208.github.io/equipment/reflow-oven/)
- **検査**：—
- **管理ポイント**：温度プロファイル、ボイド

### OP50 外観・X線検査（検査）

はんだ付けの外観と、見えない接合部（BGA等）を検査する。

- **設備**：—
- **検査**：[AOI（自動光学検査装置）](https://ygms3208.github.io/equipment/automated-optical-inspection/)、[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)
- **管理ポイント**：ブリッジ・未はんだ・ボイド

### OP60 挿入部品・プレスフィット（電子）

大型部品を選択はんだで付け、コネクタをプレスフィットで圧入する。

- **設備**：[選択はんだ付け装置](https://ygms3208.github.io/equipment/selective-soldering-machine/)、[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)
- **検査**：—
- **管理ポイント**：接合、圧入荷重

### OP70 コーティング（表面処理）

防湿コーティングを塗布する。

- **設備**：[ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/equipment/resin-dispensing-system/)
- **検査**：—
- **管理ポイント**：塗布範囲、膜厚

### OP80 ICT・機能検査（検査）

回路の電気的な接続と、製品としての機能を確認する。

- **設備**：—
- **検査**：[インサーキットテスタ](https://ygms3208.github.io/equipment/in-circuit-tester/)、[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：部品の値・接続、機能

### OP90 筐体組付け・防水検査（組立）

筐体に組み付け、気密を確認する。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：気密

### OP100 スクリーニング（検査）

温度サイクルやバーンインで初期不良を出し切る。

- **設備**：—
- **検査**：[環境試験機](https://ygms3208.github.io/equipment/environmental-test-chamber/)
- **管理ポイント**：初期不良の除去

## この部品で使う設備

加工・生産設備

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)

- [はんだ印刷機](https://ygms3208.github.io/equipment/solder-paste-printer/)

- [チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)

- [リフロー炉](https://ygms3208.github.io/equipment/reflow-oven/)

- [選択はんだ付け装置](https://ygms3208.github.io/equipment/selective-soldering-machine/)

- [ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/equipment/resin-dispensing-system/)

検査・測定・試験機

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

- [インサーキットテスタ](https://ygms3208.github.io/equipment/in-circuit-tester/)

- [AOI（自動光学検査装置）](https://ygms3208.github.io/equipment/automated-optical-inspection/)

- [SPI（はんだ印刷検査装置）](https://ygms3208.github.io/equipment/solder-paste-inspection/)

- [環境試験機](https://ygms3208.github.io/equipment/environmental-test-chamber/)

## ECU（電子制御ユニット）の加工法と工作機械を詳しく

[電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)

---
出典：製造工程図鑑「ECU（電子制御ユニット）の製造工程」https://ygms3208.github.io/parts/ecu/（更新 2026-10-19、CC BY-NC 4.0）
