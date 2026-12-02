---
title: "ヘッドランプの製造工程｜成形から実装まで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/headlamp/
description: "ヘッドランプは成形→表面処理→実装の流れでつくられる。全7工程の内容と、使う工作機械・検査機、異物などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[電装・電子](https://ygms3208.github.io/systems/electrical-electronics/)

# ヘッドランプの製造工程

ヘッドランプ

ポリカーボネート（レンズ）・PP・PBT（ハウジング）・LED

（図：ヘッドランプのイメージ（模式図））

- 工程：7
- 加工・生産設備：7
- 検査・測定：4
- 搭載するパワートレイン ガソリン ×2 ディーゼル ×2 ハイブリッド ×2 軽 ×2 EV ×2

光学部品であり意匠部品でもある。透明レンズの外観品質と、配光（光の当て方）の精度が求められる。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## ヘッドランプの工程と設備

### OP10 アウターレンズ成形（成形）

ポリカーボネートを射出成形する。光学面の転写性が重要。

- **設備**：[射出成形機](https://ygms3208.github.io/equipment/injection-molding-machine/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：異物、ウェルドライン、ひけ

### OP20 ハードコート（表面処理）

耐傷・耐候性のためにハードコートを塗り、UVで硬化させる。

- **設備**：[ハードコート装置](https://ygms3208.github.io/equipment/hard-coating-system/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：膜厚、ゴミ、ハジキ

### OP30 ハウジング・エクステンション成形（成形）

内部部品を射出成形する。

- **設備**：[射出成形機](https://ygms3208.github.io/equipment/injection-molding-machine/)
- **検査**：—
- **管理ポイント**：寸法、反り

### OP40 アルミ蒸着（表面処理）

リフレクタやエクステンションにアルミを蒸着して鏡面にする。

- **設備**：[真空蒸着装置](https://ygms3208.github.io/equipment/vacuum-metallizing-system/)
- **検査**：—
- **管理ポイント**：反射率、膜の密着

### OP50 LEDモジュール実装（電子）

LEDを基板に実装する。

- **設備**：[チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)、[リフロー炉](https://ygms3208.github.io/equipment/reflow-oven/)
- **検査**：—
- **管理ポイント**：LEDの位置精度（配光に影響）

### OP60 組付け・シール（組立）

内部を組み付け、レンズとハウジングを溶着またはシール材で接合する。

- **設備**：[樹脂溶着機](https://ygms3208.github.io/equipment/plastic-welding-machine/)、[シーラー・接着剤塗布装置](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)
- **検査**：—
- **管理ポイント**：気密、レンズ内のゴミ

### OP70 光軸・配光検査（検査）

配光とエイミング、防水、点灯を確認する。

- **設備**：—
- **検査**：[配光・光軸検査装置](https://ygms3208.github.io/equipment/headlamp-tester/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)、[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：配光規格、気密、外観

## この部品で使う設備

加工・生産設備

- [射出成形機 ×2](https://ygms3208.github.io/equipment/injection-molding-machine/)

- [真空蒸着装置](https://ygms3208.github.io/equipment/vacuum-metallizing-system/)

- [ハードコート装置](https://ygms3208.github.io/equipment/hard-coating-system/)

- [シーラー・接着剤塗布装置](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)

- [樹脂溶着機](https://ygms3208.github.io/equipment/plastic-welding-machine/)

- [チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)

- [リフロー炉](https://ygms3208.github.io/equipment/reflow-oven/)

検査・測定・試験機

- [画像検査装置 ×2](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [配光・光軸検査装置](https://ygms3208.github.io/equipment/headlamp-tester/)

## ヘッドランプの加工法と工作機械を詳しく

[樹脂成形・成形加工とは](https://ygms3208.github.io/methods/molding/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)

---
出典：製造工程図鑑「ヘッドランプの製造工程」https://ygms3208.github.io/parts/headlamp/（更新 2026-10-19、CC BY-NC 4.0）
