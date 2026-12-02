---
title: "データセンター用発電機並列盤（同期・負荷分担）の製造工程｜プレスから実装まで11工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/generator-paralleling-switchgear/
description: "データセンター用発電機並列盤（同期・負荷分担）はプレス→実装の流れでつくられる。全11工程の内容と、使う工作機械・検査機、穴位置などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け電気・制御系](https://ygms3208.github.io/systems/data-center-power-distribution/)

# データセンター用発電機並列盤（同期・負荷分担）の製造工程

データセンター用発電機並列盤（同期・負荷分担）

鋼板筐体・PLC・保護継電器・自動同期装置・制御配線

（図：データセンター用発電機並列盤（同期・負荷分担）のイメージ（模式図））

- 工程：11
- 加工・生産設備：6
- 検査・測定：3
- 業界 データセンター向け非常用発電

複数台の発電機を、電圧・周波数・位相をそろえて1つの母線に投入し、負荷を均等に分担させる制御盤。負荷に応じた運転台数の増減、1台が止まったときの負荷の優先遮断、商用との切替もまとめて受け持つ。

## 11の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## データセンター用発電機並列盤（同期・負荷分担）の工程と設備

### OP10 筐体の製作（プレス）

低圧配電盤と同じく、板金の切断・曲げ・溶接・塗装で筐体をつくる。

- **設備**：[タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)、[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)、[粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)
- **検査**：—
- **管理ポイント**：穴位置、扉の反り、膜厚

### OP20 機器の取付け（組立）

取付板にPLC、保護継電器、自動同期装置、電源装置、リレー、端子台を取り付け、扉に操作スイッチと表示器を付ける。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：機器の配置（発熱とノイズの分離）、型式の照合

### OP30 制御配線（組立）

電線を加工して機器の間を配線する。変流器・計器用変圧器の回路と制御回路は分けて引き回す。

- **設備**：[電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)
- **検査**：—
- **管理ポイント**：端子の圧着、線番と図面の照合、信号線とノイズ源の離隔

### OP40 配線チェック（検査）

全ての配線が図面どおりかを導通で確かめる。

- **設備**：—
- **検査**：[導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)
- **管理ポイント**：誤配線、締付け忘れ

### OP50 PLCプログラムの書込み・入出力確認（電子）

PLCに制御プログラムを書き込み、入力・出力を1点ずつ動かして割付けを確かめる。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：入出力の割付け、プログラムの版管理

### OP60 保護継電器試験（検査）

過電流、逆電力、過電圧・不足電圧、周波数の異常、地絡などの発電機保護に、試験器から模擬の電流・電圧を入れて確かめる。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：動作値・動作時間、整定値の照合、引外し出力

### OP70 同期投入試験（検査）

模擬の発電機側と母線側の電圧を入れ、周波数差・電圧差・位相差が許容内に入った瞬間に遮断器を投入する自動同期装置の動作を確かめる。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：投入時の位相差（数度〜十度程度以内）、電圧差、周波数差、遮断器の投入遅れの補正

### OP80 負荷分担・台数制御の試験（検査）

発電機と負荷をシミュレータで模擬し、有効電力・無効電力の分担、負荷に応じた運転台数の増減、1台が止まったときの優先遮断を確かめる。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：負荷分担の偏り、台数切替の時限、優先遮断の順序

### OP90 監視システムとの通信試験（電子）

中央監視装置へ運転状態・計測値・警報を送る通信を確かめる。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：通信の応答、データ点の割付け、通信断のときの動作

### OP100 耐電圧・絶縁抵抗試験（検査）

制御回路の絶縁抵抗と耐電圧を確かめる。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：絶縁抵抗値、耐電圧

### OP110 発電機セットとの組合せ試験（検査）

仕様によっては、工場で発電機セットや試験用発電機と組み合わせ、実際に並列運転させて負荷分担と過渡時の安定を確かめる。

- **設備**：[負荷試験装置（ロードバンク）](https://ygms3208.github.io/equipment/load-bank/)
- **検査**：—
- **管理ポイント**：実負荷での分担、負荷急変時の安定、警報

## この部品で使う設備

加工・生産設備

- [粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)

- [プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)

- [負荷試験装置（ロードバンク）](https://ygms3208.github.io/equipment/load-bank/)

- [タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)

検査・測定・試験機

- [機能試験装置 ×5](https://ygms3208.github.io/equipment/functional-tester/)

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

- [導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)

## データセンター用発電機並列盤（同期・負荷分担）の加工法と工作機械を詳しく

[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)

---
出典：製造工程図鑑「データセンター用発電機並列盤（同期・負荷分担）の製造工程」https://ygms3208.github.io/parts/generator-paralleling-switchgear/（更新 2026-10-19、CC BY-NC 4.0）
