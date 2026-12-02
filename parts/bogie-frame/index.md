---
title: "台車枠の製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/bogie-frame/
description: "輪軸・ばね・ブレーキ・モータを取り付け、車体を支える台車の骨組み。鋼板を切って曲げ、溶接して井桁の形にし、応力除去の焼鈍のあと、取付け座や穴を大型のマシニングセンタで加工する。溶接部の品質が疲労の寿命を決める。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[台車・輪軸](https://ygms3208.github.io/systems/railway-running-gear/)

# 台車枠の製造工程

台車枠

溶接構造用圧延鋼材（SM490 など）

（図：台車枠のイメージ（模式図））

- 工程：6
- 加工・生産設備：9
- 検査・測定：6
- 業界 鉄道車両

輪軸・ばね・ブレーキ・モータを取り付け、車体を支える台車の骨組み。鋼板を切って曲げ、溶接して井桁の形にし、応力除去の焼鈍のあと、取付け座や穴を大型のマシニングセンタで加工する。溶接部の品質が疲労の寿命を決める。

## つくり方の勘どころ

- 溶接部が弱点: 台車枠は走るたびに揺すられ、溶接の止端からき裂が出やすい。溶接の形と仕上げ、非破壊検査で疲労強度を守る。
- 焼鈍で応力を抜く: 溶接でできた残留応力を、炉で加熱して下げてから機械加工する。加工後のひずみも小さくなる。
- 取付け座の位置: ばね・ブレーキ・モータの取付け座の位置と平面度が、走りの安定と乗り心地に効く。
- 荷重試験: 新しい設計の台車枠は、静的な荷重と繰返し荷重の試験で強さを確かめる。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 台車枠の工程と設備

### OP10 鋼板の切断（素材）

鋼板を部品の形に切り出す。

- **設備**：[プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)、[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)
- **検査**：[材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)
- **管理ポイント**：寸法、切断面

### OP20 曲げ（鍛造）

側はりなどの部材を曲げて形をつくる。

- **設備**：[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)
- **検査**：—
- **管理ポイント**：曲げ角度

### OP30 溶接（組立）

治具で部材を位置決めし、ロボットと手溶接で側はり・横はりを溶接する。止端の形を整え、き裂の起点をなくす。

- **設備**：[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：溶込み、止端の形、ひずみ

### OP40 応力除去焼鈍（熱処理）

炉で全体を加熱し、溶接の残留応力を下げる。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：—
- **管理ポイント**：温度と保持時間

### OP50 機械加工（切削）

ばね・ブレーキ・モータの取付け座と穴を、大型のマシニングセンタで加工する。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)、[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：取付け座の位置、平面度

### OP60 塗装・最終検査（検査）

さび止めと上塗りを塗り、寸法と外観、溶接部の記録を確かめる。

- **設備**：[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：塗膜の厚さ、記録

## この部品で使う設備

加工・生産設備

- [プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)

検査・測定・試験機

- [材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

## 台車枠の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

---
出典：製造工程図鑑「台車枠の製造工程」https://ygms3208.github.io/parts/bogie-frame/（更新 2026-12-01、CC BY-NC 4.0）
