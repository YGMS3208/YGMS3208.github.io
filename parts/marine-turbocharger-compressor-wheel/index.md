---
title: "舶用過給機コンプレッサ羽根車の製造工程｜鍛造から切削まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/
description: "舶用過給機コンプレッサ羽根車は鍛造→熱処理→切削の流れでつくられる。全8工程の内容と、使う工作機械・検査機、鍛造比などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[大型過給機・燃料噴射・排ガス処理](https://ygms3208.github.io/systems/large-engine-turbo-injection-aftertreatment/)

# 舶用過給機コンプレッサ羽根車の製造工程

舶用過給機コンプレッサ羽根車

耐熱アルミ合金（鍛造）・チタン合金

（図：舶用過給機コンプレッサ羽根車のイメージ（模式図））

- 工程：8
- 加工・生産設備：7
- 検査・測定：6
- 業界 舶用エンジン

吸い込んだ空気を外周へ押し出して圧縮し、機関に送り込む羽根車。主翼の間に短い翼（スプリッタ）を持つ複雑な3次元形状を、鍛造素材から5軸加工で削り出す。圧力比の高い機種ではチタン合金も使い、外径は数百mm〜1m級。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 舶用過給機コンプレッサ羽根車の工程と設備

### OP10 素材鍛造（鍛造）

アルミ合金の鋳塊を加熱して据え込み・型鍛造し、羽根車の外形に近い円盤状の素材にする。

- **設備**：[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)
- **検査**：—
- **管理ポイント**：鍛造比、内部欠陥、鍛流線

### OP20 熱処理（熱処理）

溶体化処理して急冷し、時効処理で強度を出す。

- **設備**：[溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：溶体化温度、焼入れまでの時間、時効条件、硬さ

### OP30 超音波探傷（検査）

素材の内部に割れや介在物がないか、超音波で全体を調べる。

- **設備**：—
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：内部欠陥の大きさと位置、探傷の感度、探傷できない範囲（表面近く）

### OP40 ブランクの旋削（切削）

外形・ボス穴・背面を旋削し、5軸加工の基準をつくる。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：ボス穴の径と真円度、背面の振れ、5軸加工の基準面

### OP50 翼の5軸加工（切削）

主翼とスプリッタの間の流路を、ボールエンドミルやテーパボールエンドミルで同時5軸加工して削り出す。翼の先端は数mmと薄く、削る順序と工具の当て方でびびりと変形を抑える。1個に数十時間かかることもある。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：—
- **管理ポイント**：翼厚と翼形状、表面粗さ、びびり、加工時間

### OP60 ボス穴仕上げ・翼縁の仕上げ（切削）

軸がはまるボス穴と端面を仕上げ、翼の縁のバリを取って前縁の形を整える。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)
- **検査**：—
- **管理ポイント**：ボス穴の寸法、前縁の形、バリの残り

### OP70 翼形状の測定（検査）

翼の形と厚さを多数の点で測り、設計値と比べる。

- **設備**：—
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)
- **管理ポイント**：翼形状の誤差、翼厚、流路の幅

### OP80 過回転試験・バランス（検査）

定格を上回る回転数で回してボス穴の広がりや変形がないことを確かめ、蛍光浸透探傷で割れを調べてから、不つり合いを削って修正する。

- **設備**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **検査**：[スピン試験装置](https://ygms3208.github.io/equipment/spin-test-rig/)、[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)
- **管理ポイント**：過回転後の寸法変化（ボス穴の広がり）、表面割れ、残留アンバランス

## この部品で使う設備

加工・生産設備

- [NC旋盤 ×2](https://ygms3208.github.io/equipment/cnc-lathe/)

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)

- [溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)

- [バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)

- [自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [スピン試験装置](https://ygms3208.github.io/equipment/spin-test-rig/)

## 舶用過給機コンプレッサ羽根車の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

---
出典：製造工程図鑑「舶用過給機コンプレッサ羽根車の製造工程」https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/（更新 2026-10-19、CC BY-NC 4.0）
