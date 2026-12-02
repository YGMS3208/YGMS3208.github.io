---
title: "可変ピッチプロペラ（ハブ・翼・油圧機構）の製造工程｜鋳造から切削まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/controllable-pitch-propeller/
description: "可変ピッチプロペラ（ハブ・翼・油圧機構）は鋳造→熱処理→切削の流れでつくられる。全9工程の内容と、使う工作機械・検査機、鋳造欠陥などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用推進系](https://ygms3208.github.io/systems/marine-propulsion/)

# 可変ピッチプロペラ（ハブ・翼・油圧機構）の製造工程

可変ピッチプロペラ（ハブ・翼・油圧機構）

ハブ：鋳鋼・ステンレス鋳鋼・銅合金／翼：ニッケルアルミ青銅・ステンレス鋳鋼／内部機構：鍛鋼

（図：可変ピッチプロペラ（ハブ・翼・油圧機構）のイメージ（模式図））

- 工程：9
- 加工・生産設備：12
- 検査・測定：6
- 業界 舶用エンジン

翼の角度（ピッチ）を油圧で変え、機関の回転を一定のままでも前進から後進まで推力を調整できるプロペラ。ハブの中に油圧シリンダと翼を回す機構を持ち、プロペラ軸の中心穴を通して油を送る。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 可変ピッチプロペラ（ハブ・翼・油圧機構）の工程と設備

### OP10 ハブ・翼の鋳造（鋳造）

ハブ本体と翼を別々に鋳造する。翼は根元にハブへボルトで留めるフランジを持つ。

- **設備**：[自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)、[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)
- **検査**：—
- **管理ポイント**：鋳造欠陥、化学成分、フランジ部の健全性

### OP20 熱処理・鋳物検査（熱処理）

材料に応じて焼入れ焼戻しや応力除去を行い、内部と表面の欠陥を調べる。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)、[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)
- **管理ポイント**：機械的性質、内部・表面の欠陥、硬さ

### OP30 ハブの旋削（切削）

立形旋盤でハブの外形、端面、内部の油圧シリンダ部を削る。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：内径と端面の直角度、シリンダ部の径、肉厚

### OP40 翼取付け座の加工（切削）

ハブの周りに翼の数だけある取付け座と軸受部を、割出しテーブルで等しい角度に中ぐりする。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：翼座の等分角度、軸受穴の径・真円度、座面の直角度

### OP50 翼の加工（切削）

翼面を5軸機で削り、根元のフランジ面とボルト穴を仕上げる。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：—
- **管理ポイント**：翼面形状・ピッチ、フランジ面とボルト穴の位置、翼ごとの重量差

### OP60 内部機構部品の加工（切削）

サーボピストン、翼を回すクランクリングやヨーク、案内部品を加工し、油圧シリンダの内面を仕上げる。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)
- **検査**：—
- **管理ポイント**：油圧部の精度（漏れ）、すき間、作動部の硬さ

### OP70 組立（組立）

内部機構と翼をハブに組み込み、翼ボルトを決められた力で締める。

- **設備**：[油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)、[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：翼ボルトの締付け力、シールの組込み、機構の動き

### OP80 圧力・作動試験（検査）

ハブに油を満たして漏れを確かめ、油圧で翼を前進側から後進側まで動かして、角度と作動時間、角度検出器の値を確認する。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：翼角度の精度、作動時間、シールからの漏れ

### OP90 ピッチ・静バランスの確認（検査）

組み上げた状態で各翼のピッチと静バランスを確認する。

- **設備**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：翼間のピッチ差、残留アンバランス

## この部品で使う設備

加工・生産設備

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)

- [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)

- [油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

- [レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)

## 可変ピッチプロペラ（ハブ・翼・油圧機構）の加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)

---
出典：製造工程図鑑「可変ピッチプロペラ（ハブ・翼・油圧機構）の製造工程」https://ygms3208.github.io/parts/controllable-pitch-propeller/（更新 2026-10-19、CC BY-NC 4.0）
