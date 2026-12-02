---
title: "低速機関ピストン（クラウン・ピストン棒）の製造工程｜鍛造から研削まで11工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/low-speed-engine-piston/
description: "低速機関ピストン（クラウン・ピストン棒）は鍛造→熱処理→切削→表面処理→…の流れでつくられる。全11工程の内容と、使う工作機械・検査機、鍛造温度などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用2ストローク低速主機](https://ygms3208.github.io/systems/marine-two-stroke-engine/)

# 低速機関ピストン（クラウン・ピストン棒）の製造工程

低速機関ピストン（クラウン・ピストン棒）

クラウン：耐熱鋼（Cr-Mo系の鍛鋼）／スカート：鋳鉄／ピストン棒：鍛鋼

（図：低速機関ピストン（クラウン・ピストン棒）のイメージ（模式図））

- 工程：11
- 加工・生産設備：14
- 検査・測定：5
- 業界 舶用エンジン

燃焼圧を受けるピストンクラウン（冠）と短いスカート、クロスヘッドへつながる長いピストン棒からなる。クラウンは内側から油で冷やし、リング溝は硬化処理で摩耗を防ぐ。

## 11の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 低速機関ピストン（クラウン・ピストン棒）の工程と設備

### OP10 クラウンの鍛造（鍛造）

Cr-Mo系の耐熱鋼を加熱し、据込みや型鍛造で厚い円盤状の素材にする。

- **設備**：[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)
- **検査**：—
- **管理ポイント**：鍛造温度、鍛流線、内部欠陥

### OP20 焼入れ焼戻し（熱処理）

焼入れ焼戻しで高温での強度と靱性を出し、試験片で機械的性質を確かめる。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さ、機械的性質、組織の均一性

### OP30 超音波探傷（検査）

クラウン素材の内部欠陥を超音波で調べる。

- **設備**：—
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：欠陥の大きさ・位置、探傷範囲

### OP40 クラウンの旋削（切削）

立形旋盤で外形、燃焼面、リング溝、内側の冷却室を削る。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：燃焼面の形、リング溝の幅・平行度、肉厚

### OP50 冷却穴の加工（切削）

クラウンの内側から燃焼面の近くへ向けて、冷却油を通す穴を斜めに多数あける（冷却の方式は設計による）。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：穴底から燃焼面までの肉厚、穴の位置と角度、穴内のバリ

### OP60 リング溝の硬化処理（表面処理）

リング溝の面に硬質クロムめっきを施したり、高周波焼入れで硬くしたりして、リングとの摩耗を抑える（方法は設計による）。

- **設備**：[めっき設備](https://ygms3208.github.io/equipment/plating-line/)、[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)
- **検査**：—
- **管理ポイント**：めっき厚さ・密着、硬さ、溝寸法の維持

### OP70 燃焼面の肉盛り（表面処理）

高温腐食や焼損を防ぐため、燃焼面にNi基合金を肉盛りする設計もある。

- **設備**：[レーザクラッド装置](https://ygms3208.github.io/equipment/laser-cladding-system/)
- **検査**：[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)
- **管理ポイント**：肉盛り厚さ、割れ・ピンホール、母材との溶け込み（希釈）

### OP80 ピストン棒の鍛造・熱処理（鍛造）

長い丸棒を鍛造し、焼ならし・焼戻しなどで組織を整える。

- **設備**：[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)、[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：—
- **管理ポイント**：鍛錬比、曲がり、機械的性質

### OP90 ピストン棒の旋削・中心穴加工（切削）

大型旋盤で外径と両端のフランジを削り、冷却油を通す中心の深穴をBTA方式であける。

- **設備**：[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)、[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)
- **検査**：—
- **管理ポイント**：外径・真直度、深穴の曲がり、フランジ面の直角度

### OP100 ピストン棒の研削・仕上げ（研削）

ピストン棒が貫通するシール部（スタフィングボックス）を滑る外周を、表面硬化したうえで円筒研削と超仕上げで仕上げる（硬化の方法は設計による）。

- **設備**：[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)、[超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)
- **検査**：—
- **管理ポイント**：外径・真円度、表面粗さ（シールリングの寿命）、真直度

### OP110 組立・試験（組立）

クラウン、スカート、ピストン棒をボルトで組み、冷却油の通路に圧力をかけて漏れを確かめる。

- **設備**：[油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：ボルトの締付け力、冷却油路の漏れ、リング溝の寸法、全長

## この部品で使う設備

加工・生産設備

- [焼鈍・焼ならし炉 ×2](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [自由鍛造プレス（大型） ×2](https://ygms3208.github.io/equipment/open-die-forging-press/)

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [レーザクラッド装置](https://ygms3208.github.io/equipment/laser-cladding-system/)

- [大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)

検査・測定・試験機

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

## 低速機関ピストン（クラウン・ピストン棒）の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「低速機関ピストン（クラウン・ピストン棒）の製造工程」https://ygms3208.github.io/parts/low-speed-engine-piston/（更新 2026-10-19、CC BY-NC 4.0）
