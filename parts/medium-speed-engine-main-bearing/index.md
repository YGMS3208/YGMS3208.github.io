---
title: "中速機関主軸受メタルの製造工程｜接合から切削まで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/medium-speed-engine-main-bearing/
description: "中速機関主軸受メタルは接合→プレス→切削→表面処理の流れでつくられる。全7工程の内容と、使う工作機械・検査機、板厚などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用4ストローク中速機関](https://ygms3208.github.io/systems/marine-medium-speed-engine/)

# 中速機関主軸受メタルの製造工程

中速機関主軸受メタル

鋼裏金＋アルミ-すず合金（2層）／鋼裏金＋銅-鉛系合金＋めっき層（3層）

（図：中速機関主軸受メタルのイメージ（模式図））

- 工程：7
- 加工・生産設備：9
- 検査・測定：5
- 業界 舶用エンジン

クランク軸のジャーナルを油膜で支える半割りのすべり軸受。厚さ数mm〜十数mmの鋼の裏金の内側に軟らかい軸受合金を張り、3層メタルではさらに十数〜数十μmのめっき層（オーバレイ）を重ねる。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 中速機関主軸受メタルの工程と設備

### OP10 鋼板の準備（素材）

低炭素鋼の帯板・厚板を受け入れて切断し、軸受合金を張る面の油と酸化膜を落とす。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)
- **管理ポイント**：板厚、表面の清浄度、材料の成分

### OP20 軸受合金の接合（接合）

アルミ-すず合金は圧延で鋼板に圧着してから焼鈍で接合を強め、銅-鉛系合金は鋼板の上に粉末を散布して焼結・圧延するか、溶かして鋳込んで接合する。

- **設備**：[焼結炉](https://ygms3208.github.io/equipment/sintering-furnace/)、[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：接合の強さ（はく離）、合金層の厚さと組織、焼結の温度と雰囲気

### OP30 半円形への曲げ成形（プレス）

帯板を所定の長さに切り、型で半円形に曲げる。

- **設備**：[サーボプレス](https://ygms3208.github.io/equipment/servo-press/)
- **検査**：—
- **管理ポイント**：切断長さ（周長）、曲げの真円度、自由状態での開き（フリースプレッド）

### OP40 合わせ面・爪の加工（切削）

半割りの合わせ面を削ってはめ込んだときの締めしろ（クラッシュハイト）を決め、回り止めの爪と油穴・油溝を加工する。

- **設備**：[ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)、[立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)
- **検査**：—
- **管理ポイント**：クラッシュハイト、合わせ面の平行度、爪の位置

### OP50 内面の精密中ぐり（切削）

内面をダイヤモンドや超硬の単刃工具で中ぐりして肉厚をそろえ、合わせ面の近くを薄くする逃げ（クラッシュリリーフ）も加工する。

- **設備**：[ファインボーリング機](https://ygms3208.github.io/equipment/fine-boring-machine/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)
- **管理ポイント**：肉厚（公差数μm〜十数μm）、内面の粗さ、クラッシュリリーフの形

### OP60 めっき（オーバレイ）（表面処理）

3層メタルはニッケルの中間層をはさんで軟らかいめっき層をつけ、高負荷用にはスパッタで硬めの層をつけるものもある。最後にさびと傷を防ぐ薄いすずめっきをする。鉛を使わない材料への切替えが進んでいる。

- **設備**：[めっき設備](https://ygms3208.github.io/equipment/plating-line/)、[真空蒸着装置](https://ygms3208.github.io/equipment/vacuum-metallizing-system/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：めっきの厚さと組成、密着、ピンホール

### OP70 最終検査（検査）

決められた荷重をかけた状態でクラッシュハイトを測り、肉厚・外観・接合状態を全数確認する。

- **設備**：—
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)、[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：クラッシュハイト、肉厚、外観、全数の記録

## この部品で使う設備

加工・生産設備

- [立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)

- [ファインボーリング機](https://ygms3208.github.io/equipment/fine-boring-machine/)

- [ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)

- [サーボプレス](https://ygms3208.github.io/equipment/servo-press/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [焼結炉](https://ygms3208.github.io/equipment/sintering-furnace/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [真空蒸着装置](https://ygms3208.github.io/equipment/vacuum-metallizing-system/)

検査・測定・試験機

- [自動計測機（エア・電気マイクロ） ×2](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)

## 中速機関主軸受メタルの加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[立形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-machining-center/)

---
出典：製造工程図鑑「中速機関主軸受メタルの製造工程」https://ygms3208.github.io/parts/medium-speed-engine-main-bearing/（更新 2026-10-19、CC BY-NC 4.0）
