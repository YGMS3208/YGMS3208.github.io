---
title: "電動パワーステアリング（ラック＆ピニオン）の製造工程｜歯切りから切削まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/electric-power-steering/
description: "電動パワーステアリング（ラック＆ピニオン）は歯切り→研削→熱処理→切削の流れでつくられる。全8工程の内容と、使う工作機械・検査機、真直度などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[シャシー](https://ygms3208.github.io/systems/chassis/)

# 電動パワーステアリング（ラック＆ピニオン）の製造工程

電動パワーステアリング（ラック＆ピニオン）

機械構造用鋼（ラック・ピニオン）・アルミ（ハウジング）

（図：電動パワーステアリング（ラック＆ピニオン）のイメージ（模式図））

- 工程：8
- 加工・生産設備：14
- 検査・測定：2
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

ハンドルの回転を左右の動きに変え、モータでアシストする。ラック歯とボールねじの精度、作動のなめらかさが重要。

## 部位と断面

1. 1
**ラック歯**ピニオンと噛み合う歯。可変ギヤ比は鍛造
2. 2
**ボールねじ溝**モータのアシスト力を軸力に変える
3. 3
**ラックハウジング**アルミダイカスト
4. 4
**アシストモータ・ECU**トルクセンサの信号でアシスト

## 8の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## 電動パワーステアリング（ラック＆ピニオン）の工程と設備

### OP10 ラックバー素材（素材）

棒鋼を切断し、曲がりを矯正する。

- **設備**：[ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)、[矯正機](https://ygms3208.github.io/equipment/straightening-machine/)
- **検査**：—
- **管理ポイント**：真直度

### OP20 ラック歯加工（歯車）

ラック歯をブローチで加工する。可変ギヤ比（VGR）ラックは冷間鍛造で成形する。

- **設備**：[ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)、[冷間鍛造プレス](https://ygms3208.github.io/equipment/cold-forging-press/)
- **検査**：—
- **管理ポイント**：歯形・ピッチ、曲がり

### OP30 ボールねじ溝加工（研削）

ラックアシスト式では、ラック軸にボールねじ溝を研削で加工する。

- **設備**：[ねじ研削盤](https://ygms3208.github.io/equipment/thread-grinder/)、[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：リード誤差、溝形状

### OP40 高周波焼入れ（熱処理）

ラック歯とねじ溝を高周波焼入れする。

- **設備**：[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)
- **検査**：—
- **管理ポイント**：硬化層、曲がり

### OP50 矯正・外径研削（研削）

焼入れの曲がりを矯正し、外径を研削する。

- **設備**：[矯正機](https://ygms3208.github.io/equipment/straightening-machine/)、[センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)
- **検査**：—
- **管理ポイント**：真直度、外径

### OP60 ピニオン（歯車）

ピニオンをホブ切り→浸炭→研削でつくる。

- **設備**：[ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)、[浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)、[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)
- **検査**：—
- **管理ポイント**：歯形・歯すじ

### OP70 ハウジング加工（切削）

アルミダイカストのハウジングを加工する。

- **設備**：[ダイカストマシン](https://ygms3208.github.io/equipment/die-casting-machine/)、[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：—
- **管理ポイント**：同軸度

### OP80 組立・性能試験（検査）

モータ・ECU・トルクセンサを組み付け、作動トルク・ガタ・アシスト特性・異音を全数確認する。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：作動トルク、ガタ、異音

## この部品で使う設備

加工・生産設備

- [矯正機 ×2](https://ygms3208.github.io/equipment/straightening-machine/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)

- [ねじ研削盤](https://ygms3208.github.io/equipment/thread-grinder/)

- [ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)

- [歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)

- [ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)

- [ダイカストマシン](https://ygms3208.github.io/equipment/die-casting-machine/)

- [冷間鍛造プレス](https://ygms3208.github.io/equipment/cold-forging-press/)

- [ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)

- [浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

検査・測定・試験機

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

## 電動パワーステアリング（ラック＆ピニオン）の加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[センタレス研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/centerless-grinder/)[ホブ盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)[歯車研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)

---
出典：製造工程図鑑「電動パワーステアリング（ラック＆ピニオン）の製造工程」https://ygms3208.github.io/parts/electric-power-steering/（更新 2026-10-19、CC BY-NC 4.0）
