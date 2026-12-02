---
title: "固定ピッチプロペラの製造工程｜鋳造から研削まで10工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/fixed-pitch-propeller/
description: "固定ピッチプロペラは鋳造→切削→研削の流れでつくられる。全10工程の内容と、使う工作機械・検査機、翼面の形と余肉などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用推進系](https://ygms3208.github.io/systems/marine-propulsion/)

# 固定ピッチプロペラの製造工程

固定ピッチプロペラ

ニッケルアルミ青銅（Cu-Al-Ni-Fe系）・マンガンアルミ青銅

（図：固定ピッチプロペラのイメージ（模式図））

- 工程：10
- 加工・生産設備：9
- 検査・測定：5
- 業界 舶用エンジン

翼とボス（中心の筒）を一体で鋳造したプロペラ。大型コンテナ船用では直径10m級・重さ100t超に達し、翼の厚さやピッチ（ねじれ）をmm単位で仕上げる。翼の形と表面の滑らかさが船の燃費を左右する。

## 10の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 固定ピッチプロペラの工程と設備

### OP10 鋳型の製作（鋳造）

翼の正面（圧力面）を下にして、回転する掻き板でらせん状の翼面を砂に写す方法や、模型を使う方法で、自硬性砂の大きな鋳型をつくる。

- **設備**：[自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：翼面の形と余肉、押湯・湯口の配置、鋳型の強度と乾燥

### OP20 溶解・注湯（鋳造）

銅合金を溶かして成分を調整し、複数の炉・取鍋から短時間で一気に注ぐ。

- **設備**：[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)
- **検査**：[溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)
- **管理ポイント**：化学成分（Al・Ni・Feの量）、注湯温度と速度、酸化物の巻き込み

### OP30 冷却・型ばらし・押湯切断（鋳造）

鋳型の中で数日かけて冷やし、砂を落として押湯・湯口を切断する。

- **設備**：[砂落とし・湯口切断機](https://ygms3208.github.io/equipment/shakeout-degating-machine/)
- **検査**：—
- **管理ポイント**：冷却速度（組織・残留応力）、割れ、鋳肌

### OP40 形状測定・けがき（検査）

翼の形と取り代を測り、加工の基準と削り量の配分を決める。

- **設備**：—
- **検査**：[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)、[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：取り代の配分、翼厚、鋳造欠陥の位置

### OP50 ボス穴（テーパ穴）の加工（切削）

プロペラを寝かせて大型の立形旋盤や横中ぐりで、軸をはめるテーパ穴とボスの端面を削る。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：テーパの角度と軸との当たり、端面の直角度、ボス穴と翼の位置関係

### OP60 翼面の5軸加工（切削）

大型の5軸加工機で、翼の正面・背面・前縁・後縁を設計どおりの形に削る。1個の加工に数日かかることもある。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：—
- **管理ポイント**：翼厚・ピッチの公差（ISO 484の等級）、前縁・後縁の形、加工時間

### OP70 研削・研磨（研削）

加工の跡を手持ちグラインダやロボットで研削・研磨し、翼面の粗さを整える。

- **設備**：[バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：表面粗さ（効率と騒音に影響）、前縁・後縁の形の崩れ、削りすぎ

### OP80 ピッチ・形状測定（検査）

各半径でのピッチ、翼厚、翼の輪郭を測り、等級ごとの公差に入っていることを記録する。

- **設備**：—
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)、[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)
- **管理ポイント**：局部・平均ピッチ、翼厚・輪郭、翼ごとの差

### OP90 静的バランス（検査）

軸を通して支え、どの位置でも回り出さないよう、重い側の翼の背面などを削って釣り合わせる。

- **設備**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **検査**：—
- **管理ポイント**：残留アンバランス（等級による）、修正位置と削り量

### OP100 浸透探傷・最終検査（検査）

翼の根元など重要な範囲を浸透探傷し、船級協会の立会で検査する。補修溶接をした場合は、材料や範囲に応じて応力除去を行う。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)
- **管理ポイント**：区域ごとの欠陥基準（翼根元が最も厳しい）、補修溶接の範囲、船級立会の記録

## この部品で使う設備

加工・生産設備

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [砂落とし・湯口切断機](https://ygms3208.github.io/equipment/shakeout-degating-machine/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)

検査・測定・試験機

- [レーザトラッカ ×3](https://ygms3208.github.io/equipment/laser-tracker/)

- [非接触3D測定機 ×2](https://ygms3208.github.io/equipment/optical-3d-scanner/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)

## 固定ピッチプロペラの加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

---
出典：製造工程図鑑「固定ピッチプロペラの製造工程」https://ygms3208.github.io/parts/fixed-pitch-propeller/（更新 2026-10-19、CC BY-NC 4.0）
