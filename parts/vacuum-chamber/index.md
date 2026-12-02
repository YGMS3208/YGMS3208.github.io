---
title: "真空チャンバの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/vacuum-chamber/
description: "ウエハを入れて真空の中で成膜やエッチングを行う箱。アルミの厚いブロックから削り出すか、ステンレスの板を溶接してつくる。Oリングで封じるシール面の面粗さと平面度、表面処理と洗浄、ヘリウムリーク試験で真空を保証する。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[半導体製造装置の部品](https://ygms3208.github.io/systems/semiconductor-equipment-parts/)

# 真空チャンバの製造工程

真空チャンバ（半導体製造装置）

アルミ合金（A5052・A6061 など）・ステンレス鋼（SUS316L）

（図：真空チャンバ（半導体製造装置）のイメージ（模式図））

- 工程：6
- 加工・生産設備：7
- 検査・測定：7
- 業界 ロボット・半導体製造装置

ウエハを入れて真空の中で成膜やエッチングを行う箱。アルミの厚いブロックから削り出すか、ステンレスの板を溶接してつくる。Oリングで封じるシール面の面粗さと平面度、表面処理と洗浄、ヘリウムリーク試験で真空を保証する。

## つくり方の勘どころ

- シール面の仕上げ: Oリングが当たる面は、面粗さ Ra 0.4〜0.8μm 前後で、半径方向の傷を残さない。傷が漏れの通り道になる。
- ガスを出さない: 加工油や汚れ、粗い表面は真空中でガスを出す。表面処理（陽極酸化・電解研磨）と洗浄で表面をきれいにする。
- ヘリウムリーク試験: 1×10⁻⁹ Pa·m³/s 前後のごく小さな漏れまで、ヘリウムガスで確かめる（目安）。
- 大きく、精密: 一辺1mを超えるチャンバもあり、門形機で削りながらポートの位置とシール面の平面度を保つ。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 真空チャンバ（半導体製造装置）の工程と設備

### OP10 材料の受入（素材）

厚板・ブロックの証明書と内部欠陥を確かめる。

- **設備**：—
- **検査**：[材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)、[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：内部欠陥、材料の識別

### OP20 荒加工・応力除去（切削）

ブロックから内部の空間とポートを荒く削り、必要なら焼鈍で残留応力を下げる。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)、[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：—
- **管理ポイント**：そり

### OP30 仕上げ加工（切削）

シール面・Oリング溝・ポート・ねじを仕上げる。シール面は傷の向きと面粗さを管理する。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)、[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：シール面の面粗さ、平面度

### OP40 溶接（ステンレス製）（組立）

ステンレスのチャンバは、ポートやフランジを TIG 溶接や電子ビーム溶接でつける。真空側は内側から溶接し、すきまを残さない。

- **設備**：[電子ビーム溶接機](https://ygms3208.github.io/equipment/electron-beam-welding-machine/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)
- **管理ポイント**：溶込み、ひずみ

### OP50 表面処理・洗浄（表面処理）

アルミは陽極酸化、ステンレスは電解研磨を行い、超音波洗浄で加工油や粒子を取り除く。

- **設備**：[めっき設備](https://ygms3208.github.io/equipment/plating-line/)、[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)
- **管理ポイント**：皮膜、粒子数

### OP60 ヘリウムリーク試験（検査）

真空に引いて外からヘリウムを吹き付け、漏れを探す。

- **設備**：—
- **検査**：[ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)
- **管理ポイント**：漏れ量（1×10⁻⁹ Pa·m³/s 前後が目安）

## この部品で使う設備

加工・生産設備

- [門形マシニングセンタ ×2](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [電子ビーム溶接機](https://ygms3208.github.io/equipment/electron-beam-welding-machine/)

- [アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

検査・測定・試験機

- [材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)

- [ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)

## 真空チャンバ（半導体製造装置）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

---
出典：製造工程図鑑「真空チャンバの製造工程」https://ygms3208.github.io/parts/vacuum-chamber/（更新 2026-12-01、CC BY-NC 4.0）
