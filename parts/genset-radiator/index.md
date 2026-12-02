---
title: "発電機セット用大型ラジエータの製造工程｜プレスから塗装まで11工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/genset-radiator/
description: "発電機セット用大型ラジエータはプレス→成形→接合→塗装の流れでつくられる。全11工程の内容と、使う工作機械・検査機、フィン高さ・ピッチなどの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け発電機セット](https://ygms3208.github.io/systems/data-center-generator-set/)

# 発電機セット用大型ラジエータの製造工程

発電機セット用大型ラジエータ

コア：銅・黄銅（はんだ付け）、アルミ合金（ろう付け）、または銅管とプレートフィン（機械拡管）／タンク・枠：鋼板

（図：発電機セット用大型ラジエータのイメージ（模式図））

- 工程：11
- 加工・生産設備：13
- 検査・測定：2
- 業界 データセンター向け非常用発電

機関の冷却水と給気冷却器の冷却水を外気で冷やす、コアの一辺が2〜3m級の大型ラジエータ。高温・低温の2系統を1つの枠に組み込むことが多い。セットに載せる形のほか、離れた場所に置くリモートラジエータもあり、真夏の外気でも全負荷を続けられる放熱量が求められる。

## 11の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 発電機セット用大型ラジエータの工程と設備

### OP10 フィン成形（プレス）

薄い銅・アルミの帯板をロールで波形（コルゲート）に成形してルーバを切り起こす。丸管を使う形では、薄板に穴とカラー（つば）をプレスで付けたプレートフィンを使う。

- **設備**：[フィン成形機](https://ygms3208.github.io/equipment/fin-forming-machine/)、[高速プレス](https://ygms3208.github.io/equipment/high-speed-press/)
- **検査**：—
- **管理ポイント**：フィン高さ・ピッチ、ルーバ角、カラー高さ

### OP20 チューブ製作（成形）

黄銅帯を扁平管に成形して継ぎ目を接合するか、アルミの扁平管や銅の丸管を定寸に切る。

- **設備**：[ロール成形機](https://ygms3208.github.io/equipment/roll-forming-machine/)、[引抜き・造管機](https://ygms3208.github.io/equipment/tube-drawing-machine/)
- **検査**：—
- **管理ポイント**：断面形状、継ぎ目の品質、長さ

### OP30 コア組立（組立）

管板（ヘッダプレート）の穴にチューブを通し、フィンと交互に積み重ねて仮枠で締め付ける。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：チューブとフィンの密着、コア寸法、チューブのピッチ

### OP40 コア接合（ろう付け・はんだ付け）（接合）

アルミのコアは窒素雰囲気の炉でろう付けし、銅・黄銅のコアははんだ付けして、チューブと管板・フィンを一度に接合する。

- **設備**：[ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)
- **検査**：—
- **管理ポイント**：炉内の温度分布、ろう（はんだ）の回り、フィンの接合率

### OP50 機械拡管（丸管式）（組立）

丸管とプレートフィンの形では、管の中に拡管棒（マンドレル）を通して管を内側から押し広げ、フィンと管板に密着させる。フィンとの接合に炉を使わないため、大型のコアに向く（管と管板の継ぎ目は、ろう付けやはんだ付けで仕上げることも多い）。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：拡管率、フィンとの密着（熱の伝わり）、管の割れ

### OP60 ヘッダタンク製作（接合）

上下（または左右）のタンクを鋼板の曲げと溶接でつくり、入口・出口ノズル、注水口、ドレン口を付ける。

- **設備**：[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)
- **検査**：—
- **管理ポイント**：溶接部の漏れ、フランジ面の平面度、ノズル位置

### OP70 タンク取付け（組立）

コアの管板にガスケットを挟んでタンクをボルトで締め付ける（はんだ付けやろう付けで一体にする形もある）。ボルト留めは、後でコアだけを交換できる。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：ガスケットの面圧、締付けトルクの均一さ

### OP80 漏れ試験（検査）

コアとタンクに空気圧をかけて水槽に沈め、泡で漏れ箇所を探す。圧力降下でも判定する。

- **設備**：—
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：試験圧と保持時間、漏れの有無、補修箇所の再試験

### OP90 枠・ファンシュラウド製作（接合）

コアを支える鋼製の枠と、ファンの周りを囲むシュラウド（風洞）を板金・溶接でつくる。

- **設備**：[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)、[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)、[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)
- **検査**：—
- **管理ポイント**：ファン先端とシュラウドのすき間、枠の直角度

### OP100 塗装（塗装）

枠とタンクを塗装し、コアは放熱を妨げない薄い塗膜で腐食から守る。

- **設備**：[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)
- **検査**：—
- **管理ポイント**：膜厚、フィンの目詰まり、塗り残し

### OP110 ファン組付け・振動確認（組立）

直径2m前後に及ぶ冷却ファンと、ベルトまたは電動機の駆動部、保護ガードを組み付け、回転させて振動を確かめる。

- **設備**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **検査**：[異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)
- **管理ポイント**：ファンのバランス、先端すき間、ベルト張力

## この部品で使う設備

加工・生産設備

- [専用組立機 ×2](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [プレスブレーキ（曲げ加工機） ×2](https://ygms3208.github.io/equipment/press-brake/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [引抜き・造管機](https://ygms3208.github.io/equipment/tube-drawing-machine/)

- [フィン成形機](https://ygms3208.github.io/equipment/fin-forming-machine/)

- [ロール成形機](https://ygms3208.github.io/equipment/roll-forming-machine/)

- [高速プレス](https://ygms3208.github.io/equipment/high-speed-press/)

- [ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)

- [アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

検査・測定・試験機

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)

## 発電機セット用大型ラジエータの加工法と工作機械を詳しく

[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[樹脂成形・成形加工とは](https://ygms3208.github.io/methods/molding/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[自動車の塗装とは](https://ygms3208.github.io/methods/painting/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)

---
出典：製造工程図鑑「発電機セット用大型ラジエータの製造工程」https://ygms3208.github.io/parts/genset-radiator/（更新 2026-10-19、CC BY-NC 4.0）
