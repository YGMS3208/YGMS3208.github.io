---
title: "低速機関シリンダライナの製造工程｜鋳造から研削まで10工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/low-speed-engine-cylinder-liner/
description: "低速機関シリンダライナは鋳造→熱処理→切削→研削の流れでつくられる。全10工程の内容と、使う工作機械・検査機、化学成分（Cr・Mo・Vなど）などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用2ストローク低速主機](https://ygms3208.github.io/systems/marine-two-stroke-engine/)

# 低速機関シリンダライナの製造工程

低速機関シリンダライナ

特殊鋳鉄（Cr・Mo・Cu・Vなどを加えた片状黒鉛鋳鉄）

（図：低速機関シリンダライナのイメージ（模式図））

- 工程：10
- 加工・生産設備：11
- 検査・測定：7
- 業界 舶用エンジン

ピストンが往復する筒。内径30〜95cm級・長さ数m・重さ数t〜10t超で、下部に掃気を取り込む掃気ポート、上部の厚いつばに冷却穴（ボアクーリング）、中段にシリンダ油の注油穴を持つ。

## 10の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 低速機関シリンダライナの工程と設備

### OP10 溶解・成分調整（鋳造）

誘導炉で溶かした鋳鉄に合金元素を加え、成分と温度を確かめる。

- **設備**：[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)、[溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)
- **検査**：[溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)
- **管理ポイント**：化学成分（Cr・Mo・Vなど）、注湯温度、接種の効果

### OP20 鋳造（鋳造）

回転する金型に溶湯を注ぎ、遠心力で緻密な筒をつくる遠心鋳造か、砂型に立てて鋳込む方法でつくる（つば部の形や大きさ、工場によって異なる）。

- **設備**：[遠心鋳造機](https://ygms3208.github.io/equipment/centrifugal-casting-machine/)、[自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)
- **検査**：—
- **管理ポイント**：回転数・注湯速度、黒鉛の形と大きさ、内面の不純物層の取り代、鋳巣

### OP30 焼鈍・組織検査（熱処理）

鋳造応力を除く焼鈍を行い、試験片で組織と硬さを確かめる。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：[金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)、[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さ（HB200〜260前後）、黒鉛組織、引張強さ

### OP40 荒旋削（切削）

大型の旋盤で外径・内径・つばを荒削りし、肉厚をそろえる。

- **設備**：[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)、[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：取り代の均一、肉厚の偏り、鋳造欠陥の発見

### OP50 掃気ポートの加工（切削）

ライナ下部の周りに並ぶ掃気ポートを、シリンダ内に旋回流ができるよう斜めの角度でフライス加工する。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)、[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：—
- **管理ポイント**：ポートの角度・幅・高さ（掃気の旋回流）、縁の面取り（ピストンリングの引っ掛かり防止）、割出し精度

### OP60 冷却穴（ボアクーリング）の加工（切削）

上部の厚いつばに、燃焼室の近くまで冷却水を通す細長い穴を斜めに多数あける。

- **設備**：[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：穴の位置・角度（内面までの肉厚）、穴の交差位置、穴内のバリ

### OP70 注油穴・注油溝の加工（切削）

中段にシリンダ油を送る注油穴（注油弁＝クイルの取付け穴）と、内面に油を広げる溝を加工する。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：穴の位置と角度、ねじ精度、溝の形、内面側の穴の縁のバリ（リングの損傷防止）

### OP80 仕上げ旋削（切削）

内径、外周の合わせ面、Oリング溝、つばの座面を仕上げる。内面に細かい波形を旋削で付けてからホーニングする設計もある。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)、[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)
- **検査**：—
- **管理ポイント**：内径・真円度・円筒度、Oリング溝の寸法、つば座面の平面度と直角度

### OP90 内面ホーニング（研削）

大型のホーニング盤で内面を仕上げ、油を保持する適度な粗さと交差した条痕（クロスハッチ）を付ける。

- **設備**：[ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：粗さ（なじみに必要な適度な粗さ）、真円度・円筒度、クロスハッチの角度

### OP100 水圧試験・最終検査（検査）

冷却部に水圧をかけて漏れを確かめ、内外径や穴位置を測り、表面を探傷してから防錆する。

- **設備**：—
- **検査**：[水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)、[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)
- **管理ポイント**：水圧での漏れ・にじみ、内径寸法の記録、表面欠陥、防錆

## この部品で使う設備

加工・生産設備

- [横中ぐりフライス盤 ×3](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [立形旋盤 ×2](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [大型旋盤（重切削） ×2](https://ygms3208.github.io/equipment/heavy-duty-lathe/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)

- [遠心鋳造機](https://ygms3208.github.io/equipment/centrifugal-casting-machine/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)

- [溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)

- [水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)

## 低速機関シリンダライナの加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

---
出典：製造工程図鑑「低速機関シリンダライナの製造工程」https://ygms3208.github.io/parts/low-speed-engine-cylinder-liner/（更新 2026-10-19、CC BY-NC 4.0）
