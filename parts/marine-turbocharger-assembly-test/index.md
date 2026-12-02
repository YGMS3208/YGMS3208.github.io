---
title: "舶用過給機（ケーシング・組立・試験）の製造工程｜鋳造から切削まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/
description: "舶用過給機（ケーシング・組立・試験）は鋳造→切削の流れでつくられる。全8工程の内容と、使う工作機械・検査機、流路の肉厚などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[大型過給機・燃料噴射・排ガス処理](https://ygms3208.github.io/systems/large-engine-turbo-injection-aftertreatment/)

# 舶用過給機（ケーシング・組立・試験）の製造工程

舶用過給機（ケーシング・組立・試験）

ケーシング：ダクタイル鋳鉄・耐熱鋳鋼・アルミ合金鋳物／ノズルリング：Ni基合金

（図：舶用過給機（ケーシング・組立・試験）のイメージ（模式図））

- 工程：8
- 加工・生産設備：11
- 検査・測定：4
- 業界 舶用エンジン

タービンとコンプレッサの羽根車を1本の軸に付けたロータを、ガス入口・タービン・軸受・コンプレッサの各ケーシングに収めた補機。軸受は機関の潤滑油で潤滑するすべり軸受が主流で、ノズルリングなどの選び方で機関ごとに性能を合わせる（マッチング）。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 舶用過給機（ケーシング・組立・試験）の工程と設備

### OP10 ケーシングの鋳造（鋳造）

ガス入口・タービン側のケーシングは耐熱性のある鋳鉄や鋳鋼で、コンプレッサ側はアルミ合金で、流路の中子を組んだ砂型で鋳造する。

- **設備**：[自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)、[中子造型機](https://ygms3208.github.io/equipment/core-shooter/)
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)
- **管理ポイント**：流路の肉厚、引け巣、熱による割れ

### OP20 ケーシングの加工（切削）

立形旋盤でフランジ面、はめあい部、羽根車に沿う内面の輪郭を加工し、横形マシニングセンタでボルト穴・油路・取付面を加工する。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)、[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：—
- **管理ポイント**：はめあい部の同軸度、羽根車とのすき間を決める輪郭寸法、フランジ面の平面度

### OP30 軸受ケーシングの加工（切削）

軸受がはまる穴と給油路を精密に加工する。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：軸受穴の真円度と同軸度、油路の位置、清浄度

### OP40 ノズルリングの製造（切削）

タービン翼車の手前でガスの向きと速さを整える静翼の輪（ノズルリング）を、Ni基合金の精密鋳造や削り出しでつくり、翼の間の最も狭い部分の面積（のど面積）をそろえる。

- **設備**：[精密鋳造設備（ロストワックス）](https://ygms3208.github.io/equipment/investment-casting-equipment/)、[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：のど面積（機関に合わせて選ぶ）、翼の角度、熱による割れ

### OP50 軸受・ロータの組付け（組立）

すべり軸受を軸受ケーシングに組み、コンプレッサ羽根車を軸にはめて締め付けてロータを組み込む。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)、[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)
- **検査**：—
- **管理ポイント**：軸受すき間、羽根車の締付け、軸方向すき間

### OP60 ロータのバランス確認（検査）

組み立てたロータのつり合いを確かめ、必要に応じて実際の回転数近くまで回して振動を測り、修正する。

- **設備**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **検査**：[異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)
- **管理ポイント**：実回転域での振動、残留アンバランス、組立後の各部の振れ

### OP70 最終組立（組立）

ケーシングを組み付け、羽根車先端とケーシング、ラビリンスシールのすき間を測って調整する。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)、[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：翼先端のすき間、シールのすき間、締付けトルク

### OP80 運転・性能試験（検査）

燃焼器でつくった高温ガスで過給機を回す試験台（ガススタンド）で、回転数・圧力比・流量・効率と振動、軸受温度を確かめる（形式の開発時や抜取で行うことが多い）。新しい形式では、船級協会の承認のため羽根車が壊れても破片が外へ飛び出さないことを確かめる試験も行われる。

- **設備**：—
- **検査**：[ターボ性能試験装置](https://ygms3208.github.io/equipment/turbocharger-test-bench/)
- **管理ポイント**：圧力比と流量（性能曲線）、効率、振動、軸受温度

## この部品で使う設備

加工・生産設備

- [横形マシニングセンタ ×2](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [中子造型機](https://ygms3208.github.io/equipment/core-shooter/)

- [精密鋳造設備（ロストワックス）](https://ygms3208.github.io/equipment/investment-casting-equipment/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)

- [自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)

- [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)

検査・測定・試験機

- [三次元測定機 ×2](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [ターボ性能試験装置](https://ygms3208.github.io/equipment/turbocharger-test-bench/)

- [異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)

## 舶用過給機（ケーシング・組立・試験）の加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

---
出典：製造工程図鑑「舶用過給機（ケーシング・組立・試験）の製造工程」https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/（更新 2026-10-19、CC BY-NC 4.0）
