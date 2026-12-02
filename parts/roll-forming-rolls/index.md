---
title: "フォーミングロールの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/roll-forming-rolls/
description: "ロール成形機で、帯鋼を何段ものロールに通して少しずつ曲げ、建材・自動車の骨格部材・ガードレール・溶接管などの長い製品をつくるための成形ロール。製品の断面ごとに、上下・左右のロールを10〜30段程度の1セットとして設計・製作する。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-06
updated: 2026-11-08
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[治具・金型・成形ロール](https://ygms3208.github.io/systems/jigs-dies/)

# フォーミングロールの製造工程

フォーミングロール（ロール成形用）

冷間工具鋼（SKD11）・軸受鋼（SUJ2）

（図：フォーミングロール（ロール成形用）のイメージ（模式図））

- 工程：9
- 加工・生産設備：10
- 検査・測定：3
- 業界 機械要素・金型

ロール成形機で、帯鋼を何段ものロールに通して少しずつ曲げ、建材・自動車の骨格部材・ガードレール・溶接管などの長い製品をつくるための成形ロール。製品の断面ごとに、上下・左右のロールを10〜30段程度の1セットとして設計・製作する。

## つくり方の勘どころ

- フラワーパターンで設計する: 平らな板から製品の断面まで、各段でどれだけ曲げるかを花びらのように重ねた図（フラワー）で決める。曲げすぎると割れやしわが出て、少なすぎると段数が増える。
- ロールの形がそのまま製品になる: ロールの外形（プロファイル）の精度が、製品の断面寸法と表面の傷を決める。
- 上下で1組: 上ロールと下ロールのすき間が板厚と製品の形を決めるため、組み合わせた状態での形と寸法を管理する。
- 試し成形で仕上げる: 完成したロールは成形機に組み付けて試し成形し、製品を測ってロールの形を修正する。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## フォーミングロール（ロール成形用）の工程と設備

### OP10 ロール設計（フラワーパターン）（組立）

製品の断面から、各段の曲げ角度（フラワー）を決め、上下・左右のロールの形を設計する。板のねじれ・反り・端部の伸びを解析で確かめる。

- **設備**：—
- **検査**：—
- **管理ポイント**：段数、端部の伸び（波打ち）、スプリングバックの見込み

### OP20 材料切断（素材）

丸棒を、ロールの幅に研削の取り代を加えた長さに切断する。

- **設備**：[ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)
- **検査**：—
- **管理ポイント**：材料の識別

### OP30 荒旋削・キー溝加工（切削）

外形と内径を荒く削り、シャフトに固定するキー溝を加工する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)
- **検査**：—
- **管理ポイント**：取り代の均一さ

### OP40 焼入れ・焼戻し（熱処理）

真空炉で焼入れ・焼戻しし、摩耗に強い硬さにする。

- **設備**：[真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さ（HRC58〜62など）、割れ

### OP50 内径・側面研削（研削）

シャフトにはまる内径と、隣のロールと当たる側面を研削する。ロールを並べたときの位置の基準になる。

- **設備**：[内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)、[平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)
- **検査**：—
- **管理ポイント**：内径と側面の直角度、幅寸法

### OP60 外形の仕上げ（ハードターニング・成形研削）（研削）

焼入れした状態のロール外形を、NC旋盤のハードターニングや成形研削で製品の断面どおりに仕上げる。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[成形研削盤](https://ygms3208.github.io/equipment/profile-grinder/)
- **検査**：—
- **管理ポイント**：外形の輪郭精度、面粗さ（製品の表面の傷に影響）

### OP70 表面処理（表面処理）

摩耗を減らし、製品への傷や付着を防ぐため、硬質クロムめっきや窒化・PVDコーティングを施す。

- **設備**：[めっき設備](https://ygms3208.github.io/equipment/plating-line/)、[ハードコート装置](https://ygms3208.github.io/equipment/hard-coating-system/)
- **検査**：—
- **管理ポイント**：膜厚、密着性

### OP80 形状測定（検査）

ロールの外形を輪郭形状測定機で測り、設計の形と比べる。

- **設備**：—
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)、[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)
- **管理ポイント**：輪郭の誤差、上下ロールの合わせ

### OP90 組付け・試し成形（組立）

成形機にロールを組み付け、上下・左右のすき間を合わせて試し成形する。製品の断面・ねじれ・反りを測り、ロールを修正する。

- **設備**：[ロール成形機](https://ygms3208.github.io/equipment/roll-forming-machine/)
- **検査**：[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)
- **管理ポイント**：製品の断面寸法、ねじれ・反り・波打ち

## この部品で使う設備

加工・生産設備

- [ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)

- [NC旋盤 ×2](https://ygms3208.github.io/equipment/cnc-lathe/)

- [ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)

- [真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)

- [内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)

- [平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)

- [成形研削盤](https://ygms3208.github.io/equipment/profile-grinder/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [ハードコート装置](https://ygms3208.github.io/equipment/hard-coating-system/)

- [ロール成形機](https://ygms3208.github.io/equipment/roll-forming-machine/)

検査・測定・試験機

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [非接触3D測定機 ×2](https://ygms3208.github.io/equipment/optical-3d-scanner/)

## フォーミングロール（ロール成形用）の加工法と工作機械を詳しく

[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[平面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/surface-grinder/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[内面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/internal-grinder/)

---
出典：製造工程図鑑「フォーミングロールの製造工程」https://ygms3208.github.io/parts/roll-forming-rolls/（更新 2026-11-08、CC BY-NC 4.0）
