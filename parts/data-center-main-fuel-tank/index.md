---
title: "データセンター用主燃料タンク・移送ポンプユニットの製造工程｜プレスから塗装まで12工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/data-center-main-fuel-tank/
description: "データセンター用主燃料タンク・移送ポンプユニットはプレス→接合→表面処理→塗装の流れでつくられる。全12工程の内容と、使う工作機械・検査機、切断寸法などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け電気・制御系](https://ygms3208.github.io/systems/data-center-power-distribution/)

# データセンター用主燃料タンク・移送ポンプユニットの製造工程

データセンター用主燃料タンク・移送ポンプユニット

鋼板（SS400）・ガラス繊維強化プラスチック（二重殻の外殻）・配管用炭素鋼鋼管・ポンプ

（図：データセンター用主燃料タンク・移送ポンプユニットのイメージ（模式図））

- 工程：12
- 加工・生産設備：8
- 検査・測定：9
- 業界 データセンター向け非常用発電

発電機を長時間（数十時間級）運転できるだけの燃料を蓄える、1基数十kL級のタンクと、各発電機セットのデイタンクへ燃料を送るポンプユニット。日本では、鋼製タンクをガラス繊維強化プラスチックで覆い、すき間で漏れを検知する二重殻タンクを地下に埋める例が多い。

## 12の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## データセンター用主燃料タンク・移送ポンプユニットの工程と設備

### OP10 鋼板の切断・開先（素材）

鋼板から胴板・鏡板・補強材を切り出し、溶接する縁に開先を付ける。

- **設備**：[プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)
- **検査**：[材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)
- **管理ポイント**：切断寸法、開先角度、ミルシートとの照合

### OP20 胴板のロール曲げ（プレス）

胴板をベンディングロールで直径2〜3m級の円筒に巻く。

- **設備**：[ベンディングロール（板曲げロール）](https://ygms3208.github.io/equipment/plate-bending-roll/)
- **検査**：—
- **管理ポイント**：真円度、継ぎ目の目違い

### OP30 胴・鏡板の溶接（接合）

円筒の長手継手と、円筒どうし・鏡板との周継手を溶接する。円筒をターニングロールで回しながら、サブマージアーク溶接で連続して溶接する。鏡板はプレスで成形したものを購入することが多い。

- **設備**：[サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)
- **検査**：—
- **管理ポイント**：溶込み、余盛りの高さ、溶接ひずみ

### OP40 ノズル・マンホールの取付け（接合）

給油口、送油口、戻り油口、通気管、液面計、点検用のマンホールの座を溶接する。

- **設備**：[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)
- **検査**：—
- **管理ポイント**：ノズルの位置・向き、溶込み、フランジ面の倒れ

### OP50 溶接部検査（検査）

突合せ継手の内部欠陥を放射線透過や超音波で、表面割れを磁粉探傷で調べる。

- **設備**：—
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：割れ、溶込み不良、ブローホール

### OP60 水圧・気密試験（検査）

危険物の規制に沿った圧力で水圧試験を行い、漏れと変形がないことを確かめる（行政の検査を受けて記録を残すことが多い）。

- **設備**：—
- **検査**：[水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：試験圧・保持時間、漏れ・変形、検査記録

### OP70 ブラスト・二重殻の被覆（表面処理）

鋼製タンクの外面をブラストし、漏れを検知するためのすき間（検知層）をとって、ガラス繊維強化プラスチックの外殻を積層する。

- **設備**：[ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)、[コーティング装置](https://ygms3208.github.io/equipment/coating-machine/)
- **検査**：—
- **管理ポイント**：検知層の連続性、外殻の厚さ・ピンホール、樹脂の硬化

### OP80 漏えい検知の試験（検査）

内殻と外殻のすき間を加圧または減圧し、圧力の変化で検知層が気密であることと、漏えい検知装置の警報が出ることを確かめる。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：検知層の気密、警報の発報

### OP90 移送ポンプユニットの組立（組立）

共通台に2台のポンプ（交互運転・予備）、ストレーナ、逆止弁、電動機、制御盤を載せ、配管でつなぐ。

- **設備**：[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)、[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：配管の芯（ポンプに無理な力をかけない）、フランジの締付け、電動機との芯出し

### OP100 配管の加圧試験（検査）

ポンプユニットの配管に圧力をかけて漏れを確かめる。

- **設備**：—
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：試験圧・保持時間、継手の漏れ

### OP110 ポンプユニットの運転試験（検査）

実際に油や試験液を流し、吐出量・圧力・騒音と、交互運転・故障時の予備機への切替を確かめる。

- **設備**：—
- **検査**：[流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)、[異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)
- **管理ポイント**：吐出量・吐出圧、予備機への切替動作、漏れ

### OP120 塗装・出荷（塗装）

ポンプユニットと地上部の機器を塗装し、出荷する。

- **設備**：[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：膜厚、塗り残し、配管の識別表示

## この部品で使う設備

加工・生産設備

- [アーク溶接機（半自動・TIG） ×2](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

- [ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)

- [コーティング装置](https://ygms3208.github.io/equipment/coating-machine/)

- [塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)

- [プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)

- [ベンディングロール（板曲げロール）](https://ygms3208.github.io/equipment/plate-bending-roll/)

検査・測定・試験機

- [リークテスタ ×2](https://ygms3208.github.io/equipment/leak-tester/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

- [流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)

- [異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)

- [水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)

## データセンター用主燃料タンク・移送ポンプユニットの加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車の塗装とは](https://ygms3208.github.io/methods/painting/)

---
出典：製造工程図鑑「データセンター用主燃料タンク・移送ポンプユニットの製造工程」https://ygms3208.github.io/parts/data-center-main-fuel-tank/（更新 2026-10-19、CC BY-NC 4.0）
