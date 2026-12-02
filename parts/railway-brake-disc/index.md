---
title: "ブレーキディスクの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/railway-brake-disc/
description: "車輪や車軸に取り付け、ライニングを押し当てて止める円板。中に放射状のフィン（冷却の羽根）があり、回るときに空気を流して冷やす。高速から止めるときは数百℃まで熱くなるため、熱による割れに強い材料と、そりの少ない仕上げが要る。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[台車・輪軸](https://ygms3208.github.io/systems/railway-running-gear/)

# ブレーキディスクの製造工程

ブレーキディスク（鉄道車両）

鍛鋼・鋳鋼（高速車両）、鋳鉄

（図：ブレーキディスク（鉄道車両）のイメージ（模式図））

- 工程：6
- 加工・生産設備：8
- 検査・測定：7
- 業界 鉄道車両

車輪や車軸に取り付け、ライニングを押し当てて止める円板。中に放射状のフィン（冷却の羽根）があり、回るときに空気を流して冷やす。高速から止めるときは数百℃まで熱くなるため、熱による割れに強い材料と、そりの少ない仕上げが要る。

## つくり方の勘どころ

- 熱による割れ: 急に加熱・冷却を繰り返すと、表面に細かな割れ（ヒートクラック）が出る。材料と熱処理で割れに強くし、点検で長さを管理する。
- 面の振れ: 摩擦面の振れや厚さのばらつきは、ブレーキの振動と片減りの原因になる。両面を同時に仕上げて平行を出す。
- フィンの形: 冷却のフィンは鋳造か鍛造でつくり、削らない面が多い。湯流れや欠肉を外観で確かめる。
- 取付けボルト: 車輪の両側から挟んでボルトで締める形が多い。締付け力の管理が外れ止めになる。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## ブレーキディスク（鉄道車両）の工程と設備

### OP10 鋳造・鍛造（素材）

フィンのついた円板を鋳造（または鍛造）する。

- **設備**：[自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)、[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：欠肉、内部欠陥

### OP20 熱処理（熱処理）

焼入れ・焼戻しで、熱割れに強い組織と硬さにする。

- **設備**：[連続焼入れ炉](https://ygms3208.github.io/equipment/continuous-hardening-furnace/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さ

### OP30 摩擦面・内径の旋削（切削）

両側の摩擦面と内径、取付け面を旋削する。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：厚さ、平行

### OP40 取付け穴の加工・両面の研削（研削）

取付けボルトの穴をあけ、摩擦面を両頭研削盤で両面同時に仕上げる。

- **設備**：[立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)、[両頭平面研削盤](https://ygms3208.github.io/equipment/double-disc-grinder/)
- **検査**：[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)
- **管理ポイント**：面の振れ、厚さのばらつき

### OP50 検査（検査）

割れと寸法を確かめ、釣合いを取る。

- **設備**：—
- **検査**：[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)、[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)、[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：割れ、アンバランス

### OP60 取付け・試験（組立）

車輪や車軸に取り付けてボルトを締め、ブレーキ試験で止まる力と温度を確かめる（開発時）。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：[荷重試験機](https://ygms3208.github.io/equipment/load-testing-machine/)
- **管理ポイント**：締付け、温度上昇

## この部品で使う設備

加工・生産設備

- [自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [連続焼入れ炉](https://ygms3208.github.io/equipment/continuous-hardening-furnace/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)

- [両頭平面研削盤](https://ygms3208.github.io/equipment/double-disc-grinder/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

検査・測定・試験機

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [荷重試験機](https://ygms3208.github.io/equipment/load-testing-machine/)

## ブレーキディスク（鉄道車両）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[立形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-machining-center/)

---
出典：製造工程図鑑「ブレーキディスクの製造工程」https://ygms3208.github.io/parts/railway-brake-disc/（更新 2026-12-01、CC BY-NC 4.0）
