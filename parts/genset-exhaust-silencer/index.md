---
title: "発電機セット排気系（サイレンサ・伸縮継手）の製造工程｜プレスから塗装まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/genset-exhaust-silencer/
description: "発電機セット排気系（サイレンサ・伸縮継手）はプレス→接合→成形→塗装の流れでつくられる。全9工程の内容と、使う工作機械・検査機、寸法などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け発電機セット](https://ygms3208.github.io/systems/data-center-generator-set/)

# 発電機セット排気系（サイレンサ・伸縮継手）の製造工程

発電機セット排気系（サイレンサ・伸縮継手）

炭素鋼板（SS400）・ステンレス鋼（SUS304・SUS321）・ロックウール

（図：発電機セット排気系（サイレンサ・伸縮継手）のイメージ（模式図））

- 工程：9
- 加工・生産設備：9
- 検査・測定：3
- 業界 データセンター向け非常用発電

全負荷で400〜550℃前後になる排気を静かに外へ導く設備。直径1〜2m級・長さ数mのサイレンサ（消音器）と、熱による伸びや振動を吸収する伸縮継手（ベローズ）からなる。都市部のデータセンターでは、消音性能の高い大型サイレンサを2段に重ねることもある。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 発電機セット排気系（サイレンサ・伸縮継手）の工程と設備

### OP10 胴板・仕切り板の切断（素材）

鋼板から胴板、鏡板、仕切り板を切り出す。

- **設備**：[プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)
- **検査**：—
- **管理ポイント**：寸法、開先、切断面の品質

### OP20 ロール曲げ（プレス）

胴板をベンディングロールで円筒に巻く。

- **設備**：[ベンディングロール（板曲げロール）](https://ygms3208.github.io/equipment/plate-bending-roll/)
- **検査**：—
- **管理ポイント**：真円度、継ぎ目の目違い、端部の平ら残り

### OP30 長手継手の溶接（接合）

巻いた円筒の継ぎ目を溶接する。

- **設備**：[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)、[サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)
- **検査**：—
- **管理ポイント**：溶込み、ひずみ、真円度の崩れ

### OP40 内部構造の製作（接合）

多孔管（パンチング管）、仕切り板（バッフル）、共鳴室をつくって胴に組み込む。吸音形は多孔管の周りに吸音材を詰める。

- **設備**：[タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)
- **検査**：—
- **管理ポイント**：穴の開口率、仕切りの位置、吸音材の充填密度

### OP50 鏡板・フランジの溶接（接合）

両端の鏡板と、入口・出口のフランジを周継手で溶接する。

- **設備**：[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)
- **検査**：—
- **管理ポイント**：フランジ面の倒れ、ボルト穴の位置、溶接ビード

### OP60 溶接部検査・漏れ試験（検査）

溶接線の外観と表面割れを確かめ、空気圧をかけて排気が漏れないことを確かめる。

- **設備**：—
- **検査**：[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：割れ、ピンホール、漏れ

### OP70 ベローズ成形（伸縮継手）（成形）

薄いステンレス板を円筒に溶接し、内側から液圧をかけるか、ロールを押し当てて、蛇腹の山（コンボリューション）を付ける。

- **設備**：[レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)、[ロール成形機](https://ygms3208.github.io/equipment/roll-forming-machine/)
- **検査**：—
- **管理ポイント**：山の高さ・ピッチ、板厚の減り、溶接部の延び

### OP80 伸縮継手の組立・試験（検査）

ベローズの両端にフランジと内筒（ライナ）を溶接し、気密と、伸び縮みに必要な力（ばね定数）を確かめる。

- **設備**：—
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)、[荷重試験機](https://ygms3208.github.io/equipment/load-testing-machine/)
- **管理ポイント**：気密、ばね定数、許容変位（軸方向・横方向）

### OP90 耐熱塗装・保温（塗装）

外面にシリコーン系などの耐熱塗料を塗る。人が触れる所は、ロックウールと外装板で覆って表面温度を下げる。

- **設備**：[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)
- **検査**：—
- **管理ポイント**：膜厚、加熱後の割れ・はがれ、保温後の表面温度

## この部品で使う設備

加工・生産設備

- [アーク溶接ロボット ×2](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [ロール成形機](https://ygms3208.github.io/equipment/roll-forming-machine/)

- [レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)

- [塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)

- [サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)

- [プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)

- [アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

- [ベンディングロール（板曲げロール）](https://ygms3208.github.io/equipment/plate-bending-roll/)

- [タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)

検査・測定・試験機

- [リークテスタ ×2](https://ygms3208.github.io/equipment/leak-tester/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [荷重試験機](https://ygms3208.github.io/equipment/load-testing-machine/)

## 発電機セット排気系（サイレンサ・伸縮継手）の加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[樹脂成形・成形加工とは](https://ygms3208.github.io/methods/molding/)[自動車の塗装とは](https://ygms3208.github.io/methods/painting/)

---
出典：製造工程図鑑「発電機セット排気系（サイレンサ・伸縮継手）の製造工程」https://ygms3208.github.io/parts/genset-exhaust-silencer/（更新 2026-10-19、CC BY-NC 4.0）
