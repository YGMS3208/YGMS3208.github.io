---
title: "静電チャックの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/electrostatic-chuck/
description: "エッチングや成膜の装置で、ウエハを電気の力で吸い付けて保持し、温度をそろえる台。セラミックの円板の中に電極を埋め込み、表面には小さな突起（エンボス）と、ウエハの裏に熱を伝えるガスを流す溝がある。下のアルミの冷却板とは、接着でつなぐ。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[半導体製造装置の部品](https://ygms3208.github.io/systems/semiconductor-equipment-parts/)

# 静電チャックの製造工程

静電チャック

アルミナ・窒化アルミのセラミックス、アルミの冷却板

（図：静電チャックのイメージ（模式図））

- 工程：6
- 加工・生産設備：10
- 検査・測定：7
- 業界 ロボット・半導体製造装置

エッチングや成膜の装置で、ウエハを電気の力で吸い付けて保持し、温度をそろえる台。セラミックの円板の中に電極を埋め込み、表面には小さな突起（エンボス）と、ウエハの裏に熱を伝えるガスを流す溝がある。下のアルミの冷却板とは、接着でつなぐ。

## つくり方の勘どころ

- 平面度と突起の高さ: ウエハを均一に冷やすため、表面の平面度は数μm、突起の高さは十数μm前後（目安）でそろえる。
- セラミックは研削・ラップで: 焼き固めたセラミックは硬く割れやすい。ダイヤモンド砥石で研削し、ラッピングで平らにする。
- ガスの穴と溝: 熱を伝えるヘリウムを流す細い穴と溝を、レーザや超音波で加工する。
- 粒子とヘリウムの漏れ: わずかな粒子がウエハを汚す。洗浄と粒子の検査、ガスの漏れの試験を全数で行う。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 静電チャックの工程と設備

### OP10 成形・焼成（素材）

セラミックの粉を成形して電極を挟み、高温で焼き固める。

- **設備**：[粉末成形プレス](https://ygms3208.github.io/equipment/powder-compacting-press/)、[セラミック焼成炉](https://ygms3208.github.io/equipment/ceramic-firing-kiln/)
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)
- **管理ポイント**：密度、電極の位置

### OP20 平面の研削（研削）

上下の面を平面研削盤で研削する。

- **設備**：[平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：厚さ、平行

### OP30 ガス穴・溝・突起の加工（切削）

ガスの穴と溝、表面の突起を加工する。

- **設備**：[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)、[超音波カッタ・ウォータジェット](https://ygms3208.github.io/equipment/ultrasonic-waterjet-cutter/)
- **検査**：[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)
- **管理ポイント**：突起の高さ、穴の位置

### OP40 ラッピング（研削）

ラッピングで表面の平面度を数μmに仕上げる。

- **設備**：[ラップ盤](https://ygms3208.github.io/equipment/lapping-machine/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：平面度

### OP50 冷却板との接着（組立）

アルミの冷却板（溝を削り、溶接で流路にふたをしたもの）と接着する。

- **設備**：[立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)、[摩擦攪拌接合機（FSW）](https://ygms3208.github.io/equipment/friction-stir-welding-machine/)、[ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/equipment/resin-dispensing-system/)
- **検査**：—
- **管理ポイント**：接着の厚さ、流路の漏れ

### OP60 洗浄・特性の試験（検査）

超純水で洗浄し、吸着の力・電気の特性・ヘリウムの漏れを確かめる。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)、[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)、[清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)
- **管理ポイント**：吸着の力、粒子数、漏れ

## この部品で使う設備

加工・生産設備

- [粉末成形プレス](https://ygms3208.github.io/equipment/powder-compacting-press/)

- [セラミック焼成炉](https://ygms3208.github.io/equipment/ceramic-firing-kiln/)

- [平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [超音波カッタ・ウォータジェット](https://ygms3208.github.io/equipment/ultrasonic-waterjet-cutter/)

- [ラップ盤](https://ygms3208.github.io/equipment/lapping-machine/)

- [立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)

- [摩擦攪拌接合機（FSW）](https://ygms3208.github.io/equipment/friction-stir-welding-machine/)

- [ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/equipment/resin-dispensing-system/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

検査・測定・試験機

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

- [清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)

## 静電チャックの加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[平面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/surface-grinder/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)[立形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-machining-center/)

---
出典：製造工程図鑑「静電チャックの製造工程」https://ygms3208.github.io/parts/electrostatic-chuck/（更新 2026-12-01、CC BY-NC 4.0）
