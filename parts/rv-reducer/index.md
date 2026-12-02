---
title: "精密減速機の製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/rv-reducer/
description: "ロボットの関節で、モータの回転を百分の一前後に落として大きなトルクにする減速機。曲線（トロコイド）の歯形を持つ歯車が、ケースの内側のピンとかみ合って回る。歯形の研削、偏心したクランク軸の研削、すきまをそろえる選択組立で、がた（ロストモーション）を1分以下にする。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[産業用ロボットの部品](https://ygms3208.github.io/systems/robot-components/)

# 精密減速機の製造工程

精密減速機（RV形）

歯車・クランク軸：軸受鋼・肌焼鋼／ケース：鋳鉄・鋼

（図：精密減速機（RV形）のイメージ（模式図））

- 工程：7
- 加工・生産設備：9
- 検査・測定：7
- 業界 ロボット・半導体製造装置

ロボットの関節で、モータの回転を百分の一前後に落として大きなトルクにする減速機。曲線（トロコイド）の歯形を持つ歯車が、ケースの内側のピンとかみ合って回る。歯形の研削、偏心したクランク軸の研削、すきまをそろえる選択組立で、がた（ロストモーション）を1分以下にする。

## つくり方の勘どころ

- がたを1分以下に: ロボットの先端の位置は、関節の減速機のがたで決まる。歯形・ピン・クランク軸のすきまをμm単位でそろえる。
- 曲線の歯形: 歯車はトロコイド曲線の歯形。成形研削盤などで、歯形を砥石に写して研削する。
- 偏心したクランク軸: 偏心した軸部を研削で仕上げ、軸受が入る径と偏心量をμm単位で合わせる。
- 選択組立: 部品を寸法ごとに組分けし、すきまが目標に入る組み合わせで組み立てる。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 精密減速機（RV形）の工程と設備

### OP10 ケースの加工（切削）

ケースの内側にピンを入れる溝（穴）と、主軸受の座を削る。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：ピン溝のピッチ、軸受座の同軸度

### OP20 歯車（曲線板）の加工（切削）

歯車の素材を旋削し、クランク軸の穴と歯形を荒く削る。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)
- **検査**：—
- **管理ポイント**：穴の位置

### OP30 熱処理（熱処理）

歯車・クランク軸・ピンを焼入れして硬くし、焼戻しで安定させる。

- **設備**：[真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さ、変形

### OP40 歯形・穴の研削（研削）

トロコイド歯形を成形研削し、クランク軸の穴を内面研削する。

- **設備**：[成形研削盤](https://ygms3208.github.io/equipment/profile-grinder/)、[内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：歯形誤差、穴の位置

### OP50 クランク軸の研削（研削）

偏心した軸部と軸受座を研削で仕上げる。

- **設備**：[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：[シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)
- **管理ポイント**：偏心量、径

### OP60 選択組立（組立）

部品の寸法を測って組分けし、すきまが目標に入る組み合わせで組み立てる。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)
- **管理ポイント**：すきま、組分けの記録

### OP70 性能試験（検査）

ロストモーション・角度伝達誤差・起動トルク・温度上昇を測る。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)、[異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)
- **管理ポイント**：ロストモーション（1分以下が目安）、角度伝達誤差

## この部品で使う設備

加工・生産設備

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [内面研削盤 ×2](https://ygms3208.github.io/equipment/internal-grinder/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)

- [真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [成形研削盤](https://ygms3208.github.io/equipment/profile-grinder/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)

- [自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

- [異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)

## 精密減速機（RV形）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[内面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/internal-grinder/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[立形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-machining-center/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「精密減速機の製造工程」https://ygms3208.github.io/parts/rv-reducer/（更新 2026-12-01、CC BY-NC 4.0）
