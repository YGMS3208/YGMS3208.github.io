---
title: "ハブベアリング（第3世代）の製造工程｜鍛造から研削まで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/hub-bearing/
description: "ハブベアリング（第3世代）は鍛造→切削→熱処理→研削の流れでつくられる。全7工程の内容と、使う工作機械・検査機、欠肉などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-11-25
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[シャシー](https://ygms3208.github.io/systems/chassis/)

# ハブベアリング（第3世代）の製造工程

ハブベアリング（第3世代）

機械構造用炭素鋼（S55C等）・軸受鋼（SUJ2）

（図：ハブベアリング（第3世代）のイメージ（模式図））

- 工程：7
- 加工・生産設備：8
- 検査・測定：4
- 搭載するパワートレイン ガソリン ×4 ディーゼル ×4 ハイブリッド ×4 軽 ×4 EV ×4

車輪を回転自在に支える軸受とハブを一体にしたユニット。軌道面の研削・超仕上げと、かしめによる予圧付与が要。

## 部位と断面

1. 1
**ハブフランジ**ホイール・ディスクの取付面。振れ管理
2. 2
**外輪（車体取付フランジ）**ナックルに締結する
3. 3
**軌道面**玉が転がる面。高周波焼入れ＋研削＋超仕上げ
4. 4
**玉（2列）**アンギュラ玉軸受。予圧を付与
5. 5
**かしめ部**内輪をハブ端部の揺動かしめで固定
6. 6
**ハブボルト**ホイールを締結

## 転がりを3Dで見る

外輪の一部を切り欠いています。内輪が回ると、玉と保持器がどう動くかを確かめられます。

## 7の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## ハブベアリング（第3世代）の工程と設備

### OP10 鍛造（鍛造）

外輪（フランジ付き）とハブ輪を熱間鍛造する。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：欠肉、寸法

### OP20 旋削（切削）

旋削で形状をつくる。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：取り代、振れ

### OP30 高周波焼入れ（熱処理）

軌道面とシール部を高周波焼入れする。

- **設備**：[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)
- **検査**：—
- **管理ポイント**：硬化層、焼割れ

### OP40 軌道面研削（研削）

外輪は内面研削、ハブ輪は外径アンギュラ研削で軌道面を仕上げる。

- **設備**：[内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)、[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)
- **管理ポイント**：軌道径、真円度、溝R

### OP50 超仕上げ（研削）

砥石を揺動させて軌道面を鏡面近くまで仕上げる。

- **設備**：[超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：表面粗さ、転がり寿命

### OP60 組立・かしめ（組立）

ボールと内輪を組み込み、ハブ輪の端をかしめて固定し、予圧を与える。

- **設備**：[かしめ機](https://ygms3208.github.io/equipment/staking-machine/)、[液体充填装置](https://ygms3208.github.io/equipment/fluid-filling-machine/)
- **検査**：—
- **管理ポイント**：予圧、かしめ形状

### OP70 機能検査（検査）

回転トルク、予圧、異音、ABSセンサ用エンコーダの出力を確認する。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)、[軸受音響検査機](https://ygms3208.github.io/equipment/bearing-noise-tester/)
- **管理ポイント**：予圧、異音、エンコーダ出力

## この部品で使う設備

加工・生産設備

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)

- [超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [かしめ機](https://ygms3208.github.io/equipment/staking-machine/)

- [液体充填装置](https://ygms3208.github.io/equipment/fluid-filling-machine/)

検査・測定・試験機

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

- [軸受音響検査機](https://ygms3208.github.io/equipment/bearing-noise-tester/)

## ハブベアリング（第3世代）の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[内面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/internal-grinder/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「ハブベアリング（第3世代）の製造工程」https://ygms3208.github.io/parts/hub-bearing/（更新 2026-11-25、CC BY-NC 4.0）
