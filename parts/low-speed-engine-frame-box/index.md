---
title: "架構（フレームボックス）の製造工程｜接合から切削まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/low-speed-engine-frame-box/
description: "架構（フレームボックス）は接合→熱処理→切削の流れでつくられる。全9工程の内容と、使う工作機械・検査機、材料の照合などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用2ストローク低速主機](https://ygms3208.github.io/systems/marine-two-stroke-engine/)

# 架構（フレームボックス）の製造工程

架構（フレームボックス）

圧延鋼板（溶接構造）

（図：架構（フレームボックス）のイメージ（模式図））

- 工程：9
- 加工・生産設備：9
- 検査・測定：4
- 業界 舶用エンジン

台板の上に載り、クロスヘッドの上下運動を案内するガイド面を持つ箱形の骨組み。クランク室の側壁と点検口も兼ねる。A形のフレーム（コラム）を気筒ごとに並べる方式と一体の箱形にする方式があり、いずれも厚板の溶接構造が主流。重さ数十〜百t超。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 架構（フレームボックス）の工程と設備

### OP10 鋼板の切断・開先加工（素材）

厚板を受け入れ、NC切断で側板・隔壁・ガイド部材を切り出して開先を付ける。

- **設備**：[プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)
- **検査**：[材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)
- **管理ポイント**：材料の照合、切断精度、開先形状、部材の識別

### OP20 小組溶接（接合）

隔壁やガイド面を受ける部材など、小さなブロックを先に溶接して検査する。

- **設備**：[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)
- **検査**：—
- **管理ポイント**：予熱、溶接ひずみ、溶込み

### OP30 大組溶接（接合）

小組ブロックと側板を箱形に組み上げ、長い継手をサブマージアーク溶接、残りを炭酸ガス・MAG溶接で仕上げる。

- **設備**：[サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)、[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：溶接順序とひずみ、ガイド面部材の位置、溶接欠陥

### OP40 溶接部の検査（検査）

ガイド面まわりなど荷重のかかる溶接部を、超音波と磁粉で調べる。

- **設備**：—
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：欠陥の判定基準、検査範囲、補修後の再検査

### OP50 応力除去焼鈍（熱処理）

溶接の残留応力を除き、ガイド面の加工後に形が変わらないようにする。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：—
- **管理ポイント**：温度・保持時間、冷却速度、焼鈍後の変形

### OP60 上下面の加工（切削）

台板と合わせる下面、シリンダフレームを載せる上面を長尺のまま加工する。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：上下面の平行度、平面度、高さ寸法

### OP70 クロスヘッドガイド面の加工（切削）

気筒ごとに、クロスヘッドのガイドシューが滑る案内面（ガイド面）を、平行・直角に仕上げる。長いラムやアングルヘッドを箱の内側まで差し込んで削る。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：ガイド面の平行度・真直度、ガイド面と下面の直角度、気筒間ピッチ、表面粗さ

### OP80 タイボルト通し部・取付け面の加工（切削）

タイボルトが通る部分の座面、点検口や逃がし弁の取付け面、配管の取付け穴を加工する。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：タイボルト通し部の位置、取付け面の平面度、ねじ精度

### OP90 寸法検査・清掃・塗装（検査）

ガイド面の位置と全体寸法を測って記録し、内部を清掃して耐油塗装を施す。

- **設備**：[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：寸法記録、内部の清浄度、塗膜

## この部品で使う設備

加工・生産設備

- [門形マシニングセンタ ×2](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [横中ぐりフライス盤 ×2](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)

- [サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)

- [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)

- [プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)

- [アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

検査・測定・試験機

- [レーザトラッカ ×2](https://ygms3208.github.io/equipment/laser-tracker/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)

## 架構（フレームボックス）の加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

---
出典：製造工程図鑑「架構（フレームボックス）の製造工程」https://ygms3208.github.io/parts/low-speed-engine-frame-box/（更新 2026-10-19、CC BY-NC 4.0）
