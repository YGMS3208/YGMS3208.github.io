---
title: "コモンレール・高圧燃料ポンプ（ディーゼル）の製造工程｜鍛造から研削まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/diesel-common-rail/
description: "コモンレール・高圧燃料ポンプ（ディーゼル）は鍛造→切削→研削→表面処理の流れでつくられる。全8工程の内容と、使う工作機械・検査機、鍛造欠陥などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[エンジン](https://ygms3208.github.io/systems/engine/)

# コモンレール・高圧燃料ポンプ（ディーゼル）の製造工程

コモンレール・高圧燃料ポンプ（ディーゼル）

高強度鋼（鍛造）・焼入れ鋼

（図：コモンレール・高圧燃料ポンプ（ディーゼル）のイメージ（模式図））

- 工程：8
- 加工・生産設備：9
- 検査・測定：4
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

ディーゼルで燃料を200MPa（約2,000気圧）級に加圧して蓄え、各気筒のインジェクタへ送る。交差する細穴の角に応力が集中するため、バリ取りと自緊処理が要になる。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## コモンレール・高圧燃料ポンプ（ディーゼル）の工程と設備

### OP10 レール鍛造（鍛造）

丸棒を熱間鍛造し、インジェクタ接続部のボスを成形する。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：鍛造欠陥、形状

### OP20 主穴の深穴加工（切削）

長いレール本体に燃料の通路となる主穴をガンドリルで加工する。

- **設備**：[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)
- **検査**：—
- **管理ポイント**：穴の曲がり、内面粗さ

### OP30 分岐穴・ねじ加工（切削）

主穴に交差する分岐穴と、配管の接続ねじを加工する。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：—
- **管理ポイント**：穴位置、交差部の形状

### OP40 交差穴のバリ取り（研削）

穴が交差する角のバリを除き、丸みをつける。電解バリ取りや砥粒流動加工を使う。

- **設備**：[バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)
- **検査**：[清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)
- **管理ポイント**：交差部のR形状、残留バリ

### OP50 自緊処理（オートフレッテージ）（鍛造）

使用圧力より高い圧力を内部にかけて内面を塑性変形させ、圧縮残留応力で疲労強度を上げる。

- **設備**：[高圧自緊処理装置（オートフレッテージ）](https://ygms3208.github.io/equipment/autofrettage-machine/)
- **検査**：—
- **管理ポイント**：処理圧力、保持時間

### OP60 ポンプ部品の精密研削（研削）

ポンプのプランジャとシリンダを、すき間数μmで組み合うように研削・ホーニングする。

- **設備**：[センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)、[内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)、[ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)
- **検査**：[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)
- **管理ポイント**：すき間（数μm）、真円度

### OP70 洗浄（表面処理）

燃料系に異物を残さないよう、高圧水と超音波で洗浄する。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)
- **管理ポイント**：清浄度

### OP80 耐圧・流量試験（検査）

吐出圧力と流量、漏れを全数確認する。

- **設備**：—
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)、[流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)
- **管理ポイント**：漏れ、吐出圧力

## この部品で使う設備

加工・生産設備

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)

- [センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)

- [ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)

- [バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [高圧自緊処理装置（オートフレッテージ）](https://ygms3208.github.io/equipment/autofrettage-machine/)

検査・測定・試験機

- [清浄度分析装置 ×2](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)

## コモンレール・高圧燃料ポンプ（ディーゼル）の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[センタレス研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/centerless-grinder/)[内面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/internal-grinder/)

---
出典：製造工程図鑑「コモンレール・高圧燃料ポンプ（ディーゼル）の製造工程」https://ygms3208.github.io/parts/diesel-common-rail/（更新 2026-10-19、CC BY-NC 4.0）
