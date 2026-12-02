---
title: "カムシャフトの製造工程｜切削から研削まで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/camshaft/
description: "カムシャフトは切削→鍛造→研削の流れでつくられる。全7工程の内容と、使う工作機械・検査機、全長などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[エンジン](https://ygms3208.github.io/systems/engine/)

# カムシャフトの製造工程

カムシャフト

組立式（鋼管＋鍛造・焼結カム）／チルド鋳鉄

（図：カムシャフトのイメージ（模式図））

- 工程：7
- 加工・生産設備：8
- 検査・測定：2
- 搭載するパワートレイン ガソリン ×2 ディーゼル ×2 ハイブリッド ×2 軽 ×2 EV

バルブを開閉するカムを持つ軸。軽量な組立式カムが主流で、カムを鋼管に拡管・圧入で固定する。

## 部位と断面

1. 1
**カムロブ**バルブを押し開く偏心輪郭。プロフィール誤差・位相を管理
2. 2
**ジャーナル**ヘッドの軸受で支持。径・真円度
3. 3
**中空パイプ（組立式）**鋼管にロブを拡管・圧入で固定して軽量化
4. 4
**ベース円**バルブが閉じている区間。すき間調整の基準

## 7の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## カムシャフトの工程と設備

### OP10 パイプ切断・端部加工（切削）

鋼管を切断し、端部を加工する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：全長、端面

### OP20 カムロブ製造（鍛造）

カムを鍛造または焼結でつくり、軸穴を加工して焼き入れる。

- **設備**：[パーツフォーマ（冷間圧造機）](https://ygms3208.github.io/equipment/cold-former/)、[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)
- **検査**：—
- **管理ポイント**：硬さ、軸穴寸法

### OP30 カム組付け（拡管・圧入）（組立）

カムを位相を合わせて鋼管に通し、マンドレルで鋼管を内側から拡げて固定する。

- **設備**：[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)
- **検査**：—
- **管理ポイント**：カム位相、締結強度（すべりトルク）

### OP40 ジャーナル研削（研削）

ジャーナルを円筒研削する。

- **設備**：[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：—
- **管理ポイント**：径寸法、真円度、振れ

### OP50 カム研削（研削）

主軸回転に砥石台の送りを同期させ、カム形状を研削する。

- **設備**：[カム研削盤](https://ygms3208.github.io/equipment/camshaft-grinder/)
- **検査**：[シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)
- **管理ポイント**：カムプロフィール誤差、位相、研削焼け

### OP60 超仕上げ・洗浄（研削）

カム・ジャーナル面を仕上げて洗浄する。

- **設備**：[超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)、[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：—
- **管理ポイント**：表面粗さ、清浄度

### OP70 最終検査（検査）

形状・位相・焼割れを確認する。

- **設備**：—
- **検査**：[シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)、[渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)
- **管理ポイント**：カム位相、焼け

## この部品で使う設備

加工・生産設備

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [カム研削盤](https://ygms3208.github.io/equipment/camshaft-grinder/)

- [超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)

- [パーツフォーマ（冷間圧造機）](https://ygms3208.github.io/equipment/cold-former/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)

検査・測定・試験機

- [シャフト形状測定機 ×2](https://ygms3208.github.io/equipment/shaft-measuring-machine/)

- [渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)

## カムシャフトの加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[鍛造とは](https://ygms3208.github.io/methods/forging/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「カムシャフトの製造工程」https://ygms3208.github.io/parts/camshaft/（更新 2026-10-19、CC BY-NC 4.0）
