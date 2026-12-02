---
title: "同期発電機 組立・試験の製造工程｜切削から塗装まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/generator-assembly-testing/
description: "同期発電機組立・試験は切削→塗装の流れでつくられる。全8工程の内容と、使う工作機械・検査機、インローと軸受穴の同軸度などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[同期発電機](https://ygms3208.github.io/systems/synchronous-generator/)

# 同期発電機 組立・試験の製造工程

同期発電機 組立・試験

固定子・回転子・エンドブラケット（鋳鉄・鋼板溶接）・軸受・端子箱

（図：同期発電機 組立・試験のイメージ（模式図））

- 工程：8
- 加工・生産設備：6
- 検査・測定：5
- 業界 データセンター向け非常用発電

固定子に回転子を通し、軸受とブラケットを付けて組み上げ、工場試験で電気的な性能を確かめる。単軸受形は、機関側を試験用の軸受台で支えて試験することが多い。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 同期発電機 組立・試験の工程と設備

### OP10 エンドブラケットの加工（切削）

軸受を収める端の蓋（エンドブラケット）を、フレームにはまるインローと軸受穴の同軸度が出るよう、同じ段取りで加工する。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)、[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：—
- **管理ポイント**：インローと軸受穴の同軸度、軸受穴の径

### OP20 回転子の挿入（組立）

回転子を、巻線や鉄心に当てないよう吊り治具で水平に保ち、固定子の中へ通す。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：巻線・鉄心との接触、挿入時の傷

### OP30 軸受・ブラケットの組付け（組立）

転がり軸受を加熱してはめ込み（大きめの機種は滑り軸受を組み）、ブラケットをフレームに取り付ける。単軸受形では機関側にアダプタとカップリング円板を付ける。

- **設備**：[誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)
- **検査**：—
- **管理ポイント**：軸受のはめあい、グリース量、エアギャップの均一さ（周方向の数か所で測る）、軸方向の遊び

### OP40 端子箱・付属品の取付け（組立）

主端子、AVR、巻線と軸受の温度センサ（測温抵抗体）、結露を防ぐスペースヒータを取り付けて配線する。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：[導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)
- **管理ポイント**：端子の締付けトルク、配線の識別、センサの取付け

### OP50 無負荷・短絡特性試験（検査）

試験台の電動機で定格回転で回し、界磁電流を変えて無負荷の電圧（無負荷飽和曲線）と三相短絡時の電流（短絡特性）を測る。電圧波形のひずみ、相回転、軸受の振動・温度も確かめる。

- **設備**：—
- **検査**：[モータ試験装置](https://ygms3208.github.io/equipment/motor-test-bench/)、[異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)
- **管理ポイント**：無負荷飽和曲線、短絡比、電圧波形のひずみ（高調波）、振動値

### OP60 負荷・温度上昇試験（検査）

負荷試験装置で定格の負荷をかけ続け（または等価な方法で）、巻線と軸受の温度上昇を測る。効率（損失）や、負荷を急に入れた・切ったときの電圧の変動と回復時間（AVRの応答）も確かめる。

- **設備**：—
- **検査**：[負荷試験装置（ロードバンク）](https://ygms3208.github.io/equipment/load-bank/)、[モータ試験装置](https://ygms3208.github.io/equipment/motor-test-bench/)
- **管理ポイント**：温度上昇（耐熱クラスの限度内）、効率、電圧の変動と回復時間

### OP70 絶縁試験（検査）

運転試験のあとに巻線の絶縁抵抗を測り、耐電圧試験を行う。耐電圧試験は絶縁に負担をかけるため、むやみに繰り返さない。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：絶縁抵抗、耐電圧（漏れ電流・絶縁破壊の有無）

### OP80 塗装・出荷（塗装）

外面を下塗り・上塗りし、輸送中に回転子が動かないよう固定して防錆梱包する。

- **設備**：[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)
- **検査**：—
- **管理ポイント**：膜厚、回転子の固定（単軸受形）、防錆

## この部品で使う設備

加工・生産設備

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)

- [塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)

検査・測定・試験機

- [モータ試験装置 ×2](https://ygms3208.github.io/equipment/motor-test-bench/)

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

- [導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)

- [異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)

- [負荷試験装置（ロードバンク）](https://ygms3208.github.io/equipment/load-bank/)

## 同期発電機 組立・試験の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[自動車の塗装とは](https://ygms3208.github.io/methods/painting/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)

---
出典：製造工程図鑑「同期発電機 組立・試験の製造工程」https://ygms3208.github.io/parts/generator-assembly-testing/（更新 2026-10-19、CC BY-NC 4.0）
