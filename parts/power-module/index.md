---
title: "パワーモジュール（SiC・IGBT）の製造工程｜実装から接合まで6工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/power-module/
description: "パワーモジュール（SiC・IGBT）は実装→成形→接合の流れでつくられる。全6工程の内容と、使う工作機械・検査機、チッピングなどの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[電動化ユニット](https://ygms3208.github.io/systems/electrified-powertrain/)

# パワーモジュール（SiC・IGBT）の製造工程

パワーモジュール（SiC・IGBT）

SiC・Siパワー半導体チップ・セラミック絶縁基板・銅ベース

（図：パワーモジュール（SiC・IGBT）のイメージ（模式図））

- 工程：6
- 加工・生産設備：5
- 検査・測定：4
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

インバータの中核で、電池の直流をモータの交流に変える。ウェハ工程は半導体メーカーが担い、ここではチップを組み立てる後工程を扱う。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## パワーモジュール（SiC・IGBT）の工程と設備

### OP10 ダイシング（電子）

ウェハをチップに切り分ける。

- **設備**：[ダイシングソー](https://ygms3208.github.io/equipment/dicing-saw/)
- **検査**：—
- **管理ポイント**：チッピング

### OP20 ダイボンド（電子）

チップを絶縁基板に焼結銀やはんだで接合する。

- **設備**：[ダイボンダ](https://ygms3208.github.io/equipment/die-bonder/)
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)、[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：ボイド率、接合層厚み

### OP30 ワイヤボンド・クリップ接合（電子）

アルミ太線や銅ワイヤ、銅クリップで電極をつなぐ。

- **設備**：[ワイヤボンダ](https://ygms3208.github.io/equipment/wire-bonder/)
- **検査**：—
- **管理ポイント**：接合強度、ワイヤ形状

### OP40 封止（成形）

トランスファモールドまたはゲルで封止する。

- **設備**：[トランスファ成形機](https://ygms3208.github.io/equipment/transfer-molding-machine/)
- **検査**：—
- **管理ポイント**：充填不良、ボイド、反り

### OP50 冷却器接合（接合）

冷却器（ピンフィン）に接合する。

- **設備**：[ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)
- **検査**：—
- **管理ポイント**：熱抵抗

### OP60 電気特性試験（検査）

静特性・スイッチング特性・絶縁を全数試験する。

- **設備**：—
- **検査**：[パワー半導体テスタ](https://ygms3208.github.io/equipment/power-semiconductor-tester/)、[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：特性ばらつき、絶縁

## この部品で使う設備

加工・生産設備

- [ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)

- [トランスファ成形機](https://ygms3208.github.io/equipment/transfer-molding-machine/)

- [ダイシングソー](https://ygms3208.github.io/equipment/dicing-saw/)

- [ダイボンダ](https://ygms3208.github.io/equipment/die-bonder/)

- [ワイヤボンダ](https://ygms3208.github.io/equipment/wire-bonder/)

検査・測定・試験機

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

- [パワー半導体テスタ](https://ygms3208.github.io/equipment/power-semiconductor-tester/)

## パワーモジュール（SiC・IGBT）の加工法と工作機械を詳しく

[電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)[樹脂成形・成形加工とは](https://ygms3208.github.io/methods/molding/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)

---
出典：製造工程図鑑「パワーモジュール（SiC・IGBT）の製造工程」https://ygms3208.github.io/parts/power-module/（更新 2026-10-19、CC BY-NC 4.0）
