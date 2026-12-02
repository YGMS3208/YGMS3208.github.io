---
title: "データセンター用大容量UPS（インバータ盤・蓄電池盤）の製造工程｜巻線からプレスまで12工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/data-center-ups/
description: "データセンター用大容量UPS（インバータ盤・蓄電池盤）は巻線→実装→プレスの流れでつくられる。全12工程の内容と、使う工作機械・検査機、巻数などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け電気・制御系](https://ygms3208.github.io/systems/data-center-power-distribution/)

# データセンター用大容量UPS（インバータ盤・蓄電池盤）の製造工程

データセンター用大容量UPS（インバータ盤・蓄電池盤）

パワー半導体（IGBTモジュール）・フィルムコンデンサ・リアクトル・銅バスバー・鋼板筐体・リチウムイオン電池／制御弁式鉛蓄電池

（図：データセンター用大容量UPS（インバータ盤・蓄電池盤）のイメージ（模式図））

- 工程：12
- 加工・生産設備：12
- 検査・測定：6
- 業界 データセンター向け非常用発電

商用が止まってから発電機の電気が届くまでの間を蓄電池で埋め、サーバへ途切れない電気を送る装置。整流器で直流にして蓄電池を充電し、インバータで交流に戻す常時インバータ給電方式が基本。1台数百kVA〜1MVA級の装置やモジュールを並列にして使う。

## 12の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## データセンター用大容量UPS（インバータ盤・蓄電池盤）の工程と設備

### OP10 リアクトル・変圧器の製作（巻線）

入出力のフィルタ用リアクトル（必要なら絶縁変圧器）の鉄心を積み、コイルを巻いて組み立て、ワニスを含浸する。

- **設備**：[巻線機](https://ygms3208.github.io/equipment/coil-winding-machine/)、[含浸装置](https://ygms3208.github.io/equipment/vacuum-impregnation-system/)
- **検査**：—
- **管理ポイント**：巻数、インダクタンス、絶縁、うなり音

### OP20 制御基板の製作（電子）

制御基板とゲート駆動基板を表面実装でつくる（工程の詳細は電装系のECUを参照）。

- **設備**：[チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)、[リフロー炉](https://ygms3208.github.io/equipment/reflow-oven/)
- **検査**：[AOI（自動光学検査装置）](https://ygms3208.github.io/equipment/automated-optical-inspection/)
- **管理ポイント**：はんだ接合、部品ずれ

### OP30 パワーユニットの組立（組立）

IGBTモジュールを冷却器に熱伝導グリースを薄く均一に塗って取り付け、フィルムコンデンサ、積層バスバー、ゲート駆動基板を組み付ける。保守で抜き差しできるユニットにすることが多い。

- **設備**：[ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/equipment/resin-dispensing-system/)、[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：グリースの厚さと均一さ、締付けトルク、バスバー間の絶縁

### OP40 パワーユニット単体試験（検査）

ユニット単体で通電し、スイッチング時の電圧のはね上がり、ゲート信号、冷却器の温度上昇を確かめる。

- **設備**：—
- **検査**：[パワー半導体テスタ](https://ygms3208.github.io/equipment/power-semiconductor-tester/)
- **管理ポイント**：スイッチング時のサージ電圧、ゲート信号、冷却器の温度

### OP50 盤筐体の製作（プレス）

低圧配電盤と同じく、板金の切断・曲げ・溶接・塗装で筐体をつくる。冷却風の通り道とフィルタを組み込む。

- **設備**：[タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)、[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)、[粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)
- **検査**：—
- **管理ポイント**：穴位置、膜厚、通風路のすき間

### OP60 盤内組立・配線（組立）

パワーユニット、リアクトル、遮断器、冷却ファン、制御装置を盤に組み込み、主回路と制御回路を配線する。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)、[電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)
- **検査**：[導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)
- **管理ポイント**：締付けトルク、配線の照合、絶縁距離

### OP70 耐電圧・絶縁抵抗試験（検査）

主回路と制御回路の耐電圧と絶縁抵抗を確かめる。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：絶縁抵抗値、耐電圧

### OP80 総合特性試験（検査）

定格負荷をかけて出力電圧・波形のひずみ・効率を測り、入力を止めても蓄電池運転へ途切れなく移ること、負荷急変時の電圧変動、過負荷・短絡時の保護を確かめる。

- **設備**：[負荷試験装置（ロードバンク）](https://ygms3208.github.io/equipment/load-bank/)
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：出力電圧の精度、波形ひずみ率、効率、切替時の電圧変動

### OP90 並列運転試験（検査）

複数台を並列にして負荷分担を確かめ、1台を切り離しても残りで給電し続けることを確かめる。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：装置間を回る電流（横流）、分担の偏り、1台離脱時の電圧変動

### OP100 ヒートラン（連続負荷運転）（検査）

定格負荷で長時間運転して温度の飽和を確かめ、初期不良を洗い出す。出力の電力を入力側へ戻して電力を節約する回生式の試験設備もある。

- **設備**：[負荷試験装置（ロードバンク）](https://ygms3208.github.io/equipment/load-bank/)
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：部品温度の飽和値、初期故障、ファンの異常

### OP110 蓄電池盤の組立（組立）

リチウムイオン電池モジュールや鉛蓄電池をラックに積んで直列につなぎ、電池管理装置（BMS）、遮断器、ヒューズを組み込む。直流数百Vになるため、絶縁工具と決められた手順で作業する。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：端子の締付けトルク、極性と直列数、絶縁距離

### OP120 蓄電池盤の試験（検査）

各電池の電圧と内部抵抗のそろいとBMSの保護動作を確かめ、仕様に応じて放電試験で容量（停電時に何分支えられるか）を確かめる（容量の確認は据付け後に現地で行うことも多い）。

- **設備**：[充放電装置](https://ygms3208.github.io/equipment/battery-formation-system/)
- **検査**：[電池特性測定器](https://ygms3208.github.io/equipment/battery-cell-tester/)
- **管理ポイント**：容量（バックアップ時間）、電圧のばらつき、BMSの保護（過充電・過放電・過温度）

## この部品で使う設備

加工・生産設備

- [ナットランナー ×3](https://ygms3208.github.io/equipment/nutrunner/)

- [負荷試験装置（ロードバンク） ×2](https://ygms3208.github.io/equipment/load-bank/)

- [含浸装置](https://ygms3208.github.io/equipment/vacuum-impregnation-system/)

- [粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)

- [電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)

- [充放電装置](https://ygms3208.github.io/equipment/battery-formation-system/)

- [巻線機](https://ygms3208.github.io/equipment/coil-winding-machine/)

- [チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)

- [リフロー炉](https://ygms3208.github.io/equipment/reflow-oven/)

- [ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/equipment/resin-dispensing-system/)

- [プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)

- [タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)

検査・測定・試験機

- [機能試験装置 ×3](https://ygms3208.github.io/equipment/functional-tester/)

- [電池特性測定器](https://ygms3208.github.io/equipment/battery-cell-tester/)

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

- [導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)

- [AOI（自動光学検査装置）](https://ygms3208.github.io/equipment/automated-optical-inspection/)

- [パワー半導体テスタ](https://ygms3208.github.io/equipment/power-semiconductor-tester/)

## データセンター用大容量UPS（インバータ盤・蓄電池盤）の加工法と工作機械を詳しく

[モータの巻線（ヘアピン巻線）とは](https://ygms3208.github.io/methods/coil-winding/)[電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[プレス加工とは](https://ygms3208.github.io/methods/stamping/)

---
出典：製造工程図鑑「データセンター用大容量UPS（インバータ盤・蓄電池盤）の製造工程」https://ygms3208.github.io/parts/data-center-ups/（更新 2026-10-19、CC BY-NC 4.0）
