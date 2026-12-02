---
title: "ブームの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/excavator-boom/
description: "油圧ショベルの腕の根元の部分。厚い鋼板を曲げて箱形に溶接し、両端と途中に、ピンが通るボス（太い筒）とシリンダの取付け座を溶接する。溶接の後に、大型の横中ぐり盤でボスの穴を一度に仕上げ、穴どうしの平行と間隔を出す。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[作業機・足回り](https://ygms3208.github.io/systems/construction-structures/)

# ブームの製造工程

ブーム（油圧ショベル）

高張力鋼板（厚さ10〜40mm）・鋳鋼のボス

（図：ブーム（油圧ショベル）のイメージ（模式図））

- 工程：6
- 加工・生産設備：10
- 検査・測定：5
- 業界 建設機械・農業機械

油圧ショベルの腕の根元の部分。厚い鋼板を曲げて箱形に溶接し、両端と途中に、ピンが通るボス（太い筒）とシリンダの取付け座を溶接する。溶接の後に、大型の横中ぐり盤でボスの穴を一度に仕上げ、穴どうしの平行と間隔を出す。

## つくり方の勘どころ

- 溶接してから穴を仕上げる: 溶接のひずみで穴の位置がずれるため、ボスは下穴のまま溶接し、溶接の後に機械加工で仕上げる。
- 穴の平行: ボスの左右の穴は1本のピンが通る。同じ軸で一度に中ぐりして、同軸と平行を出す。
- 溶接部の疲労: 掘る力が繰り返しかかるため、溶接の止端（端）から割れが出やすい。溶け込みと止端の形を管理する。
- 大きく重い: 長さ5〜10m、重さ数トン。段取りとクレーンの扱いが時間を決める。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## ブーム（油圧ショベル）の工程と設備

### OP10 鋼板の切断・曲げ（素材）

厚板を切断し、側板・上下板を曲げる。開先（溶接のための溝）を加工する。

- **設備**：[プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)、[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)
- **検査**：—
- **管理ポイント**：寸法、開先の形

### OP20 組立溶接・本溶接（組立）

治具で箱形に組み、ロボットで溶接する。厚板は多層盛りで、パスの間の温度を管理する。

- **設備**：[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)、[サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：溶け込み、ひずみ

### OP30 応力除去焼鈍・ショットブラスト（熱処理）

溶接の残留応力を焼鈍で下げ、スケールをブラストで落とす。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)、[ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)
- **検査**：—
- **管理ポイント**：温度と時間

### OP40 ボス穴の中ぐり（切削）

大型の横中ぐり盤で、両端と途中のボス穴を同じ軸で中ぐりし、端面を削る。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)、[可搬式中ぐり機（現地加工）](https://ygms3208.github.io/equipment/portable-line-boring-machine/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：穴の平行・同軸、穴の間隔

### OP50 塗装（表面処理）

下塗り・上塗りを行い、ボスの穴にはグリースを入れて保護する。

- **設備**：[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)、[乾燥・焼付炉](https://ygms3208.github.io/equipment/paint-curing-oven/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：塗膜の厚さ

### OP60 検査・耐久試験（検査）

溶接部の割れを確かめ、開発時には実機より厳しい荷重を繰り返して寿命を確かめる。

- **設備**：—
- **検査**：[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)、[疲労・耐久試験機](https://ygms3208.github.io/equipment/fatigue-testing-machine/)
- **管理ポイント**：割れ、耐久寿命

## この部品で使う設備

加工・生産設備

- [プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)

- [プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [可搬式中ぐり機（現地加工）](https://ygms3208.github.io/equipment/portable-line-boring-machine/)

- [塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)

- [乾燥・焼付炉](https://ygms3208.github.io/equipment/paint-curing-oven/)

検査・測定・試験機

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [疲労・耐久試験機](https://ygms3208.github.io/equipment/fatigue-testing-machine/)

## ブーム（油圧ショベル）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)

---
出典：製造工程図鑑「ブームの製造工程」https://ygms3208.github.io/parts/excavator-boom/（更新 2026-12-01、CC BY-NC 4.0）
