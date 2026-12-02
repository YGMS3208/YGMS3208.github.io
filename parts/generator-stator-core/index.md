---
title: "同期発電機 固定子鉄心の製造工程｜プレスから接合まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/generator-stator-core/
description: "同期発電機固定子鉄心はプレス→表面処理→接合の流れでつくられる。全8工程の内容と、使う工作機械・検査機、板厚のばらつきなどの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[同期発電機](https://ygms3208.github.io/systems/synchronous-generator/)

# 同期発電機 固定子鉄心の製造工程

同期発電機 固定子鉄心

無方向性電磁鋼板（板厚0.5mm前後、絶縁皮膜付き）・締付け板（鋼板）

（図：同期発電機 固定子鉄心のイメージ（模式図））

- 工程：8
- 加工・生産設備：8
- 検査・測定：3
- 業界 データセンター向け非常用発電

薄い電磁鋼板を数百〜数千枚積み重ねて加圧し、一体にした鉄心。内径側のスロットにコイルを納める。外径0.6〜1.5m前後。1枚ごとの絶縁を保って渦電流を抑えるのが要で、バリや溶接・機械加工による鉄板どうしの短絡を嫌う。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 同期発電機 固定子鉄心の工程と設備

### OP10 受入・ブランク切断（素材）

電磁鋼板コイルの鉄損・板厚・皮膜を確認し、巻き戻して平らにし、決まった大きさの角板（ブランク）に切断する。

- **設備**：[ブランキングライン](https://ygms3208.github.io/equipment/blanking-line/)
- **検査**：[材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)
- **管理ポイント**：板厚のばらつき、鉄損、皮膜の傷

### OP20 打抜き（プレス）

外径が小さいものは全周を一度に抜く複合型を使い、大きいものは円板を回しながらスロットを1つずつ抜くノッチングを使う。コイル幅を超える大きな鉄心は扇形のセグメントに分けて抜く。

- **設備**：[プレス金型](https://ygms3208.github.io/equipment/stamping-die/)、[高速プレス](https://ygms3208.github.io/equipment/high-speed-press/)、[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)
- **検査**：—
- **管理ポイント**：バリ高さ（数十μm以下）、スロットの寸法・ピッチ、型の摩耗（再研削の時期）

### OP30 バリ取り・絶縁補修（表面処理）

ブラシやロールでバリを押さえ、必要に応じて絶縁ワニスを追加で塗って焼き付ける。

- **設備**：[バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)、[乾燥・焼付炉](https://ygms3208.github.io/equipment/paint-curing-oven/)
- **検査**：—
- **管理ポイント**：バリ高さ、絶縁皮膜の厚さ、層間抵抗

### OP40 積層（組立）

スロットの位置を合わせる案内棒（スロットバー）とマンドレルを立てた治具に、締付け板から1枚ずつ積む。機種によっては数十mmごとにダクトピースを挟み、冷却風が抜ける通風ダクトをつくる。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：枚数・積厚（重量でも確認）、スロットの段差、通風ダクトの位置

### OP50 加圧（組立）

油圧で決まった面圧まで押し付けて積厚を測る。加圧と積み足しを数回くり返し、締まり具合を確かめる。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：加圧力、積厚、除荷後の戻り量

### OP60 外周溶接（コアパック化）（接合）

加圧したまま外周の溝にバー（キーバー）を当てて溶接するか外周を直接溶接し、締付け板と一体の鉄心（コアパック）にする。鉄心をフレームの中で直接積み、フレームのリブに溶接する方式もある。

- **設備**：[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)
- **検査**：—
- **管理ポイント**：溶接による鉄板どうしの短絡範囲、溶接ひずみ、内径の変化

### OP70 寸法・スロットの検査（検査）

内径とスロットの通りをゲージで確かめ、はみ出した鉄板はやすりで整える。内径を削ると鉄板どうしがつながって短絡するため、原則として内径は機械加工しない。

- **設備**：—
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：内径の真円度、スロットの段差、積厚

### OP80 鉄心試験（検査）

仮の励磁線を内径に通して運転時に近い磁束を流し、鉄板間の短絡で熱くなる箇所を赤外線カメラで探す（ループ試験）。低い磁束で、短絡電流がつくる磁界をセンサでなぞるEL CID試験もある。大きめの機種や高圧機で行うことが多い。

- **設備**：—
- **検査**：[鉄心試験装置（ループ試験）](https://ygms3208.github.io/equipment/stator-core-loop-tester/)
- **管理ポイント**：局部の温度上昇（ホットスポット）、鉄損、短絡箇所の位置

## この部品で使う設備

加工・生産設備

- [専用組立機 ×2](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)

- [ブランキングライン](https://ygms3208.github.io/equipment/blanking-line/)

- [高速プレス](https://ygms3208.github.io/equipment/high-speed-press/)

- [プレス金型](https://ygms3208.github.io/equipment/stamping-die/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [乾燥・焼付炉](https://ygms3208.github.io/equipment/paint-curing-oven/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)

- [鉄心試験装置（ループ試験）](https://ygms3208.github.io/equipment/stator-core-loop-tester/)

## 同期発電機 固定子鉄心の加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)

---
出典：製造工程図鑑「同期発電機 固定子鉄心の製造工程」https://ygms3208.github.io/parts/generator-stator-core/（更新 2026-10-19、CC BY-NC 4.0）
