---
title: "旋回ベアリングの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/slewing-bearing/
description: "ショベルの上部を回す、直径1〜2m前後の大きな軸受。外輪か内輪に旋回用の歯車を一体でつくる。リングローリングでつくったリングを旋削し、歯を切り、玉が転がる軌道を高周波焼入れして仕上げる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[油圧・旋回・走行](https://ygms3208.github.io/systems/construction-hydraulics-drive/)

# 旋回ベアリングの製造工程

旋回ベアリング（旋回輪）

機械構造用炭素鋼・合金鋼（S48C・42CrMo4 など）

（図：旋回ベアリング（旋回輪）のイメージ（模式図））

- 工程：7
- 加工・生産設備：8
- 検査・測定：7
- 業界 建設機械・農業機械

ショベルの上部を回す、直径1〜2m前後の大きな軸受。外輪か内輪に旋回用の歯車を一体でつくる。リングローリングでつくったリングを旋削し、歯を切り、玉が転がる軌道を高周波焼入れして仕上げる。

## つくり方の勘どころ

- 軌道だけを硬く: リング全体ではなく、玉が転がる軌道を高周波焼入れする。リングを回しながら焼入れするため、始まりと終わりの重なる所に柔らかい部分（ソフトゾーン）ができる。
- ソフトゾーンの位置: 柔らかい部分には印を付け、荷重の小さい位置に来るように取り付ける。
- 大径の加工: 立形旋盤で内外径と軌道を削り、歯はホブ盤（外歯）や歯車形削り盤（内歯）で切る。
- 取付けボルトの穴: 数十本の取付けボルト穴の位置精度が、取付け面のゆがみと寿命に効く。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 旋回ベアリング（旋回輪）の工程と設備

### OP10 リングローリング（鍛造）

加熱した素材に穴をあけ、ロールで広げてリングにする。鍛流線が円周に沿い、強いリングになる。

- **設備**：[リングローリングミル](https://ygms3208.github.io/equipment/ring-rolling-mill/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：寸法の取り代、内部欠陥

### OP20 焼ならし・調質（熱処理）

組織をそろえ、必要な強さに調質する。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さのばらつき

### OP30 旋削（切削）

内外径・端面・軌道を、焼入れ後の仕上げ代を残して削る。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：平面度、軌道の形

### OP40 歯切り（歯車）

外歯はホブ盤、内歯は歯車形削り盤で歯を切る。

- **設備**：[ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)、[ギヤシェーパ（歯車形削り盤）](https://ygms3208.github.io/equipment/gear-shaping-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：歯形、ピッチ誤差

### OP50 軌道の高周波焼入れ（熱処理）

リングを回しながら軌道を高周波で加熱し、すぐに冷やして硬くする。始まりと終わりの重なる所（ソフトゾーン）に印を付ける。

- **設備**：[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：硬化層深さ、焼割れ、ソフトゾーンの位置

### OP60 軌道の仕上げ・穴あけ（研削）

焼入れした軌道を削り（硬削り）または研削で仕上げ、取付けボルト穴をあける。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)、[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：軌道の寸法、穴位置

### OP70 組立・検査（組立）

玉・スペーサ・シールを入れて組み立て、回転のトルクとすきまを確かめる。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)、[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)
- **管理ポイント**：回転トルク、すきま

## この部品で使う設備

加工・生産設備

- [リングローリングミル](https://ygms3208.github.io/equipment/ring-rolling-mill/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [立形旋盤 ×2](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)

- [ギヤシェーパ（歯車形削り盤）](https://ygms3208.github.io/equipment/gear-shaping-machine/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

検査・測定・試験機

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [硬さ試験機 ×2](https://ygms3208.github.io/equipment/hardness-tester/)

- [三次元測定機 ×2](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

## 旋回ベアリング（旋回輪）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[ホブ盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

---
出典：製造工程図鑑「旋回ベアリングの製造工程」https://ygms3208.github.io/parts/slewing-bearing/（更新 2026-12-01、CC BY-NC 4.0）
