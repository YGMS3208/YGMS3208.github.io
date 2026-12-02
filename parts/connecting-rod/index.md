---
title: "コネクティングロッドの製造工程｜鍛造から切削まで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/connecting-rod/
description: "コネクティングロッドは鍛造→研削→切削→接合の流れでつくられる。全7工程の内容と、使う工作機械・検査機、欠肉などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[エンジン](https://ygms3208.github.io/systems/engine/)

# コネクティングロッドの製造工程

コネクティングロッド

炭素鋼・非調質鋼（C70S6等）／焼結鍛造

（図：コネクティングロッドのイメージ（模式図））

- 工程：7
- 加工・生産設備：11
- 検査・測定：4
- 搭載するパワートレイン ガソリン ×4 ディーゼル ×4 ハイブリッド ×4 軽 ×3 EV

ピストンとクランクをつなぐ。大端部をあえて割って分割する「破断分割（クラッキング）」工法が主流で、合わせ面の加工と位置決めピンが不要になる。

## 部位と断面

1. 1
**大端部**クランクピンに付く。破断分割したキャップとボルト締結
2. 2
**小端部**ピストンピンが通る。ブッシュ圧入の場合も
3. 3
**I形ビーム**軽量で曲げに強い断面
4. 4
**破断面**割った凹凸で位置決め（ピン不要）
5. 5
**コンロッドボルト**塑性域角度締めで締結

## 7の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## コネクティングロッドの工程と設備

### OP10 熱間鍛造（鍛造）

棒鋼を加熱し、ロッド形状に鍛造する。

- **設備**：[誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)、[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：欠肉、重量ばらつき

### OP20 バリ抜き・ショット・探傷（鍛造）

バリを抜き、ショットで表面を整え、割れを確認する。

- **設備**：[トリミングプレス](https://ygms3208.github.io/equipment/trim-press/)、[ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)
- **検査**：[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：鍛造割れ、表面欠陥

### OP30 両面研削（研削）

大端・小端の両面を同時研削し、厚さと平行度を出す。

- **設備**：[両頭平面研削盤](https://ygms3208.github.io/equipment/double-disc-grinder/)
- **検査**：—
- **管理ポイント**：厚さ、平行度

### OP40 大端・小端穴、ボルト穴加工（切削）

大端・小端穴を荒加工し、ボルト穴とねじを加工する。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[トランスファーマシン・専用機](https://ygms3208.github.io/equipment/transfer-machine/)
- **検査**：—
- **管理ポイント**：中心間距離、ねじ精度

### OP50 破断分割（クラッキング）（接合）

大端部の内側にレーザでノッチを入れ、くさびで引張って破断させ、キャップと本体に分ける。破断面の凹凸で位置が決まる。

- **設備**：[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)、[破断分割装置](https://ygms3208.github.io/equipment/fracture-splitting-machine/)
- **検査**：—
- **管理ポイント**：破断面の欠け・異物、再組付け精度

### OP60 ボルト締結・大端仕上げ（研削）

キャップをボルトで締結し、大端・小端穴をホーニングで仕上げる。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)、[ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)
- **管理ポイント**：真円度、中心間距離、大小端の平行度・ねじれ

### OP70 重量選別・検査（検査）

大端・小端の重量を測ってランク分けする（バランス取りの代わり）。

- **設備**：—
- **検査**：[重量測定・選別機](https://ygms3208.github.io/equipment/weight-sorting-machine/)、[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：重量ランク、外観

## この部品で使う設備

加工・生産設備

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [トランスファーマシン・専用機](https://ygms3208.github.io/equipment/transfer-machine/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [両頭平面研削盤](https://ygms3208.github.io/equipment/double-disc-grinder/)

- [ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)

- [トリミングプレス](https://ygms3208.github.io/equipment/trim-press/)

- [ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)

- [破断分割装置](https://ygms3208.github.io/equipment/fracture-splitting-machine/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

検査・測定・試験機

- [自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [重量測定・選別機](https://ygms3208.github.io/equipment/weight-sorting-machine/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

## コネクティングロッドの加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[専用機・トランスファーマシンの構造と仕組み](https://ygms3208.github.io/machine-tools/transfer-machine/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)

---
出典：製造工程図鑑「コネクティングロッドの製造工程」https://ygms3208.github.io/parts/connecting-rod/（更新 2026-10-19、CC BY-NC 4.0）
