---
title: "油圧シリンダの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/hydraulic-cylinder/
description: "ショベルのブーム・アーム・バケットを動かす油圧シリンダ。チューブの内面をスカイビング・ローラバニシングやホーニングで鏡面に仕上げ、ロッドは高周波焼入れ・研削・硬質クロムめっきで傷と錆に強くする。組み立てたら耐圧と漏れを全数試験する。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[油圧・旋回・走行](https://ygms3208.github.io/systems/construction-hydraulics-drive/)

# 油圧シリンダの製造工程

油圧シリンダ

チューブ：機械構造用炭素鋼管（STKM）／ロッド：炭素鋼（S45C）＋硬質クロムめっき

（図：油圧シリンダのイメージ（模式図））

- 工程：8
- 加工・生産設備：14
- 検査・測定：8
- 業界 建設機械・農業機械

ショベルのブーム・アーム・バケットを動かす油圧シリンダ。チューブの内面をスカイビング・ローラバニシングやホーニングで鏡面に仕上げ、ロッドは高周波焼入れ・研削・硬質クロムめっきで傷と錆に強くする。組み立てたら耐圧と漏れを全数試験する。

## つくり方の勘どころ

- 内面の仕上げが寿命を決める: チューブの内面は面粗さ Ra 0.2〜0.4μm が目安。粗いとパッキンが早く摩耗し、細かすぎると油膜が切れる。
- ロッドは硬く、平滑に: 高周波焼入れで傷に強くし、研削後に硬質クロムめっき（20〜30μm 前後）、さらに研磨して Ra 0.2μm 前後に仕上げる。
- ごみを入れない: 溶接のスパッタや切りくずが残ると、パッキンを傷つけて漏れる。洗浄と清浄度の測定を組立の前に行う。
- 全数の耐圧試験: 使う圧力の1.5倍前後の圧力をかけて、漏れと変形がないことを確かめる。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 油圧シリンダの工程と設備

### OP10 材料の切断（素材）

チューブとロッドの材料を長さに切る。チューブは内径の精度が出た引抜き管を使うことが多い。

- **設備**：[ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)
- **検査**：[材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)
- **管理ポイント**：材料の識別、長さ

### OP20 チューブ内面の仕上げ（研削）

内面をスカイビング（削り）とローラバニシング（押しならし）で一度に仕上げるか、ホーニングで鏡面にする。

- **設備**：[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)、[ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：内径、面粗さ Ra、真直度

### OP30 ロッドの旋削・高周波焼入れ（熱処理）

ロッドの外径とねじ部を旋削し、表面を高周波焼入れで硬くする。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬化層深さ、曲がり

### OP40 ロッドの研削・めっき（表面処理）

外径を研削し、硬質クロムめっきをかけて、もう一度研磨して仕上げる。

- **設備**：[センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)、[めっき設備](https://ygms3208.github.io/equipment/plating-line/)、[超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)、[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：めっき厚、面粗さ、ピンホール

### OP50 ボトム・ヘッドの溶接と加工（組立）

チューブにボトム（底）と配管の口を溶接し、溶接後に取付けの穴やねじを加工する。

- **設備**：[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)、[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：溶接の溶込み、ポートの位置

### OP60 洗浄・清浄度（検査）

部品を洗い、切りくずやスパッタを取り除く。洗った液をろ過して残ったごみの量と大きさを測る。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)
- **管理ポイント**：清浄度の基準、残ったスパッタ

### OP70 組立（組立）

ピストン・パッキン・ロッドを組み込み、ヘッドを締める。パッキンを傷つけない治具と、締付けトルクの管理が要る。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)、[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：締付けトルク、パッキンの傷

### OP80 耐圧・作動試験・塗装（検査）

油圧をかけて漏れ・作動・ストロークを全数確かめ、塗装して出荷する。

- **設備**：[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)
- **検査**：[水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)、[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：漏れ、作動の滑らかさ

## この部品で使う設備

加工・生産設備

- [ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)

検査・測定・試験機

- [材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)

- [表面粗さ・輪郭形状測定機 ×2](https://ygms3208.github.io/equipment/surface-profilometer/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)

- [水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

## 油圧シリンダの加工法と工作機械を詳しく

[研削加工とは](https://ygms3208.github.io/methods/grinding/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[センタレス研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/centerless-grinder/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)

---
出典：製造工程図鑑「油圧シリンダの製造工程」https://ygms3208.github.io/parts/hydraulic-cylinder/（更新 2026-12-01、CC BY-NC 4.0）
