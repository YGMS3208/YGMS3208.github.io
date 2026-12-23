---
title: "油圧ポンプの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/hydraulic-pump-block/
description: "エンジンの回転で油を高圧（35MPa 前後）で送り出す、油圧ショベルの心臓部。円周に並んだ9本前後のピストンが、傾いた斜板に沿って往復して油を吸い・吐く。シリンダの穴とピストンのすき間は10μm前後で、摺動面の平面度と清浄度が性能と寿命を決める。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[油圧・旋回・走行](https://ygms3208.github.io/systems/construction-hydraulics-drive/)

# 油圧ポンプの製造工程

油圧ポンプ（斜板式ピストンポンプ）

鋳鉄・鍛鋼（シリンダブロック）、浸炭鋼（ピストン）、銅合金（摺動面）

（図：油圧ポンプ（斜板式ピストンポンプ）のイメージ（模式図））

- 工程：6
- 加工・生産設備：12
- 検査・測定：8
- 業界 建設機械・農業機械

エンジンの回転で油を高圧（35MPa 前後）で送り出す、油圧ショベルの心臓部。円周に並んだ9本前後のピストンが、傾いた斜板に沿って往復して油を吸い・吐く。シリンダの穴とピストンのすき間は10μm前後で、摺動面の平面度と清浄度が性能と寿命を決める。

## つくり方の勘どころ

- すき間10μm前後: ピストンとシリンダ穴のすき間が大きいと油が漏れて効率が落ち、小さいと焼き付く。穴をホーニングで仕上げ、ピストンと組み合わせて選ぶ。
- 摺動面の平面度: シリンダブロックと弁板の面は、ラッピングで平面度1μm前後に仕上げ、油の膜で浮かせて回す。
- 穴の位置と平行: 9本の穴の位置と、回転軸との平行がずれると、ピストンが穴の中で傾いて摩耗する。
- 清浄度: 加工のバリや切りくずが1つ残るだけで、摺動面に傷がつく。洗浄と清浄度の測定が品質の要。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 油圧ポンプ（斜板式ピストンポンプ）の工程と設備

### OP10 鋳造・鍛造（素材）

シリンダブロックは鋳鉄の鋳造か鍛鋼、ピストンは棒材から。素材の段階で内部の巣を確かめる。

- **設備**：[生型造型機（砂型造型ライン）](https://ygms3208.github.io/equipment/green-sand-molding-line/)、[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：巣・介在物

### OP20 ブロックの旋削・穴あけ（切削）

外形・中心のスプライン穴・端面を削り、円周上にピストン穴をあけて中ぐりする。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：穴の位置、穴と軸の平行

### OP30 ピストンの加工・熱処理（熱処理）

ピストンを削り、浸炭焼入れで表面を硬くしてから、外径をセンタレス研削で仕上げる。

- **設備**：[自動旋盤（主軸移動形）](https://ygms3208.github.io/equipment/swiss-type-lathe/)、[浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)、[センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：外径、硬さ

### OP40 穴のホーニング・摺動面のラッピング（研削）

ピストン穴をホーニングで真円・円筒に仕上げ、弁板と当たる摺動面をラッピングで平らにする。

- **設備**：[ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)、[ラップ盤](https://ygms3208.github.io/equipment/lapping-machine/)
- **検査**：[インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)、[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：穴径・円筒度、平面度1μm前後

### OP50 洗浄・選択組立（組立）

部品を洗浄して清浄度を測り、穴径とピストン径を組み合わせて、すき間がそろうように組み立てる。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)、[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)
- **管理ポイント**：すき間、残留粒子

### OP60 性能試験（検査）

回転数と圧力を変えて、吐出量・効率・漏れ・音を測る。

- **設備**：—
- **検査**：[流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)、[異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)
- **管理ポイント**：容積効率、漏れ量、音

## この部品で使う設備

加工・生産設備

- [生型造型機（砂型造型ライン）](https://ygms3208.github.io/equipment/green-sand-molding-line/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)

- [自動旋盤（主軸移動形）](https://ygms3208.github.io/equipment/swiss-type-lathe/)

- [浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)

- [センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)

- [ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)

- [ラップ盤](https://ygms3208.github.io/equipment/lapping-machine/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

検査・測定・試験機

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)

- [流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)

- [異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)

## 油圧ポンプ（斜板式ピストンポンプ）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[主軸移動形自動旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/swiss-type-lathe/)[センタレス研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/centerless-grinder/)

---
出典：製造工程図鑑「油圧ポンプの製造工程」https://ygms3208.github.io/parts/hydraulic-pump-block/（更新 2026-12-01、CC BY-NC 4.0）
