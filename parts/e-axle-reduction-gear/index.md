---
title: "e-Axle減速機ギヤの製造工程｜鍛造から研削まで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/e-axle-reduction-gear/
description: "e-Axle減速機ギヤは鍛造→切削→歯切り→熱処理→…の流れでつくられる。全7工程の内容と、使う工作機械・検査機、組織の均一性などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-11-25
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[電動化ユニット](https://ygms3208.github.io/systems/electrified-powertrain/)

# e-Axle減速機ギヤの製造工程

e-Axle減速機ギヤ

肌焼鋼（SCr420H・SCM420H）

（図：e-Axle減速機ギヤのイメージ（模式図））

- 工程：7
- 加工・生産設備：7
- 検査・測定：2
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV ×3

モータの高回転を減速してタイヤへ伝える。エンジンの音にかき消されないため、変速機以上に歯面精度とNVH対策が厳しい。

## 部位と断面

1. 1
**歯（歯面）**はすば歯。歯形・歯すじ誤差はJIS N4〜5級、研削・ホーニング仕上げ
2. 2
**歯底・歯元**曲げ疲労の起点。浸炭＋ショットピーニングで強化
3. 3
**内径スプライン**シャフトと結合。オーバーピン寸法を管理
4. 4
**端面**歯切り・研削の基準面。振れを管理
5. 5
**浸炭硬化層**有効硬化層0.6〜1.0mm、表面HRC58〜62

## かみ合いを3Dで見る

図をドラッグすると向きを変えられます。歯の形と、ピッチ円（点線）どうしがすべらずに転がる様子を、好きな角度から確かめてください。

## 7の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## e-Axle減速機ギヤの工程と設備

### OP10 鍛造・焼鈍（鍛造）

熱間鍛造し、等温焼鈍で組織を整える。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)、[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：—
- **管理ポイント**：組織の均一性

### OP20 旋削（切削）

ブランクを旋削する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：端面振れ

### OP30 歯切り（歯車）

ホブ切りする。

- **設備**：[ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)
- **検査**：—
- **管理ポイント**：歯形・歯すじ

### OP40 浸炭焼入れ（熱処理）

低ひずみのため真空浸炭が選ばれることが多い。

- **設備**：[真空浸炭炉](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)
- **検査**：—
- **管理ポイント**：ひずみ、硬化層

### OP50 内径・端面研削（研削）

基準部を研削する。

- **設備**：[内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)
- **検査**：—
- **管理ポイント**：同軸度

### OP60 歯面研削（歯車）

連続創成研削で仕上げ、歯面のねじれ（ツイスト）とうねりを抑える。

- **設備**：[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：歯面うねり（高次の騒音）、歯形・歯すじ誤差

### OP70 騒音検査（検査）

かみあい試験で騒音を全数判定する。

- **設備**：—
- **検査**：[歯車かみあい試験機](https://ygms3208.github.io/equipment/gear-rolling-tester/)
- **管理ポイント**：伝達誤差、騒音次数

## この部品で使う設備

加工・生産設備

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)

- [ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)

- [歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [真空浸炭炉](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

検査・測定・試験機

- [歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [歯車かみあい試験機](https://ygms3208.github.io/equipment/gear-rolling-tester/)

## e-Axle減速機ギヤの加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[ホブ盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)[内面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/internal-grinder/)[歯車研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)

---
出典：製造工程図鑑「e-Axle減速機ギヤの製造工程」https://ygms3208.github.io/parts/e-axle-reduction-gear/（更新 2026-11-25、CC BY-NC 4.0）
