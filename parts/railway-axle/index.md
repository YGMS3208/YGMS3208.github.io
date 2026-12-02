---
title: "鉄道車軸の製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/railway-axle/
description: "左右の車輪をつなぎ、車両の重さを軸受で受ける車軸。鍛造した鋼を熱処理・旋削し、新幹線などでは表面を高周波焼入れして疲労強度を高める。車輪座・軸受座を研削で仕上げ、全数探傷のあと、車輪を圧入して輪軸にする。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[台車・輪軸](https://ygms3208.github.io/systems/railway-running-gear/)

# 鉄道車軸の製造工程

鉄道車軸・輪軸

車軸用炭素鋼

（図：鉄道車軸・輪軸のイメージ（模式図））

- 工程：7
- 加工・生産設備：8
- 検査・測定：6
- 業界 鉄道車両

左右の車輪をつなぎ、車両の重さを軸受で受ける車軸。鍛造した鋼を熱処理・旋削し、新幹線などでは表面を高周波焼入れして疲労強度を高める。車輪座・軸受座を研削で仕上げ、全数探傷のあと、車輪を圧入して輪軸にする。

## つくり方の勘どころ

- 疲労との戦い: 車軸は1回転ごとに曲げられる。表面の小さな傷や圧入部の端から疲労き裂が始まるため、表面の仕上げと高周波焼入れで疲労強度を上げる。
- 圧入の力を記録: 車輪を圧入するときの力と変位を記録し、決められた範囲の曲線になることで、締結が確かであることを保証する。
- 使用中の探傷: 鉄道会社は決められた走行距離ごとに車軸を超音波探傷し、き裂がないことを確かめる。
- 記録の追跡: 1本ごとに番号を刻印し、材料から組立・検査・使用までを追えるようにする。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 鉄道車軸・輪軸の工程と設備

### OP10 鍛造（鍛造）

鋼片を鍛造して、太い車輪座と細い中央部を持つ車軸の形に近づける。

- **設備**：[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：内部欠陥、取り代

### OP20 熱処理（熱処理）

焼ならし、または焼入れ焼戻しで、組織と強さを整える。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)、[材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)
- **管理ポイント**：強さ、組織

### OP30 旋削（切削）

センタ穴をあけ、軸受座・車輪座・中央部を旋削する。段の丸み（R）は疲労に効くため、図面どおりに滑らかにつなぐ。

- **設備**：[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)
- **検査**：[シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)
- **管理ポイント**：段の丸み、外径

### OP40 高周波焼入れ（熱処理）

新幹線などの車軸は、表面を高周波焼入れして圧縮の残留応力と硬さを与え、疲労強度を高める。

- **設備**：[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬化層深さ、曲がり

### OP50 研削（研削）

車輪座・軸受座・歯車座を研削で仕上げ、圧入しろと面粗さを合わせる。

- **設備**：[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：[シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)、[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：圧入しろ、面粗さ

### OP60 非破壊検査（検査）

超音波探傷と磁粉探傷で、内部と表面のきずを全数確かめる。

- **設備**：—
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：きずの有無

### OP70 輪軸の組立（圧入）（組立）

車輪・駆動用の歯車・軸受を車軸に圧入する。圧入の力と変位の曲線を記録し、決められた範囲に入っていることを確かめる。

- **設備**：[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)、[誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)
- **検査**：[シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)
- **管理ポイント**：圧入の力の曲線、車輪の内面距離

## この部品で使う設備

加工・生産設備

- [自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)

- [誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)

検査・測定・試験機

- [超音波探傷装置 ×2](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [硬さ試験機 ×2](https://ygms3208.github.io/equipment/hardness-tester/)

- [材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)

- [シャフト形状測定機 ×3](https://ygms3208.github.io/equipment/shaft-measuring-machine/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

## 鉄道車軸・輪軸の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「鉄道車軸の製造工程」https://ygms3208.github.io/parts/railway-axle/（更新 2026-12-01、CC BY-NC 4.0）
