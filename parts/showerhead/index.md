---
title: "シャワーヘッドの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/showerhead/
description: "成膜やエッチングの装置で、ウエハの上から反応ガスを均一に吹き出す円板。直径0.5mm前後の小さな穴が数千個あいていて、穴の大きさがそろっていないと、膜の厚さやエッチングの深さがウエハの中でばらつく。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[半導体製造装置の部品](https://ygms3208.github.io/systems/semiconductor-equipment-parts/)

# シャワーヘッドの製造工程

シャワーヘッド（ガス分散板）

アルミ合金（A6061 など）・シリコン・ニッケル

（図：シャワーヘッド（ガス分散板）のイメージ（模式図））

- 工程：6
- 加工・生産設備：9
- 検査・測定：6
- 業界 ロボット・半導体製造装置

成膜やエッチングの装置で、ウエハの上から反応ガスを均一に吹き出す円板。直径0.5mm前後の小さな穴が数千個あいていて、穴の大きさがそろっていないと、膜の厚さやエッチングの深さがウエハの中でばらつく。

## つくり方の勘どころ

- 数千の小さな穴: 0.5mm前後の穴を数千個、深さと径をそろえてあける。小径ドリルの折損を監視し、穴のバリと入口の形をそろえる。
- 穴の径のそろい: 穴径のばらつきがガスの流れのばらつきになる。流量の分布を測って確かめる。
- 表面処理と粒子: プラズマに当たる面は陽極酸化などで保護する。処理の後、穴の中の粒子を洗い出す。
- 使い捨てに近い部品: プラズマで少しずつ削れるため、定期的に交換する。交換品の需要も大きい。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## シャワーヘッド（ガス分散板）の工程と設備

### OP10 素材の切断・旋削（切削）

厚板やブロックから円板を切り出し、外形と段を旋削する。

- **設備**：[ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)、[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：平面度

### OP20 小径の穴あけ（切削）

高速の主軸で、数千個の小さな穴をあける。工具の折損を監視し、決めた数で工具を替える。

- **設備**：[小型高速マシニングセンタ](https://ygms3208.github.io/equipment/compact-machining-center/)、[放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：穴径のばらつき、折損

### OP30 バリ取り・面の仕上げ（切削）

穴の入口と出口のバリを取り、ガスの出る面を仕上げる。

- **設備**：[バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)、[ラップ盤](https://ygms3208.github.io/equipment/lapping-machine/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：バリがないこと

### OP40 表面処理（表面処理）

陽極酸化や溶射でプラズマに強い膜をつける。

- **設備**：[めっき設備](https://ygms3208.github.io/equipment/plating-line/)、[溶射装置](https://ygms3208.github.io/equipment/thermal-spray-system/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：膜の厚さ

### OP50 精密洗浄（表面処理）

穴の中の粒子を、超音波と超純水で洗い出す。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)
- **管理ポイント**：粒子数

### OP60 流量の分布・漏れの試験（検査）

ガスを流して穴ごとの流量のそろいを確かめ、ヘリウムの漏れを確かめる。

- **設備**：—
- **検査**：[流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)、[ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)
- **管理ポイント**：流量の均一さ、漏れ量

## この部品で使う設備

加工・生産設備

- [ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [小型高速マシニングセンタ](https://ygms3208.github.io/equipment/compact-machining-center/)

- [放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)

- [バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)

- [ラップ盤](https://ygms3208.github.io/equipment/lapping-machine/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [溶射装置](https://ygms3208.github.io/equipment/thermal-spray-system/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

検査・測定・試験機

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)

- [流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)

- [ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)

## シャワーヘッド（ガス分散板）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[放電加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/edm/)

---
出典：製造工程図鑑「シャワーヘッドの製造工程」https://ygms3208.github.io/parts/showerhead/（更新 2026-12-01、CC BY-NC 4.0）
