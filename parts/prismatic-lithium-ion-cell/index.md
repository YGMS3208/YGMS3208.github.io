---
title: "リチウムイオン電池セル（角形）の製造工程｜電極加工から接合まで11工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/
description: "リチウムイオン電池セル（角形）は電極加工→接合の流れでつくられる。全11工程の内容と、使う工作機械・検査機、分散状態などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[電動化ユニット](https://ygms3208.github.io/systems/electrified-powertrain/)

# リチウムイオン電池セル（角形）の製造工程

リチウムイオン電池セル（角形）

正極：NCM・LFP＋導電助剤＋PVDF／負極：黒鉛＋CMC・SBR／セパレータ・電解液・アルミ缶

（図：リチウムイオン電池セル（角形）のイメージ（模式図））

- 工程：11
- 加工・生産設備：11
- 検査・測定：8
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 約60セル 軽 EV 約100セル

電極をつくる前工程、セルに組み立てる中工程、化成・検査の後工程に分かれる。ドライルームと異物管理が品質を左右する。

## 11の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## リチウムイオン電池セル（角形）の工程と設備

### OP10 電極スラリー混練（化学）

活物質・導電助剤・バインダを溶媒と混ぜてスラリーにする。正極はNMP系、負極は水系が一般的。

- **設備**：[電極スラリー混練機](https://ygms3208.github.io/equipment/electrode-slurry-mixer/)
- **検査**：[スラリー物性測定器](https://ygms3208.github.io/equipment/slurry-analyzer/)
- **管理ポイント**：分散状態、粘度、固形分、異物（金属粉）

### OP20 塗工・乾燥（化学）

銅箔・アルミ箔の両面にスラリーを塗り、長い乾燥炉で溶媒を飛ばす。NMPは回収する。

- **設備**：[電極塗工・乾燥機](https://ygms3208.github.io/equipment/electrode-coater/)
- **検査**：[目付・厚み計（インライン）](https://ygms3208.github.io/equipment/coating-weight-gauge/)、[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：目付ばらつき（±1%程度）、塗工端部の形状、乾燥ムラ

### OP30 プレス（カレンダー）（化学）

ロールで圧延して電極を所定の密度・厚みにする。

- **設備**：[ロールプレス機](https://ygms3208.github.io/equipment/electrode-roll-press/)
- **検査**：[目付・厚み計（インライン）](https://ygms3208.github.io/equipment/coating-weight-gauge/)
- **管理ポイント**：電極密度、厚み、しわ・破断

### OP40 スリット（化学）

電極を製品幅に切断する。切断バリはセパレータを突き破り短絡の原因になる。

- **設備**：[スリッター](https://ygms3208.github.io/equipment/electrode-slitter/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：バリ、金属異物、幅

### OP50 真空乾燥（化学）

電極中の水分をppmレベルまで除く。

- **設備**：[真空乾燥炉](https://ygms3208.github.io/equipment/vacuum-drying-oven/)
- **検査**：—
- **管理ポイント**：水分量

### OP60 巻回・積層（組立）

正極・セパレータ・負極を扁平に巻くか、交互に積み重ねる。

- **設備**：[巻回・積層機](https://ygms3208.github.io/equipment/cell-winding-stacking-machine/)
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)、[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：電極の位置ずれ、しわ、異物混入

### OP70 タブ溶接・缶挿入（接合）

多層の電極箔の束を超音波溶接でまとめ、端子に溶接して缶に入れる。

- **設備**：[超音波溶接機](https://ygms3208.github.io/equipment/ultrasonic-welding-machine/)、[レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)
- **検査**：—
- **管理ポイント**：溶接強度、箔の破れ、スパッタ

### OP80 封口溶接（接合）

缶と蓋を全周レーザ溶接で封じる。

- **設備**：[レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)
- **検査**：[ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)
- **管理ポイント**：溶込み、気密、スパッタ

### OP90 注液（化学）

露点−40℃以下のドライルームで、真空・加圧を繰り返して電解液を電極に染み込ませる。

- **設備**：[注液装置](https://ygms3208.github.io/equipment/electrolyte-filling-machine/)、[ドライルーム](https://ygms3208.github.io/equipment/dry-room/)
- **検査**：—
- **管理ポイント**：注液量、含浸時間、水分

### OP100 化成・エージング（化学）

初回充電で負極表面に保護膜（SEI）をつくり、高温で寝かせて安定させる。数日〜数週間かかる。

- **設備**：[充放電装置](https://ygms3208.github.io/equipment/battery-formation-system/)
- **検査**：—
- **管理ポイント**：充電条件、エージング温度・時間

### OP110 封止・検査・グレーディング（検査）

ガス抜き後に封止し、電圧・内部抵抗・自己放電で選別する。

- **設備**：—
- **検査**：[電池特性測定器](https://ygms3208.github.io/equipment/battery-cell-tester/)、[X線CT](https://ygms3208.github.io/equipment/industrial-ct-scanner/)
- **管理ポイント**：容量ランク、自己放電不良の流出防止

## この部品で使う設備

加工・生産設備

- [レーザ溶接機 ×2](https://ygms3208.github.io/equipment/laser-welding-machine/)

- [超音波溶接機](https://ygms3208.github.io/equipment/ultrasonic-welding-machine/)

- [電極スラリー混練機](https://ygms3208.github.io/equipment/electrode-slurry-mixer/)

- [電極塗工・乾燥機](https://ygms3208.github.io/equipment/electrode-coater/)

- [ロールプレス機](https://ygms3208.github.io/equipment/electrode-roll-press/)

- [スリッター](https://ygms3208.github.io/equipment/electrode-slitter/)

- [真空乾燥炉](https://ygms3208.github.io/equipment/vacuum-drying-oven/)

- [巻回・積層機](https://ygms3208.github.io/equipment/cell-winding-stacking-machine/)

- [注液装置](https://ygms3208.github.io/equipment/electrolyte-filling-machine/)

- [ドライルーム](https://ygms3208.github.io/equipment/dry-room/)

- [充放電装置](https://ygms3208.github.io/equipment/battery-formation-system/)

検査・測定・試験機

- [画像検査装置 ×2](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [目付・厚み計（インライン） ×2](https://ygms3208.github.io/equipment/coating-weight-gauge/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [X線CT](https://ygms3208.github.io/equipment/industrial-ct-scanner/)

- [ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)

- [スラリー物性測定器](https://ygms3208.github.io/equipment/slurry-analyzer/)

- [電池特性測定器](https://ygms3208.github.io/equipment/battery-cell-tester/)

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

## リチウムイオン電池セル（角形）の加工法と工作機械を詳しく

[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)

---
出典：製造工程図鑑「リチウムイオン電池セル（角形）の製造工程」https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/（更新 2026-10-19、CC BY-NC 4.0）
