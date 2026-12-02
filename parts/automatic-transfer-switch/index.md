---
title: "データセンター用自動切替開閉器（ATS）の製造工程｜成形から実装まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/automatic-transfer-switch/
description: "データセンター用自動切替開閉器（ATS）は成形→接合→実装の流れでつくられる。全9工程の内容と、使う工作機械・検査機、寸法などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け電気・制御系](https://ygms3208.github.io/systems/data-center-power-distribution/)

# データセンター用自動切替開閉器（ATS）の製造工程

データセンター用自動切替開閉器（ATS）

銅導体・銀系接点・熱硬化性樹脂成形品・鋼板

（図：データセンター用自動切替開閉器（ATS）のイメージ（模式図））

- 工程：9
- 加工・生産設備：10
- 検査・測定：4
- 業界 データセンター向け非常用発電

商用電源が止まったことを検知して負荷を発電機側へ切り替え、復電すると商用へ戻す開閉器。2つの電源が同時につながらないよう、機械と電気の両方で鎖錠（インタロック）する。データセンターでは数千A級の低圧の切替開閉器のほか、高圧では遮断器2台を組み合わせた切替盤も使われる。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## データセンター用自動切替開閉器（ATS）の工程と設備

### OP10 樹脂部品の成形（成形）

接点部を支える絶縁ベースや消弧室の枠を、ガラス繊維入りの熱硬化性樹脂で成形する。

- **設備**：[熱成形プレス](https://ygms3208.github.io/equipment/compression-molding-press/)、[射出成形機](https://ygms3208.github.io/equipment/injection-molding-machine/)
- **検査**：—
- **管理ポイント**：寸法、ふくれ・割れ、アークに対する耐性

### OP20 導体・接点の製作（接合）

銅の導体を切断・穴あけ・曲げし、銀系の接点をろう付けする。

- **設備**：[ブスバー加工機](https://ygms3208.github.io/equipment/busbar-processing-machine/)、[抵抗溶接機（プロジェクション・シーム）](https://ygms3208.github.io/equipment/resistance-welding-machine/)
- **検査**：—
- **管理ポイント**：ろう付けの接合率、接点の位置、導体の寸法

### OP30 切替機構の組立（組立）

1つの操作機構で、商用側と発電機側の2組の接点を交互に開閉する双投形の機構（電動機やソレノイドで駆動）を組み、両方が同時に入らない機械的インタロックを付ける。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：インタロックの確実さ、中立（両方切れ）位置、操作に要る力

### OP40 消弧室の組付け（組立）

打ち抜いた消弧グリッドを絶縁板に並べてかしめ、各極の接点部に組み付ける。

- **設備**：[順送プレス](https://ygms3208.github.io/equipment/progressive-die-press/)、[かしめ機](https://ygms3208.github.io/equipment/staking-machine/)
- **検査**：—
- **管理ポイント**：グリッドの間隔、かしめ強度、取付け位置

### OP50 制御器の製作（電子）

両電源の電圧・周波数を監視し、停電判定、発電機への起動指令、切替・復帰までの待ち時間を受け持つ制御器をつくる。

- **設備**：[チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)
- **検査**：[インサーキットテスタ](https://ygms3208.github.io/equipment/in-circuit-tester/)
- **管理ポイント**：判定電圧・周波数、時限の精度、ノイズへの強さ

### OP60 本体組立・配線（組立）

導体・接点・消弧室・切替機構・制御器をフレームに組み、制御回路を配線する。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)、[電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)
- **検査**：—
- **管理ポイント**：締付けトルク、配線の照合、絶縁距離

### OP70 切替動作試験（検査）

2つの電源を模擬し、停電→切替→復電→復帰の一連の動作と切替時間を確かめる。瞬断のある切替、中立で間をおく遅延切替、両電源を一瞬だけ並列にする無瞬断切替など、仕様に合った方式で動くことを確かめる。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：切替時間、中立（両方切れ）の時間、無瞬断切替時の同期確認と並列時間

### OP80 耐電圧・主回路抵抗試験（検査）

主回路と制御回路の耐電圧と、主回路の抵抗を確かめる。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)、[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：耐電圧、主回路抵抗、絶縁抵抗

### OP90 耐久・短時間耐電流試験（形式試験）（検査）

新しい形式では、定格に応じて決められた回数（数千回など）の切替を繰り返す耐久試験と、大電力試験所で短絡電流に耐える試験を行う。

- **設備**：—
- **検査**：[疲労・耐久試験機](https://ygms3208.github.io/equipment/fatigue-testing-machine/)、[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：切替の耐久回数、接点の消耗、短時間耐電流

## この部品で使う設備

加工・生産設備

- [順送プレス](https://ygms3208.github.io/equipment/progressive-die-press/)

- [抵抗溶接機（プロジェクション・シーム）](https://ygms3208.github.io/equipment/resistance-welding-machine/)

- [射出成形機](https://ygms3208.github.io/equipment/injection-molding-machine/)

- [熱成形プレス](https://ygms3208.github.io/equipment/compression-molding-press/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [かしめ機](https://ygms3208.github.io/equipment/staking-machine/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)

- [チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)

- [ブスバー加工機](https://ygms3208.github.io/equipment/busbar-processing-machine/)

検査・測定・試験機

- [機能試験装置 ×3](https://ygms3208.github.io/equipment/functional-tester/)

- [疲労・耐久試験機](https://ygms3208.github.io/equipment/fatigue-testing-machine/)

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

- [インサーキットテスタ](https://ygms3208.github.io/equipment/in-circuit-tester/)

## データセンター用自動切替開閉器（ATS）の加工法と工作機械を詳しく

[樹脂成形・成形加工とは](https://ygms3208.github.io/methods/molding/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)

---
出典：製造工程図鑑「データセンター用自動切替開閉器（ATS）の製造工程」https://ygms3208.github.io/parts/automatic-transfer-switch/（更新 2026-10-19、CC BY-NC 4.0）
