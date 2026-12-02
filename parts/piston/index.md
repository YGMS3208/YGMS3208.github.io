---
title: "ピストンの製造工程｜鋳造から切削まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/piston/
description: "ピストンは鋳造→熱処理→切削→表面処理の流れでつくられる。全8工程の内容と、使う工作機械・検査機、鋳巣などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[エンジン](https://ygms3208.github.io/systems/engine/)

# ピストンの製造工程

ピストン

高Siアルミ合金（AC8A・AC9B系）

（図：ピストンのイメージ（模式図））

- 工程：8
- 加工・生産設備：8
- 検査・測定：4
- 搭載するパワートレイン ガソリン ×4 ディーゼル ×4 ハイブリッド ×4 軽 ×3 EV

燃焼圧を受けて往復運動する。熱膨張を見込んでスカートを楕円・樽形に加工するのが特徴で、専用旋盤が使われる。

## 部位と断面

1. 1
**冠面（クラウン）**燃焼圧を受ける面。バルブリセスを持つ
2. 2
**リング溝**3本。溝幅・側面平行度・粗さを管理
3. 3
**耐摩環**トップリング溝のニレジスト（ディーゼル・高負荷）
4. 4
**ピン穴**ピストンピンが通る。真円度1〜2μm
5. 5
**スカート**楕円・樽形のプロフィール。固体潤滑コート

## 8の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## ピストンの工程と設備

### OP10 鋳造（金型重力鋳造）（鋳造）

金型に注湯して鋳造する。ディーゼルや高負荷用はトップリング溝にニレジスト耐摩環を鋳ぐるむ。

- **設備**：[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)、[重力金型鋳造機](https://ygms3208.github.io/equipment/gravity-die-casting-machine/)
- **検査**：—
- **管理ポイント**：鋳巣、耐摩環の接合、組織

### OP20 熱処理（T6・T7）（熱処理）

溶体化・時効で強度と寸法安定性を出す。

- **設備**：[溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さ、寸法の経年変化

### OP30 粗加工（切削）

外径・冠面・内側を粗加工する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：取り代

### OP40 ピン穴仕上げ（切削）

ダイヤモンド工具でピン穴を精密ボーリングする。

- **設備**：[ファインボーリング機](https://ygms3208.github.io/equipment/fine-boring-machine/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)
- **管理ポイント**：穴径、真円度（1〜2μm）、穴形状

### OP50 スカート楕円・プロファイル旋削（切削）

主軸回転に同期してバイトを高速で出し入れし、楕円かつ樽形のスカートを削る。

- **設備**：[専用旋盤（楕円プロファイル）](https://ygms3208.github.io/equipment/non-circular-turning-lathe/)
- **検査**：[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)
- **管理ポイント**：楕円量、プロファイル、表面のうねり

### OP60 リング溝加工（切削）

ピストンリング溝を加工する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：溝幅・平行度・側面粗さ

### OP70 表面処理（表面処理）

スカートに固体潤滑樹脂をスクリーン印刷し、トップリング溝には硬質アルマイトを施す。

- **設備**：[スクリーン印刷機](https://ygms3208.github.io/equipment/screen-printer/)、[めっき設備](https://ygms3208.github.io/equipment/plating-line/)
- **検査**：—
- **管理ポイント**：膜厚、密着

### OP80 検査・重量選別（検査）

外径ランクと重量で選別する。

- **設備**：—
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)、[重量測定・選別機](https://ygms3208.github.io/equipment/weight-sorting-machine/)
- **管理ポイント**：外径ランク、重量

## この部品で使う設備

加工・生産設備

- [NC旋盤 ×2](https://ygms3208.github.io/equipment/cnc-lathe/)

- [専用旋盤（楕円プロファイル）](https://ygms3208.github.io/equipment/non-circular-turning-lathe/)

- [ファインボーリング機](https://ygms3208.github.io/equipment/fine-boring-machine/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [重力金型鋳造機](https://ygms3208.github.io/equipment/gravity-die-casting-machine/)

- [溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [スクリーン印刷機](https://ygms3208.github.io/equipment/screen-printer/)

検査・測定・試験機

- [自動計測機（エア・電気マイクロ） ×2](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

- [重量測定・選別機](https://ygms3208.github.io/equipment/weight-sorting-machine/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

## ピストンの加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)

---
出典：製造工程図鑑「ピストンの製造工程」https://ygms3208.github.io/parts/piston/（更新 2026-10-19、CC BY-NC 4.0）
