---
title: "ガスタービン タービンディスクの製造工程｜鍛造から切削まで10工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/gas-turbine-disk/
description: "ガスタービンタービンディスクは鍛造→熱処理→切削→表面処理の流れでつくられる。全10工程の内容と、使う工作機械・検査機、化学成分などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[ガスタービン・ガスエンジン発電](https://ygms3208.github.io/systems/gas-turbine-gas-engine-power/)

# ガスタービン タービンディスクの製造工程

ガスタービン タービンディスク

Ni基超合金（718合金相当など）／耐熱低合金鋼（CrMoV・NiCrMoV系）

（図：ガスタービン タービンディスクのイメージ（模式図））

- 工程：10
- 加工・生産設備：10
- 検査・測定：6
- 業界 データセンター向け非常用発電

動翼を外周に植え込んで回る円板。中心の穴まわりに大きな遠心応力がかかるため、溶解・鍛造から清浄で均一な組織をつくり、全体を超音波探傷で保証する。外径0.5〜2m前後で、外周には動翼の根元がはまるファーツリー形の溝を数十本加工する。

## 10の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## ガスタービン タービンディスクの工程と設備

### OP10 溶解・鋼塊（素材）

Ni基合金は真空誘導溶解（VIM）でつくった電極を、エレクトロスラグ再溶解（ESR）や真空アーク再溶解（VAR）でもう一度溶かし、介在物と偏析の少ない鋼塊にする。鋼のディスクも、真空脱ガスや再溶解で清浄度を高める。

- **設備**：[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)
- **検査**：—
- **管理ポイント**：化学成分、介在物、偏析

### OP20 ビレット鍛造（鍛造）

鋼塊を加熱し、自由鍛造プレスで延ばしと据え込みを繰り返して組織を細かくし、丸いビレットにする。

- **設備**：[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：鍛造温度、鍛錬比、結晶粒度

### OP30 型鍛造（鍛造）

ビレットを切断して据え込み、大型の型鍛造プレスで円板の形にする。温度の範囲が狭いNi基合金では、型を加熱して温度を保つ恒温鍛造を使うこともある。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：鍛造温度・ひずみ速度、結晶粒度、取り代

### OP40 熱処理（熱処理）

Ni基合金は溶体化・時効処理、鋼は焼入れ焼戻しで強さと粘りを出す。ディスクの余肉などから取った試験片で、引張やクリープなどの材料試験を行う。

- **設備**：[溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)、[材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)
- **管理ポイント**：温度・保持時間、冷却速度、硬さ・引張強さ、残留応力

### OP50 探傷用の荒削り・超音波探傷（検査）

単純な形に荒削りした状態で、水浸の自動超音波探傷で全体を調べ、内部欠陥がないことを保証する。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：欠陥の大きさ・位置、ノイズ、探傷できない範囲

### OP60 仕上げ旋削（切削）

立形旋盤でボス・ウェブ・リムの形と、隣のディスクと合わさる面を削る。Ni基合金は削りにくく、セラミックや超硬の工具で、表面に傷んだ層を残さない条件で削る。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：寸法（数十μm級）、表面の加工変質層・残留応力、工具摩耗

### OP70 結合部・穴の加工（切削）

隣のディスクと結合する歯（カービックカップリング）や、タイボルト穴・冷却空気の穴を加工する。結合の方式は機種によって異なる。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)、[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)
- **検査**：—
- **管理ポイント**：穴の位置、カップリング歯の分割精度・当たり

### OP80 ファーツリー溝のブローチ加工（切削）

外周に動翼の根元がはまるファーツリー形の溝を、荒から仕上げまでの刃を並べたブローチで1本ずつ引き抜いて加工する。割出し台で回して数十本の溝を順に加工する。

- **設備**：[ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)
- **検査**：—
- **管理ポイント**：溝の形状（十数μm級）、溝の割出し、表面の加工変質層、ブローチの摩耗

### OP90 ショットピーニング（表面処理）

溝や穴の表面に圧縮残留応力を与えて、疲労き裂を出にくくする。

- **設備**：[ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)
- **検査**：—
- **管理ポイント**：アークハイト、カバレージ

### OP100 最終検査（検査）

寸法と溝の形状を測り、蛍光浸透探傷や渦流探傷で表面の割れを確かめる。

- **設備**：—
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)、[渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)
- **管理ポイント**：寸法、表面の割れ、加工変質層

## この部品で使う設備

加工・生産設備

- [立形旋盤 ×2](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)

- [ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)

- [ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)

- [自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)

検査・測定・試験機

- [超音波探傷装置 ×2](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)

## ガスタービン タービンディスクの加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)[歯車研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)

---
出典：製造工程図鑑「ガスタービン タービンディスクの製造工程」https://ygms3208.github.io/parts/gas-turbine-disk/（更新 2026-10-19、CC BY-NC 4.0）
