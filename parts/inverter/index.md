---
title: "インバータ（組立）の製造工程｜実装から切削まで5工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/inverter/
description: "インバータ（組立）は実装→切削→成形の流れでつくられる。全5工程の内容と、使う工作機械・検査機、はんだ接合などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[電動化ユニット](https://ygms3208.github.io/systems/electrified-powertrain/)

# インバータ（組立）の製造工程

インバータ（組立）

パワーモジュール・制御基板・コンデンサ・アルミダイカストケース

（図：インバータ（組立）のイメージ（模式図））

- 工程：5
- 加工・生産設備：6
- 検査・測定：4
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

モータを駆動する電力変換器。パワーモジュール、平滑コンデンサ、バスバー、制御基板を冷却器付きのケースにまとめる。

## 5の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## インバータ（組立）の工程と設備

### OP10 制御基板実装（電子）

制御・ドライバ基板を表面実装する（工程の詳細は電装系のECUを参照）。

- **設備**：[チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)、[リフロー炉](https://ygms3208.github.io/equipment/reflow-oven/)
- **検査**：[AOI（自動光学検査装置）](https://ygms3208.github.io/equipment/automated-optical-inspection/)
- **管理ポイント**：はんだ接合、部品ずれ

### OP20 ケース加工（切削）

ダイカストケースの取付面・冷却水路を加工する。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：平面度、気密

### OP30 パワー部組付け（組立）

パワーモジュール、コンデンサ、バスバーを組み付け、接続部をレーザ溶接する。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)、[レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)
- **検査**：—
- **管理ポイント**：接続抵抗、締付け

### OP40 ポッティング・シール（成形）

絶縁と防水のため樹脂で充填し、ケースをシールする。

- **設備**：[ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/equipment/resin-dispensing-system/)
- **検査**：—
- **管理ポイント**：充填量、気泡

### OP50 EOL試験（検査）

絶縁・耐圧、機能、防水を全数確認する。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)、[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：絶縁、機能、防水

## この部品で使う設備

加工・生産設備

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)

- [リフロー炉](https://ygms3208.github.io/equipment/reflow-oven/)

- [ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/equipment/resin-dispensing-system/)

検査・測定・試験機

- [リークテスタ ×2](https://ygms3208.github.io/equipment/leak-tester/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

- [AOI（自動光学検査装置）](https://ygms3208.github.io/equipment/automated-optical-inspection/)

## インバータ（組立）の加工法と工作機械を詳しく

[電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[樹脂成形・成形加工とは](https://ygms3208.github.io/methods/molding/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)

---
出典：製造工程図鑑「インバータ（組立）の製造工程」https://ygms3208.github.io/parts/inverter/（更新 2026-10-19、CC BY-NC 4.0）
