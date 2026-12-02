---
title: "発電機セット燃料デイタンク（小出槽）の製造工程｜プレスから塗装まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/genset-fuel-day-tank/
description: "発電機セット燃料デイタンク（小出槽）はプレス→接合→表面処理→塗装の流れでつくられる。全8工程の内容と、使う工作機械・検査機、寸法などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け発電機セット](https://ygms3208.github.io/systems/data-center-generator-set/)

# 発電機セット燃料デイタンク（小出槽）の製造工程

発電機セット燃料デイタンク（小出槽）

鋼板（SS400）・ステンレス鋼

（図：発電機セット燃料デイタンク（小出槽）のイメージ（模式図））

- 工程：8
- 加工・生産設備：8
- 検査・測定：4
- 業界 データセンター向け非常用発電

主燃料タンクから送られた燃料（軽油など）を蓄え、機関に直接供給する数百L〜2,000L程度の中間タンク。液面計とフロートスイッチで移送ポンプを自動運転し、漏れた油を受ける防油堤を持つ。容量は、燃料の種類ごとに決まる消防法の指定数量との関係を考えて決めることが多い。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 発電機セット燃料デイタンク（小出槽）の工程と設備

### OP10 板材切断（素材）

鋼板をレーザやシャーで切断し、ノズル穴をあける。

- **設備**：[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)
- **検査**：—
- **管理ポイント**：寸法、穴位置、切断面の酸化

### OP20 曲げ（プレス）

胴板をプレスブレーキで曲げて箱形にする。円筒形のタンクはベンディングロールで巻く。

- **設備**：[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)、[ベンディングロール（板曲げロール）](https://ygms3208.github.io/equipment/plate-bending-roll/)
- **検査**：—
- **管理ポイント**：曲げ寸法、継ぎ目の合い

### OP30 溶接組立（接合）

胴・鏡板・仕切り板（バッフル）を溶接し、給油口・送油口・戻り油口・ドレン・通気管のノズルを付ける。

- **設備**：[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)、[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)
- **検査**：—
- **管理ポイント**：溶込み、溶接ひずみ、ノズルの向き

### OP40 漏れ試験（検査）

水張りや空気圧で加圧し、溶接線から漏れがないことを確かめる。危険物の規制に沿って試験を記録する。

- **設備**：—
- **検査**：[水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：試験圧・保持時間、滲み・漏れ、変形

### OP50 内面洗浄・防錆（表面処理）

内面のスパッタやスケールを取り除いて洗浄し、燃料に溶け出さない防錆処置をする。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：—
- **管理ポイント**：内面の清浄度（異物）、乾燥、防錆

### OP60 外面塗装（塗装）

外面を塗装し、危険物の表示を付ける。

- **設備**：[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：膜厚、塗り残し、表示

### OP70 防油堤・付属品の組付け（組立）

防油堤（受け皿）に載せ、液面計、フロートスイッチ、引火防止網付きの通気管、移送ポンプ、手動切替弁を組み付ける。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：防油堤の容量、ねじ込み部の漏れ、通気管の引火防止網

### OP80 液面制御の機能試験（検査）

液面を変えて、移送ポンプの起動・停止と、満液・減液の警報が正しく出るか確かめる。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：起動・停止の液位、警報の発報、ポンプの吐出量

## この部品で使う設備

加工・生産設備

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)

- [アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

- [ベンディングロール（板曲げロール）](https://ygms3208.github.io/equipment/plate-bending-roll/)

検査・測定・試験機

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

- [水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)

## 発電機セット燃料デイタンク（小出槽）の加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[自動車の塗装とは](https://ygms3208.github.io/methods/painting/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)

---
出典：製造工程図鑑「発電機セット燃料デイタンク（小出槽）の製造工程」https://ygms3208.github.io/parts/genset-fuel-day-tank/（更新 2026-10-19、CC BY-NC 4.0）
