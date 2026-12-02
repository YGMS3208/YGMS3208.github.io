---
title: "シリンダフレーム（掃気室一体）の製造工程｜鋳造から切削まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/low-speed-engine-cylinder-frame/
description: "シリンダフレーム（掃気室一体）は鋳造→熱処理→切削の流れでつくられる。全9工程の内容と、使う工作機械・検査機、鋳型の強度・寸法などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用2ストローク低速主機](https://ygms3208.github.io/systems/marine-two-stroke-engine/)

# シリンダフレーム（掃気室一体）の製造工程

シリンダフレーム（掃気室一体）

ねずみ鋳鉄（片状黒鉛鋳鉄）／鋼板溶接構造

（図：シリンダフレーム（掃気室一体）のイメージ（模式図））

- 工程：9
- 加工・生産設備：9
- 検査・測定：6
- 業界 舶用エンジン

架構の上に載ってシリンダライナを収め、過給機から送られた掃気（燃焼用の空気）をライナ下部の掃気ポートへ導く掃気室を持つ部品。気筒ごとや数気筒ごとの大型鋳物をボルトでつなぐ方式と、溶接構造の方式がある。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## シリンダフレーム（掃気室一体）の工程と設備

### OP10 模型・造型（鋳造）

木型や発泡模型と、掃気室・ライナ穴をつくる大きな砂中子を用意し、フラン砂などの自硬性砂で大型の鋳型をつくる。

- **設備**：[自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)
- **検査**：—
- **管理ポイント**：鋳型の強度・寸法、中子の位置決めとガス抜き、塗型

### OP20 溶解・注湯（鋳造）

誘導炉などで溶かした鋳鉄を、成分と温度を確かめてから大型の取鍋で注ぐ。1個数t〜数十t。

- **設備**：[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)、[溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)
- **検査**：[溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)
- **管理ポイント**：化学成分、注湯温度と時間、接種の効果、引け巣・ガス欠陥

### OP30 冷却・型ばらし・湯口切断（鋳造）

鋳型の中で時間をかけて冷やした後（大物は数日）、砂を落として湯口・押湯を切断し、ブラストで表面を清掃する。

- **設備**：[砂落とし・湯口切断機](https://ygms3208.github.io/equipment/shakeout-degating-machine/)、[ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)
- **検査**：—
- **管理ポイント**：冷却時間（残留応力・割れ）、砂かみ、鋳肌

### OP40 焼鈍・鋳物検査（熱処理）

鋳造応力を除くため焼鈍することがある。外観・肉厚・硬さを調べ、取り代を確かめる。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)、[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：鋳造欠陥、肉厚、硬さ、取り代

### OP50 上下面の加工（切削）

架構と合わせる下面、シリンダカバーを受ける上面を加工する。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)
- **検査**：—
- **管理ポイント**：上下面の平行度、平面度、高さ寸法

### OP60 ライナ穴の加工（切削）

ライナを収める段付きの大径穴を、気筒ピッチを守って中ぐりする。フレームを寝かせて床上形横中ぐりで削るか、門形の立て主軸で削る。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)、[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)
- **検査**：—
- **管理ポイント**：穴径と上下の段の同軸度、気筒間ピッチ、穴と上面の直角度

### OP70 スタッド穴・開口部の加工（切削）

シリンダカバーを締めるスタッドのねじ穴、掃気室の開口部、点検口や配管の穴を加工する。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：ねじ穴の位置・深さ、合わせ面の平面度、開口部の寸法

### OP80 気密・水圧試験（検査）

掃気室や油・水の通路の漏れを、空気圧や水圧で確かめる（範囲は設計による）。

- **設備**：—
- **検査**：[水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：試験圧力と保持時間、漏れ・にじみ、鋳巣の発見

### OP90 寸法検査・清掃（検査）

ライナ穴の位置と全体寸法を測り、内部の砂・切粉を除いて防錆する。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：寸法記録、内部の清浄度（砂の残り）、防錆

## この部品で使う設備

加工・生産設備

- [門形マシニングセンタ ×2](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [横中ぐりフライス盤 ×2](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)

- [砂落とし・湯口切断機](https://ygms3208.github.io/equipment/shakeout-degating-machine/)

- [ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)

検査・測定・試験機

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)

- [レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)

- [水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)

## シリンダフレーム（掃気室一体）の加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

---
出典：製造工程図鑑「シリンダフレーム（掃気室一体）の製造工程」https://ygms3208.github.io/parts/low-speed-engine-cylinder-frame/（更新 2026-10-19、CC BY-NC 4.0）
