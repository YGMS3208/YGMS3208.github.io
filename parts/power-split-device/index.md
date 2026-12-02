---
title: "動力分割機構（遊星歯車）の製造工程｜鍛造から歯切りまで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/power-split-device/
description: "動力分割機構（遊星歯車）は鍛造→切削→歯切り→熱処理の流れでつくられる。全8工程の内容と、使う工作機械・検査機、真円度などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[電動化ユニット](https://ygms3208.github.io/systems/electrified-powertrain/)

# 動力分割機構（遊星歯車）の製造工程

動力分割機構（遊星歯車）

肌焼鋼（SCr420H・SCM420H）・焼結合金（キャリア）

（図：動力分割機構（遊星歯車）のイメージ（模式図））

- 工程：8
- 加工・生産設備：11
- 検査・測定：4
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

ハイブリッドのトランスアクスルで、エンジン・発電機・モータの回転を分けて合わせる遊星歯車。内歯のリングギヤ、中心のサンギヤ、その周りを回るピニオンをキャリアで束ねる。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 動力分割機構（遊星歯車）の工程と設備

### OP10 リングギヤ素材（鍛造）

リングローリングで継ぎ目のないリング素材をつくる。

- **設備**：[リングローリングミル](https://ygms3208.github.io/equipment/ring-rolling-mill/)
- **検査**：—
- **管理ポイント**：真円度、肉厚

### OP20 旋削（切削）

リング・サン・ピニオンの素材を旋削し、歯切りの基準面をつくる。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：端面振れ、内外径

### OP30 リングギヤ内歯の歯切り（歯車）

リングギヤの内歯をスカイビングやヘリカルブローチで加工する。

- **設備**：[ギヤスカイビング盤](https://ygms3208.github.io/equipment/gear-skiving-machine/)、[ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：歯形、歯すじ、ピッチ誤差

### OP40 サンギヤ・ピニオンの歯切り（歯車）

小さなサンギヤとピニオンをホブ切りする。

- **設備**：[ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)
- **検査**：—
- **管理ポイント**：歯厚、ピッチ誤差

### OP50 浸炭焼入れ（熱処理）

真空浸炭でひずみを抑えて焼き入れる。

- **設備**：[真空浸炭炉](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：有効硬化層、ひずみ

### OP60 歯面仕上げ（歯車）

ピニオンとサンは歯面研削、リングギヤはホーニングで仕上げる。

- **設備**：[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)、[ギヤホーニング盤](https://ygms3208.github.io/equipment/gear-honing-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：歯面粗さ、歯形修整量

### OP70 キャリア加工・組立（組立）

焼結または鍛造のキャリアにピニオン軸穴を加工し、ピニオン・針状ころ・ワッシャを組み付ける。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：軸穴の位置（かみ合いを決める）、部品の組付け忘れ

### OP80 回転・騒音試験（検査）

組み立てた遊星歯車を回し、騒音とがたを確認する。

- **設備**：—
- **検査**：[歯車かみあい試験機](https://ygms3208.github.io/equipment/gear-rolling-tester/)
- **管理ポイント**：騒音、回転トルク

## この部品で使う設備

加工・生産設備

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)

- [ギヤスカイビング盤](https://ygms3208.github.io/equipment/gear-skiving-machine/)

- [歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)

- [ギヤホーニング盤](https://ygms3208.github.io/equipment/gear-honing-machine/)

- [ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)

- [リングローリングミル](https://ygms3208.github.io/equipment/ring-rolling-mill/)

- [真空浸炭炉](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

検査・測定・試験機

- [歯車測定機 ×2](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [歯車かみあい試験機](https://ygms3208.github.io/equipment/gear-rolling-tester/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

## 動力分割機構（遊星歯車）の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[ギヤスカイビング盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-skiving-machine/)[ホブ盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)[歯車研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)

---
出典：製造工程図鑑「動力分割機構（遊星歯車）の製造工程」https://ygms3208.github.io/parts/power-split-device/（更新 2026-10-19、CC BY-NC 4.0）
