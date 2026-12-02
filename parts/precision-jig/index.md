---
title: "高精度治具の製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/precision-jig/
description: "部品を決まった位置に正確に固定して、加工や検査をするための道具。位置決めピンやブッシュの穴の位置を、焼入れした鋼にジグ研削でμm単位に仕上げる。1台ごとの受注生産で、治具の精度がそのまま部品の精度になる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-06
updated: 2026-11-08
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[治具・金型・成形ロール](https://ygms3208.github.io/systems/jigs-dies/)

# 高精度治具の製造工程

高精度治具（加工・検査治具）

工具鋼（SKD11・SKS3）・機械構造用鋼（S50C）・焼入れ鋼の基準ピン

（図：高精度治具（加工・検査治具）のイメージ（模式図））

- 工程：9
- 加工・生産設備：9
- 検査・測定：3
- 業界 機械要素・金型

部品を決まった位置に正確に固定して、加工や検査をするための道具。位置決めピンやブッシュの穴の位置を、焼入れした鋼にジグ研削でμm単位に仕上げる。1台ごとの受注生産で、治具の精度がそのまま部品の精度になる。

## つくり方の勘どころ

- 精度の目安: 部品の公差のおよそ1/3〜1/10の精度で治具をつくるのが一般的。部品の穴位置公差が±0.03mmなら、治具の穴位置は±0.005mm程度を目指す。
- 焼入れしてから仕上げる: 位置決めピンや当たり面が摩耗しないよう焼入れし、その後のひずみをジグ研削や平面研削で取り除いてから仕上げる。
- 3-2-1で位置を決める: 6つの自由度を、3点（面）・2点（線）・1点で過不足なく押さえる。押さえすぎると部品がひずみ、足りないと位置がばらつく。
- 測って保証する: 完成した治具は三次元測定機で全ての基準を測り、検査成績書を付けて納める。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 高精度治具（加工・検査治具）の工程と設備

### OP10 材料切断（素材）

板材・ブロック材を必要な大きさに切断する。後の熱処理と研削の取り代を見込んで寸法を決める。

- **設備**：[ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)
- **検査**：—
- **管理ポイント**：取り代の見込み

### OP20 荒加工（切削）

マシニングセンタで外形・ポケット・下穴を荒く削る。熱処理でひずむため、仕上げの取り代を残す。

- **設備**：[立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)
- **検査**：—
- **管理ポイント**：取り代の均一さ、削り残しによる応力の偏り

### OP30 熱処理（焼入れ焼戻し・応力除去）（熱処理）

工具鋼の部品は真空炉で焼入れ・焼戻しし、硬さを出す。焼入れしない部品も、荒加工でできたひずみを抜く応力除去焼鈍をしておく。

- **設備**：[真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)、[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さ（HRC58〜62など）、熱処理ひずみ

### OP40 平面研削（6面）（研削）

上下面と側面を研削し、直角と平行を出す。ここで仕上げた面が、すべての位置の基準になる。

- **設備**：[平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)
- **検査**：—
- **管理ポイント**：平面度・平行度・直角度

### OP50 仕上げ加工・穴加工（切削）

マシニングセンタで、ねじ穴・逃げ溝・クランプの取付け部などを仕上げる。精密な穴はジグ研削の取り代を残す。

- **設備**：[立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)、[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：—
- **管理ポイント**：ジグ研削の取り代

### OP60 ジグ研削（位置決め穴）（研削）

焼入れした状態で、位置決めピンやブッシュの穴を、位置・径・真円度ともにμm単位で研削する。温度を一定に保った部屋で行う。

- **設備**：[ジグ研削盤](https://ygms3208.github.io/equipment/jig-grinder/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：穴位置、穴径・真円度、室温の管理

### OP70 ワイヤ放電加工（切削）

焼入れ鋼の切り欠きや、複雑な形の当たり面を、ワイヤ放電で切り抜く。

- **設備**：[放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)
- **検査**：—
- **管理ポイント**：加工面の変質層、切り抜き後の変形

### OP80 組立・調整（組立）

位置決めピン・ブッシュを圧入し、クランプやストッパを取り付ける。実際の部品を載せて、当たりとクランプの動きを確かめながら調整する。

- **設備**：[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)
- **検査**：—
- **管理ポイント**：ピンの圧入による穴の変形、クランプの押さえ位置と力

### OP90 精度測定・検査成績書（検査）

三次元測定機で基準面・ピン・穴の位置をすべて測り、検査成績書にまとめる。必要なら実際の部品を加工・測定して確認する。

- **設備**：—
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：測定の温度条件、成績書の項目の網羅

## この部品で使う設備

加工・生産設備

- [ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)

- [立形マシニングセンタ ×2](https://ygms3208.github.io/equipment/vertical-machining-center/)

- [真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [ジグ研削盤](https://ygms3208.github.io/equipment/jig-grinder/)

- [放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)

- [圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)

検査・測定・試験機

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [三次元測定機 ×2](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

## 高精度治具（加工・検査治具）の加工法と工作機械を詳しく

[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[平面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/surface-grinder/)[放電加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/edm/)[立形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-machining-center/)

---
出典：製造工程図鑑「高精度治具の製造工程」https://ygms3208.github.io/parts/precision-jig/（更新 2026-11-08、CC BY-NC 4.0）
