---
title: "データセンター用高圧配電盤（メタルクラッド形）の製造工程｜プレスから成形まで11工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/
description: "データセンター用高圧配電盤（メタルクラッド形）はプレス→接合→塗装→成形の流れでつくられる。全11工程の内容と、使う工作機械・検査機、板厚などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け電気・制御系](https://ygms3208.github.io/systems/data-center-power-distribution/)

# データセンター用高圧配電盤（メタルクラッド形）の製造工程

データセンター用高圧配電盤（メタルクラッド形）

鋼板・銅ブスバー・エポキシ注形絶縁物・真空遮断器

（図：データセンター用高圧配電盤（メタルクラッド形）のイメージ（模式図））

- 工程：11
- 加工・生産設備：11
- 検査・測定：4
- 業界 データセンター向け非常用発電

高圧（6.6kV級など）の受電や発電機の電気を、真空遮断器で開閉して配る盤。遮断器・母線・ケーブル・制御の各室を金属の隔壁で仕切る。盤の中で短絡が起きても前面の人を守る構造（内部アーク対策）を持つものが多い。

## 11の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## データセンター用高圧配電盤（メタルクラッド形）の工程と設備

### OP10 筐体板金（プレス）

隔壁、扉、放圧板を含む多数の板金部品を切断・曲げする。

- **設備**：[タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)、[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)
- **検査**：—
- **管理ポイント**：板厚、穴位置、隔壁のすき間

### OP20 筐体組立（接合）

区画ごとの隔壁を組み、内部アークで出る高温のガスを決まった方向へ逃がす放圧ダクトと放圧板を組み込む。

- **設備**：[抵抗溶接機（プロジェクション・シーム）](https://ygms3208.github.io/equipment/resistance-welding-machine/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)
- **検査**：—
- **管理ポイント**：区画の仕切り（ガスの逃げ道）、扉の強度とロック、直角度

### OP30 塗装（塗装）

前処理の後、粉体塗装や焼付塗装で仕上げる。

- **設備**：[化成処理設備（前処理）](https://ygms3208.github.io/equipment/conversion-coating-line/)、[粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：膜厚、密着性、色

### OP40 ブスバー加工・絶縁被覆（プレス）

銅ブスバーを切断・穴あけ・曲げし、角を丸めてから、エポキシ粉体の流動浸漬などで絶縁被覆する。

- **設備**：[ブスバー加工機](https://ygms3208.github.io/equipment/busbar-processing-machine/)、[粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)
- **検査**：—
- **管理ポイント**：被覆の厚さ・ピンホール、角の丸み（電界の集中を避ける）、穴位置

### OP50 注形絶縁物の製作・組込み（成形）

母線を支える支持碍子、盤どうしを貫通するブッシング、変流器などのエポキシ注形品をつくり（または購入し）、取り付ける。

- **設備**：[エポキシ注形設備（真空注形・APG）](https://ygms3208.github.io/equipment/epoxy-casting-equipment/)
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：内部の空隙（部分放電）、取付けトルク、沿面距離

### OP60 引出し機構の組付け・調整（組立）

真空遮断器を載せる引出し台車とレール、断路用の接触子とシャッタ、インタロックを組み付けて調整する。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：接触子の差込み深さ・接触圧、シャッタの開閉、インタロック（投入中は引き出せないこと）

### OP70 主回路組立（組立）

母線、遮断器の接続導体、ケーブル接続部、変流器・計器用変圧器を組み、接続ボルトを規定トルクで締める。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：締付けトルク、主回路抵抗、相間・対地の絶縁距離

### OP80 制御配線（組立）

保護継電器、計器、遮断器の操作回路を配線する。

- **設備**：[電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)
- **検査**：[導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)
- **管理ポイント**：線番の照合、端子の圧着、変流器二次回路の開放防止

### OP90 保護継電器試験（検査）

継電器に試験器から模擬の電流・電圧を入れ、過電流・地絡・不足電圧などの保護が設定どおりの値と時間で働くか確かめる。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：動作値・動作時間、整定値の照合、引外し回路の動作

### OP100 耐電圧・部分放電試験（検査）

主回路に商用周波の高電圧をかけて耐えることを確かめ、必要に応じて部分放電を測る。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)、[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：耐電圧（規定電圧・時間）、部分放電量、絶縁抵抗

### OP110 シーケンス・総合試験（検査）

遮断器の投入・開放、引出し、インタロック、監視装置への信号を、列盤を組んだ状態で通して確かめる（発注者の立会い試験が多い）。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：インタロック、表示・警報、監視信号の割付け

## この部品で使う設備

加工・生産設備

- [粉体塗装設備 ×2](https://ygms3208.github.io/equipment/powder-coating-line/)

- [化成処理設備（前処理）](https://ygms3208.github.io/equipment/conversion-coating-line/)

- [抵抗溶接機（プロジェクション・シーム）](https://ygms3208.github.io/equipment/resistance-welding-machine/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)

- [プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)

- [ブスバー加工機](https://ygms3208.github.io/equipment/busbar-processing-machine/)

- [アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

- [タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)

- [エポキシ注形設備（真空注形・APG）](https://ygms3208.github.io/equipment/epoxy-casting-equipment/)

検査・測定・試験機

- [機能試験装置 ×3](https://ygms3208.github.io/equipment/functional-tester/)

- [絶縁・耐圧試験器 ×3](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)

## データセンター用高圧配電盤（メタルクラッド形）の加工法と工作機械を詳しく

[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車の塗装とは](https://ygms3208.github.io/methods/painting/)[樹脂成形・成形加工とは](https://ygms3208.github.io/methods/molding/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)

---
出典：製造工程図鑑「データセンター用高圧配電盤（メタルクラッド形）の製造工程」https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/（更新 2026-10-19、CC BY-NC 4.0）
