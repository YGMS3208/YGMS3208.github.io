---
title: "バルブボディ（AT油圧制御）の製造工程｜鋳造から切削まで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/valve-body/
description: "バルブボディ（AT油圧制御）は鋳造→切削→表面処理の流れでつくられる。全7工程の内容と、使う工作機械・検査機、油路間の鋳巣などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[駆動系](https://ygms3208.github.io/systems/drivetrain/)

# バルブボディ（AT油圧制御）の製造工程

バルブボディ（AT油圧制御）

アルミ合金（ADC12）

（図：バルブボディ（AT油圧制御）のイメージ（模式図））

- 工程：7
- 加工・生産設備：8
- 検査・測定：3
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

ATの変速を油圧で制御する迷路状の油路ブロック。スプール弁が滑る穴は数μmの精度が要る。

## 部位と断面

1. 1
**油路（迷路状）**ダイカストで成形した複雑な油路
2. 2
**スプール穴**スプール弁が滑る穴。径公差数μm
3. 3
**合わせ面**セパレートプレートとの合わせ面。平面度0.02〜0.05mm
4. 4
**交差穴**油路とスプール穴の交差部。バリが固着の原因

## 7の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## バルブボディ（AT油圧制御）の工程と設備

### OP10 ダイカスト（鋳造）

薄肉で複雑な油路を持つブロックを鋳造する。

- **設備**：[ダイカストマシン](https://ygms3208.github.io/equipment/die-casting-machine/)
- **検査**：—
- **管理ポイント**：油路間の鋳巣、薄肉部

### OP20 合わせ面加工（切削）

セパレートプレートと合わせる面を平らに仕上げる。

- **設備**：[立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)
- **検査**：—
- **管理ポイント**：平面度（0.02〜0.05mm）

### OP30 スプール穴加工（切削）

ドリル→リーマ→ボーリングで、スプール弁の穴を精密に仕上げる。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[トランスファーマシン・専用機](https://ygms3208.github.io/equipment/transfer-machine/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)
- **管理ポイント**：穴径公差（数μm）、真円度、同軸度

### OP40 バリ取り（表面処理）

交差穴のバリを高圧水や熱エネルギー法で除く。バリはスプールの固着の原因になる。

- **設備**：[バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)
- **検査**：—
- **管理ポイント**：交差部のバリの残り

### OP50 洗浄・清浄度（表面処理）

洗浄し、残留異物を管理する。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)
- **管理ポイント**：清浄度

### OP60 スプール・ソレノイド組付け（組立）

穴径ランクに合わせて選択したスプールとリニアソレノイドを組み付ける。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)、[センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)
- **検査**：—
- **管理ポイント**：すき間（数μm）、組付け向き

### OP70 油圧機能試験（検査）

実際に油を流して各弁の特性と漏れを確認する。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：油圧特性、スティック

## この部品で使う設備

加工・生産設備

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)

- [トランスファーマシン・専用機](https://ygms3208.github.io/equipment/transfer-machine/)

- [センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)

- [バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)

- [ダイカストマシン](https://ygms3208.github.io/equipment/die-casting-machine/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

検査・測定・試験機

- [自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

## バルブボディ（AT油圧制御）の加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[立形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-machining-center/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[専用機・トランスファーマシンの構造と仕組み](https://ygms3208.github.io/machine-tools/transfer-machine/)[センタレス研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/centerless-grinder/)

---
出典：製造工程図鑑「バルブボディ（AT油圧制御）の製造工程」https://ygms3208.github.io/parts/valve-body/（更新 2026-10-19、CC BY-NC 4.0）
