---
title: "同期発電機 固定子フレームの製造工程｜プレスから切削まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/generator-stator-frame/
description: "同期発電機固定子フレームはプレス→接合→熱処理→切削の流れでつくられる。全8工程の内容と、使う工作機械・検査機、切断面のドロス・熱影響などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[同期発電機](https://ygms3208.github.io/systems/synchronous-generator/)

# 同期発電機 固定子フレームの製造工程

同期発電機 固定子フレーム

一般構造用圧延鋼板（SS400相当）の溶接構造（小容量では鋳鉄製もある）

（図：同期発電機 固定子フレームのイメージ（模式図））

- 工程：8
- 加工・生産設備：12
- 検査・測定：4
- 業界 データセンター向け非常用発電

固定子鉄心を抱え、軸受ブラケット・機関側のアダプタ・端子箱を支える円筒形または箱形の枠。数百kVA〜数MVA級で外径1〜2m前後、重さ1〜数t。鉄心を受ける内径とブラケット嵌合部（インロー）の同軸度が、回転子とのすき間（エアギャップ）の均一さを左右する。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 同期発電機 固定子フレームの工程と設備

### OP10 鋼板の切断（素材）

端板（リング状の板）、リブ、外板、脚、吊り金具を鋼板からNC切断する。少量多品種のため、1枚の板に多くの部材を並べて（ネスティング）切り出す。

- **設備**：[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)、[プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)
- **検査**：—
- **管理ポイント**：切断面のドロス・熱影響、部材の寸法、開先の角度

### OP20 外板の曲げ（プレス）

円筒形のフレームは外板をロールで丸め、箱形のフレームは外板や端子箱の板をプレスブレーキで折り曲げる。

- **設備**：[ベンディングロール（板曲げロール）](https://ygms3208.github.io/equipment/plate-bending-roll/)、[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)
- **検査**：—
- **管理ポイント**：曲げ半径・真円度、板端の平らな残り、曲げ割れ

### OP30 組立・溶接（接合）

定盤の上の治具で端板・リブ・外板・脚を組んで仮付けし、ポジショナで向きを変えながら本溶接する。溶接の順番を決めてひずみを抑える。

- **設備**：[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)、[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：溶接ひずみ、溶込み不足・アンダーカット、脚の高さ、端板の平行度

### OP40 応力除去焼鈍（熱処理）

溶接の残留応力を除き、機械加工のあとや運転中に形が変わらないようにする。台車式の大型炉で600℃前後に加熱し、ゆっくり冷やす。振動を与えて応力を下げる方法（振動応力除去）を使う工場もある。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：—
- **管理ポイント**：加熱温度・保持時間、昇温・冷却速度、炉内の温度むら

### OP50 ブラスト・溶接部の検査（検査）

スケールやスパッタをブラストで落とし、脚や吊り金具など力のかかる溶接部を探傷する。

- **設備**：[ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)
- **検査**：[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)、[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：溶接割れ、溶込み不良、ブラスト後の表面状態

### OP60 内径・インローの旋削（切削）

立形旋盤のテーブルにフレームを立てて載せ、鉄心を受けるリブの内径、ブラケットがはまるインロー、端面を削る。届く範囲は同じ段取りで削り、反転するときは基準面で芯を出し直す。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：内径とインローの同軸度、端面の直角度・平行度、真円度（数十μm級）

### OP70 脚面・取付面の加工（切削）

据付けの脚面、端子箱や通風カバーの取付面、ボルト穴・タップを加工する。脚面から軸中心までの高さ（軸心高）は、エンジンとの芯合わせに効く。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)、[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)
- **検査**：—
- **管理ポイント**：軸心高、脚面の平面度、穴の位置

### OP80 寸法検査（検査）

内径とインローの同軸度、脚面からの軸心高、穴の位置を測る。大物は可搬式の測定機で機上や床の上で測る。

- **設備**：—
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：同軸度、軸心高、穴の位置

## この部品で使う設備

加工・生産設備

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)

- [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)

- [プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)

- [アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

- [ベンディングロール（板曲げロール）](https://ygms3208.github.io/equipment/plate-bending-roll/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)

## 同期発電機 固定子フレームの加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

---
出典：製造工程図鑑「同期発電機 固定子フレームの製造工程」https://ygms3208.github.io/parts/generator-stator-frame/（更新 2026-10-19、CC BY-NC 4.0）
