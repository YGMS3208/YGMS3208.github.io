---
title: "ドライブシャフト（等速ジョイント）の製造工程｜鍛造から研削まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/driveshaft-cv-joint/
description: "ドライブシャフト（等速ジョイント）は鍛造→切削→熱処理→研削の流れでつくられる。全8工程の内容と、使う工作機械・検査機、溝形状などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[駆動系](https://ygms3208.github.io/systems/drivetrain/)

# ドライブシャフト（等速ジョイント）の製造工程

ドライブシャフト（等速ジョイント）

機械構造用鋼（S53C等）・軸受鋼（ボール）

（図：ドライブシャフト（等速ジョイント）のイメージ（模式図））

- 工程：8
- 加工・生産設備：12
- 検査・測定：2
- 搭載するパワートレイン ガソリン ×2 ディーゼル ×4 ハイブリッド ×2 軽 ×2 EV ×2

デフからタイヤへ動力を伝える。角度がついても回転速度が変わらない等速ジョイント（外輪・内輪・ケージ・ボール）と軸で構成される。

## 部位と断面

1. 1
**外輪（アウターレース）**ボール溝を持つカップ。冷間しごき＋焼入れ＋研削
2. 2
**ブーツ**グリースを封入し泥水を防ぐ樹脂ベローズ
3. 3
**シャフト**両端スプライン。高周波焼入れ
4. 4
**内側ジョイント**伸縮を吸収するトリポード型など
5. 5
**ボール・ケージ・内輪**角度がついても等速で回転を伝える

## 8の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## ドライブシャフト（等速ジョイント）の工程と設備

### OP10 外輪鍛造（鍛造）

熱間鍛造後、冷間しごきでボール溝をほぼ最終形状まで成形する。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)、[冷間鍛造プレス](https://ygms3208.github.io/equipment/cold-forging-press/)
- **検査**：—
- **管理ポイント**：溝形状、寸法

### OP20 外輪旋削・スプライン転造（切削）

外輪の軸部を旋削し、スプラインを転造する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[転造盤](https://ygms3208.github.io/equipment/form-rolling-machine/)
- **検査**：—
- **管理ポイント**：振れ、オーバーピン寸法

### OP30 高周波焼入れ（熱処理）

ボール溝と軸部を高周波焼入れする。

- **設備**：[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)
- **検査**：—
- **管理ポイント**：硬化層深さ、焼割れ

### OP40 ボール溝仕上げ（研削）

ボール溝を研削または焼入れ鋼切削（ハードミーリング）で仕上げる。

- **設備**：[ボール溝研削盤](https://ygms3208.github.io/equipment/ball-track-grinder/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：溝ピッチ・形状

### OP50 内輪・ケージ加工（切削）

内輪は鍛造→旋削→焼入れ→研削、ケージは鋼管→窓抜き→熱処理→研削でつくる。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[順送プレス](https://ygms3208.github.io/equipment/progressive-die-press/)、[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：—
- **管理ポイント**：球面形状、窓寸法

### OP60 ボール製造（研削）

線材を冷間圧造で球にし、熱処理後に研削・ラッピングで真球にする。

- **設備**：[パーツフォーマ（冷間圧造機）](https://ygms3208.github.io/equipment/cold-former/)、[ボール研削盤](https://ygms3208.github.io/equipment/steel-ball-grinder/)
- **検査**：—
- **管理ポイント**：真球度、径のばらつき

### OP70 組立（組立）

ボールを組み込み、グリースを定量封入し、ブーツをバンドで締める。

- **設備**：[液体充填装置](https://ygms3208.github.io/equipment/fluid-filling-machine/)、[かしめ機](https://ygms3208.github.io/equipment/staking-machine/)
- **検査**：—
- **管理ポイント**：グリース量、バンド締付け

### OP80 検査（検査）

回転トルクとガタ、作動角を確認する。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：作動のスムーズさ、ガタ

## この部品で使う設備

加工・生産設備

- [NC旋盤 ×2](https://ygms3208.github.io/equipment/cnc-lathe/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [ボール溝研削盤](https://ygms3208.github.io/equipment/ball-track-grinder/)

- [ボール研削盤](https://ygms3208.github.io/equipment/steel-ball-grinder/)

- [転造盤](https://ygms3208.github.io/equipment/form-rolling-machine/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [冷間鍛造プレス](https://ygms3208.github.io/equipment/cold-forging-press/)

- [パーツフォーマ（冷間圧造機）](https://ygms3208.github.io/equipment/cold-former/)

- [順送プレス](https://ygms3208.github.io/equipment/progressive-die-press/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [かしめ機](https://ygms3208.github.io/equipment/staking-machine/)

- [液体充填装置](https://ygms3208.github.io/equipment/fluid-filling-machine/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

## ドライブシャフト（等速ジョイント）の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「ドライブシャフト（等速ジョイント）の製造工程」https://ygms3208.github.io/parts/driveshaft-cv-joint/（更新 2026-10-19、CC BY-NC 4.0）
