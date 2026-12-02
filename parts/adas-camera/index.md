---
title: "ADASカメラ（前方センシング）の製造工程｜実装から接合まで5工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/adas-camera/
description: "ADASカメラ（前方センシング）は実装→接合の流れでつくられる。全5工程の内容と、使う工作機械・検査機、偏心などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[電装・電子](https://ygms3208.github.io/systems/electrical-electronics/)

# ADASカメラ（前方センシング）の製造工程

ADASカメラ（前方センシング）

レンズ・イメージセンサ・基板・樹脂／金属筐体

（図：ADASカメラ（前方センシング）のイメージ（模式図））

- 工程：5
- 加工・生産設備：4
- 検査・測定：2
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

衝突被害軽減ブレーキや車線維持に使う前方カメラ。レンズとイメージセンサの位置合わせをμm単位で行う。

## 5の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## ADASカメラ（前方センシング）の工程と設備

### OP10 レンズ組立（組立）

複数のレンズを鏡筒に組む。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：偏心、傾き

### OP20 イメージャ基板実装（電子）

イメージセンサを基板に実装する。

- **設備**：[チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)
- **検査**：—
- **管理ポイント**：位置、異物

### OP30 アクティブアライメント（組立）

実際に撮像しながら6軸でレンズ位置を合わせ、UV接着で固定する。

- **設備**：[アクティブアライメント装置](https://ygms3208.github.io/equipment/active-alignment-system/)
- **検査**：—
- **管理ポイント**：ピント・光軸、接着後のずれ

### OP40 筐体組付け・溶着（接合）

筐体に組み、溶着やねじで封じる。

- **設備**：[樹脂溶着機](https://ygms3208.github.io/equipment/plastic-welding-machine/)
- **検査**：—
- **管理ポイント**：気密

### OP50 校正・機能検査（検査）

チャートを撮影して内部パラメータを校正し、機能を確認する。

- **設備**：—
- **検査**：[カメラ校正装置](https://ygms3208.github.io/equipment/camera-calibration-system/)、[環境試験機](https://ygms3208.github.io/equipment/environmental-test-chamber/)
- **管理ポイント**：校正値、画質

## この部品で使う設備

加工・生産設備

- [樹脂溶着機](https://ygms3208.github.io/equipment/plastic-welding-machine/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)

- [アクティブアライメント装置](https://ygms3208.github.io/equipment/active-alignment-system/)

検査・測定・試験機

- [環境試験機](https://ygms3208.github.io/equipment/environmental-test-chamber/)

- [カメラ校正装置](https://ygms3208.github.io/equipment/camera-calibration-system/)

## ADASカメラ（前方センシング）の加工法と工作機械を詳しく

[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)

---
出典：製造工程図鑑「ADASカメラ（前方センシング）の製造工程」https://ygms3208.github.io/parts/adas-camera/（更新 2026-10-19、CC BY-NC 4.0）
