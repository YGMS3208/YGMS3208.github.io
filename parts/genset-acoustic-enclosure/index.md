---
title: "発電機セット防音パッケージ（エンクロージャ）の製造工程｜プレスから塗装まで11工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/genset-acoustic-enclosure/
description: "発電機セット防音パッケージ（エンクロージャ）はプレス→接合→表面処理→塗装の流れでつくられる。全11工程の内容と、使う工作機械・検査機、穴位置などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け発電機セット](https://ygms3208.github.io/systems/data-center-generator-set/)

# 発電機セット防音パッケージ（エンクロージャ）の製造工程

発電機セット防音パッケージ（エンクロージャ）

鋼板（SS400・溶融亜鉛めっき鋼板）・形鋼・グラスウール／ロックウール・多孔板

（図：発電機セット防音パッケージ（エンクロージャ）のイメージ（模式図））

- 工程：11
- 加工・生産設備：12
- 検査・測定：4
- 業界 データセンター向け非常用発電

発電機セットを屋外に置くための箱。雨や塩害から守り、騒音を下げ、冷却風と燃焼用の空気を通す。20〜40フィートのコンテナ級の大きさで、扉、吸排気の消音器、点検通路を持つ。

## 11の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 発電機セット防音パッケージ（エンクロージャ）の工程と設備

### OP10 板金の切断・穴あけ（プレス）

鋼板をタレットパンチやレーザで切り抜き、ルーバ、点検口、配管・配線の穴をあける。

- **設備**：[タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)、[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)
- **検査**：—
- **管理ポイント**：穴位置、バリ、ルーバの形

### OP20 曲げ（プレス）

パネルの縁、補強リブ、扉枠をプレスブレーキで曲げる。

- **設備**：[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)
- **検査**：—
- **管理ポイント**：曲げ角度・寸法、パネルの反り

### OP30 骨組み溶接（接合）

形鋼で底枠・柱・梁を組んで溶接し、つり上げ金具を付ける。コンテナ形は四隅に角金具（コーナーキャスティング）を溶接する。

- **設備**：[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：対角寸法、直角度、つり金具の溶接品質

### OP40 パネル組立・シール（接合）

屋根・側板を骨組みに溶接またはボルトで留め、継ぎ目を防水シールする。屋根には水が溜まらないよう勾配を付ける。

- **設備**：[シーラー・接着剤塗布装置](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)
- **検査**：—
- **管理ポイント**：雨仕舞い（水の逃げ道）、シール切れ、パネルのひずみ

### OP50 前処理（表面処理）

ショットブラストや脱脂・化成処理で、塗料が長く密着する下地をつくる。

- **設備**：[ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)、[化成処理設備（前処理）](https://ygms3208.github.io/equipment/conversion-coating-line/)
- **検査**：—
- **管理ポイント**：除錆の程度、表面粗さ、化成皮膜量

### OP60 塗装（塗装）

屋外の塩害・紫外線に耐えるよう、下塗り・中塗り・上塗りを重ねる。板金パネルは粉体塗装にすることもある。

- **設備**：[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)、[粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)、[乾燥・焼付炉](https://ygms3208.github.io/equipment/paint-curing-oven/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：膜厚、密着性、色・光沢

### OP70 吸音材の取付け（組立）

内面にグラスウールやロックウールを貼り、穴の多い多孔板（パンチングメタル）で押さえる。

- **設備**：[タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)
- **検査**：—
- **管理ポイント**：吸音材の厚さ・密度、すき間、固定ピッチ

### OP80 吸排気消音器の製作（接合）

冷却風の入口と出口に、吸音材を詰めた仕切り板（スプリッタ）を並べた消音器をつくる。

- **設備**：[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)
- **検査**：—
- **管理ポイント**：通風抵抗（圧力損失）、消音量、スプリッタの間隔

### OP90 扉・付属品の組付け（組立）

扉、パッキン、ヒンジ・錠、照明、換気ダンパ、点検通路、つり上げ用の補強を取り付ける。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：扉の閉まり具合・すき間、パッキンの当たり

### OP100 防水試験（検査）

パッケージ全体に散水し、雨水が入り込まないことを確かめる。

- **設備**：—
- **検査**：[シャワーテスト設備](https://ygms3208.github.io/equipment/water-leak-test-booth/)
- **管理ポイント**：浸水の有無、シールの切れ、排水

### OP110 騒音測定（検査）

発電機セットを納めて運転し、パッケージの周囲の決まった距離・高さで騒音を測る（工場負荷試験の中で行うことが多い）。

- **設備**：—
- **検査**：[異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)
- **管理ポイント**：距離ごとの騒音値（dB(A)）、周波数ごとの音圧、パネルの共振

## この部品で使う設備

加工・生産設備

- [プレスブレーキ（曲げ加工機） ×2](https://ygms3208.github.io/equipment/press-brake/)

- [アーク溶接機（半自動・TIG） ×2](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

- [タレットパンチプレス ×2](https://ygms3208.github.io/equipment/turret-punch-press/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)

- [化成処理設備（前処理）](https://ygms3208.github.io/equipment/conversion-coating-line/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [シーラー・接着剤塗布装置](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)

- [塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)

- [乾燥・焼付炉](https://ygms3208.github.io/equipment/paint-curing-oven/)

- [粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

検査・測定・試験機

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [シャワーテスト設備](https://ygms3208.github.io/equipment/water-leak-test-booth/)

- [異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)

- [レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)

## 発電機セット防音パッケージ（エンクロージャ）の加工法と工作機械を詳しく

[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[自動車の塗装とは](https://ygms3208.github.io/methods/painting/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)

---
出典：製造工程図鑑「発電機セット防音パッケージ（エンクロージャ）の製造工程」https://ygms3208.github.io/parts/genset-acoustic-enclosure/（更新 2026-10-19、CC BY-NC 4.0）
