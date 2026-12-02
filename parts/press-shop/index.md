---
title: "プレス工場の製造工程｜プレスなど8工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/press-shop/
description: "プレス工場はプレスの流れでつくられる。全8工程の内容と、使う工作機械・検査機、板厚公差などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[完成車工場](https://ygms3208.github.io/systems/vehicle-assembly/)

# プレス工場の製造工程

プレス工場

冷延鋼板（270〜590MPa）・合金化溶融亜鉛めっき鋼板（GA）・アルミ板（6000系）

（図：プレス工場のイメージ（模式図））

- 工程：8
- 加工・生産設備：11
- 検査・測定：5
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

サイドパネル、ルーフ、フード、ドア、フロアなど大物パネルを内製する。1ラインで毎分15〜20ショット前後、金型は1車種で数百型。外板は面品質、骨格は寸法と割れが勝負どころ。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## プレス工場の工程と設備

### OP10 コイル受入・保管（物流）

製鉄所から鋼板コイル（5〜20t）を受け入れ、ミルシートと照合して保管する。材料ロットはパネルまでトレースされる。

- **設備**：[コイル搬送設備](https://ygms3208.github.io/equipment/coil-handling-system/)
- **検査**：[材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)
- **管理ポイント**：板厚公差、めっき付着量、表面キズ・錆、材料ロットのトレーサビリティ

### OP20 ブランキング（プレス）

コイルをアンコイラで巻き戻し、レベラで平坦化して所定形状のブランクに打ち抜く。金型レスのレーザブランキングも普及している。

- **設備**：[ブランキングライン](https://ygms3208.github.io/equipment/blanking-line/)、[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)、[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：バリ高さ、ブランク寸法、異物（打痕の原因）、ネスティングによる歩留まり

### OP30 絞り成形（ドロー）（プレス）

第1工程。ブランクをしわ押さえ（クッション）で拘束しながら立体形状に絞る。成形性の9割がこの工程で決まる。

- **設備**：[タンデムプレスライン](https://ygms3208.github.io/equipment/tandem-press-line/)、[トランスファープレス](https://ygms3208.github.io/equipment/transfer-press/)、[プレス金型](https://ygms3208.github.io/equipment/stamping-die/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：割れ・しわ・面ひずみ、クッション圧と潤滑、ビード設計、材料流入量

### OP40 トリム・ピアス（プレス）

第2〜3工程。余肉を切り落とし、穴を抜く。斜め方向の穴はカム機構付き金型で加工する。

- **設備**：[タンデムプレスライン](https://ygms3208.github.io/equipment/tandem-press-line/)
- **検査**：—
- **管理ポイント**：バリ、穴位置精度、カス上がり（打痕の原因）、刃物の摩耗

### OP50 フランジ・リストライク（プレス）

最終工程。縁を曲げてフランジを立て、形状を修正（リストライク）して寸法を出す。スプリングバックを金型で見込む。

- **設備**：[タンデムプレスライン](https://ygms3208.github.io/equipment/tandem-press-line/)
- **検査**：—
- **管理ポイント**：スプリングバック見込み、寸法精度（±0.5mm級）、フランジ角度

### OP60 パネル検査（検査）

外板は目視・触感・油砥石で面ひずみを確認し、骨格は検査治具と3D測定で寸法を確認する。

- **設備**：—
- **検査**：[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)、[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[面ひずみ検査装置](https://ygms3208.github.io/equipment/panel-surface-inspection/)
- **管理ポイント**：外板の面ひずみ（数十μmの凹凸でも塗装後に目立つ）、割れ・ネッキング、寸法

### OP70 搬出・パレタイズ（物流）

ラインエンドでパネルを専用パレットに積み付け、溶接工場へ搬送する。

- **設備**：[ハンドリングロボット](https://ygms3208.github.io/equipment/material-handling-robot/)、[AGV・搬送装置](https://ygms3208.github.io/equipment/agv-material-handling/)
- **検査**：—
- **管理ポイント**：積付け時の打痕・キズ、在庫と段取り替え計画

### OP80 金型保全・トライ（保全）

金型の摩耗部を肉盛り・研磨で補修し、トライプレスで当たりを確認する。新型立上げでは金型加工機が主役になる。

- **設備**：[トライプレス（スポッティングプレス）](https://ygms3208.github.io/equipment/die-spotting-press/)、[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：型寿命、刃先の欠け・摩耗、段取り時間

## この部品で使う設備

加工・生産設備

- [タンデムプレスライン ×3](https://ygms3208.github.io/equipment/tandem-press-line/)

- [門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [ブランキングライン](https://ygms3208.github.io/equipment/blanking-line/)

- [トランスファープレス](https://ygms3208.github.io/equipment/transfer-press/)

- [プレス金型](https://ygms3208.github.io/equipment/stamping-die/)

- [トライプレス（スポッティングプレス）](https://ygms3208.github.io/equipment/die-spotting-press/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [AGV・搬送装置](https://ygms3208.github.io/equipment/agv-material-handling/)

- [コイル搬送設備](https://ygms3208.github.io/equipment/coil-handling-system/)

- [ハンドリングロボット](https://ygms3208.github.io/equipment/material-handling-robot/)

検査・測定・試験機

- [三次元測定機 ×2](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [画像検査装置 ×2](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)

- [面ひずみ検査装置](https://ygms3208.github.io/equipment/panel-surface-inspection/)

- [材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)

## プレス工場の加工法と工作機械を詳しく

[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)[ロボットによるワーク着脱の構造と仕組み](https://ygms3208.github.io/machine-tools/automation/robot-loading/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

---
出典：製造工程図鑑「プレス工場の製造工程」https://ygms3208.github.io/parts/press-shop/（更新 2026-10-19、CC BY-NC 4.0）
