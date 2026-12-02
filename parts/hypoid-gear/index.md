---
title: "ディファレンシャルギヤ（ハイポイド）の製造工程｜鍛造から歯切りまで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/hypoid-gear/
description: "ディファレンシャルギヤ（ハイポイド）は鍛造→切削→歯切り→熱処理の流れでつくられる。全7工程の内容と、使う工作機械・検査機、素材寸法などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[駆動系](https://ygms3208.github.io/systems/drivetrain/)

# ディファレンシャルギヤ（ハイポイド）の製造工程

ディファレンシャルギヤ（ハイポイド）

肌焼鋼（SCM420H・SNCM420H）

（図：ディファレンシャルギヤ（ハイポイド）のイメージ（模式図））

- 工程：7
- 加工・生産設備：9
- 検査・測定：3
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

FR車・4WDの後輪デフでプロペラシャフトの回転を直角に曲げて減速する、リングギヤとピニオンの組。ペアで仕上げ・検査して出荷する。

## 部位と断面

1. 1
**リングギヤ歯面**まがりばかさ歯。歯当たり・歯面トポグラフィを管理
2. 2
**ドライブピニオン**軸がリングギヤ中心からずれた（オフセット）ハイポイド歯
3. 3
**取付面・ボルト穴**デフケースへの取付。振れ・平面度
4. 4
**ピニオン軸受部**プリロードを掛けて支持
5. 5
**内径（はめ合い）**デフケースに圧入・ボルト締結

## 7の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## ディファレンシャルギヤ（ハイポイド）の工程と設備

### OP10 鍛造（鍛造）

リングギヤはリングローリング、ピニオンは熱間鍛造でつくる。

- **設備**：[リングローリングミル](https://ygms3208.github.io/equipment/ring-rolling-mill/)、[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：素材寸法、メタルフロー

### OP20 旋削（切削）

素材形状を旋削する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：取付面の振れ

### OP30 歯切り（ハイポイド）（歯車）

フェースホビングまたはフェースミリングでまがりばかさ歯車を歯切りする。

- **設備**：[ハイポイド歯切り盤](https://ygms3208.github.io/equipment/hypoid-gear-cutting-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：歯当たり、歯面形状

### OP40 浸炭焼入れ（熱処理）

浸炭焼入れ。リングギヤはプレスクエンチで変形を抑える。

- **設備**：[浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)、[プレスクエンチ](https://ygms3208.github.io/equipment/quench-press/)
- **検査**：—
- **管理ポイント**：平面度・真円度のひずみ

### OP50 ラッピング・研削（歯車）

リングとピニオンをかみ合わせてラッピングするか、歯面を研削する。

- **設備**：[ハイポイドラッピング盤](https://ygms3208.github.io/equipment/hypoid-gear-lapping-machine/)、[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)
- **検査**：—
- **管理ポイント**：歯当たり、騒音

### OP60 かみあい試験・ペアリング（検査）

片歯面かみあい試験で騒音を判定し、ペアに刻印する。

- **設備**：—
- **検査**：[歯車かみあい試験機](https://ygms3208.github.io/equipment/gear-rolling-tester/)、[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：伝達誤差、騒音

### OP70 デフ組立・プリロード調整（組立）

シムを選んで軸受の予圧とバックラッシを調整する。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：プリロード、バックラッシ、歯当たり

## この部品で使う設備

加工・生産設備

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)

- [ハイポイド歯切り盤](https://ygms3208.github.io/equipment/hypoid-gear-cutting-machine/)

- [ハイポイドラッピング盤](https://ygms3208.github.io/equipment/hypoid-gear-lapping-machine/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [リングローリングミル](https://ygms3208.github.io/equipment/ring-rolling-mill/)

- [浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)

- [プレスクエンチ](https://ygms3208.github.io/equipment/quench-press/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

検査・測定・試験機

- [歯車測定機 ×2](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [歯車かみあい試験機](https://ygms3208.github.io/equipment/gear-rolling-tester/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

## ディファレンシャルギヤ（ハイポイド）の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[歯車研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)

---
出典：製造工程図鑑「ディファレンシャルギヤ（ハイポイド）の製造工程」https://ygms3208.github.io/parts/hypoid-gear/（更新 2026-10-19、CC BY-NC 4.0）
