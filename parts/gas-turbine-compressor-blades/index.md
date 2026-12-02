---
title: "ガスタービン 圧縮機翼（動翼・静翼）の製造工程｜鍛造から研削まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/gas-turbine-compressor-blades/
description: "ガスタービン圧縮機翼（動翼・静翼）は鍛造→熱処理→切削→研削→…の流れでつくられる。全9工程の内容と、使う工作機械・検査機、翼厚の取り代などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[ガスタービン・ガスエンジン発電](https://ygms3208.github.io/systems/gas-turbine-gas-engine-power/)

# ガスタービン 圧縮機翼（動翼・静翼）の製造工程

ガスタービン 圧縮機翼（動翼・静翼）

12Cr系ステンレス鋼・析出硬化系ステンレス鋼（17-4PH相当）／チタン合金（Ti-6Al-4V）

（図：ガスタービン 圧縮機翼（動翼・静翼）のイメージ（模式図））

- 工程：9
- 加工・生産設備：12
- 検査・測定：4
- 業界 データセンター向け非常用発電

吸い込んだ空気を十数段で圧縮する軸流圧縮機の翼（非常用に使う小型機では、羽根車で圧縮する遠心式の圧縮機も多い）。前段は長さ数百mm、後段は数十mmと段ごとに大きさが変わり、1台で数百〜千枚以上を使う。薄くねじれた翼の形を0.1mm前後以下の誤差で仕上げる。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## ガスタービン 圧縮機翼（動翼・静翼）の工程と設備

### OP10 加熱・精密型鍛造（鍛造）

棒材を切断して加熱し、根元のブロックと薄い翼部をスクリュープレスなどで型鍛造する。翼面の取り代を少なくした精密鍛造を使うことが多い。

- **設備**：[ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)、[誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)、[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：翼厚の取り代、ねじれ角、加熱温度、型温度・潤滑

### OP20 バリ抜き・熱処理（熱処理）

バリを抜き、焼入れ焼戻し（12Cr鋼）や析出硬化処理（17-4PH相当）で強さを出す。ねじれや曲がりはプレスで矯正する。

- **設備**：[トリミングプレス](https://ygms3208.github.io/equipment/trim-press/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)、[矯正機](https://ygms3208.github.io/equipment/straightening-machine/)
- **検査**：—
- **管理ポイント**：硬さ、ねじれ・曲がり、組織

### OP30 根元の加工（切削）

ディスクの溝にはまる根元（ダブテール）を、ブローチ・研削・フライス削りで加工する。翼を位置決めする基準になるので、最初に精度を出す。

- **設備**：[ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)、[平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)
- **検査**：—
- **管理ポイント**：根元の輪郭形状、基準面の位置、表面粗さ

### OP40 翼面の切削（切削）

根元をつかみ、翼の先端を支えながら、背側・腹側・前縁・後縁を同時5軸でらせん状に削る。薄くてたわむため、治具と削る順番を工夫する。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：—
- **管理ポイント**：翼形の誤差、翼厚、前縁・後縁の丸み、びびり

### OP50 翼面の研磨（研削）

前縁・後縁の丸みを整え、切削の跡をベルトや砥石で磨いて表面を滑らかにする。ロボットや専用のベルト研磨機を使うことが多い。

- **設備**：[バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)
- **検査**：—
- **管理ポイント**：表面粗さ、前縁の形、磨きすぎ（翼厚の不足）

### OP60 ショットピーニング（表面処理）

根元と翼面に圧縮残留応力を与え、振動による疲労や、異物が当たったときの損傷に強くする。

- **設備**：[ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)
- **検査**：—
- **管理ポイント**：ピーニング強度（アークハイト）、カバレージ、薄い部分の変形

### OP70 耐食コーティング（表面処理）

湿った空気や塩分による腐食、汚れの付着を防ぐため、翼面に耐食皮膜（アルミ粉を含む無機皮膜など）を付けることがある。

- **設備**：[コーティング装置](https://ygms3208.github.io/equipment/coating-machine/)
- **検査**：—
- **管理ポイント**：膜厚、密着性、根元への付着（マスキング）

### OP80 固有振動数の確認（検査）

翼の根元を固定して加振し、固有振動数が決まった範囲にあるかを確かめる。ロータの回転と共振して疲労破壊しないようにするためである。

- **設備**：—
- **検査**：[異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)
- **管理ポイント**：固有振動数のばらつき、根元の固定条件

### OP90 寸法・探傷検査と重量測定（検査）

翼の断面形状を測って設計と比べ、蛍光浸透探傷で表面の割れを調べる。最後に重さと重心位置（モーメント重量）を測り、ロータに並べる順番を決める材料にする。

- **設備**：—
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)、[重量測定・選別機](https://ygms3208.github.io/equipment/weight-sorting-machine/)
- **管理ポイント**：翼形の誤差、表面の割れ、モーメント重量

## この部品で使う設備

加工・生産設備

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)

- [バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)

- [ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)

- [トリミングプレス](https://ygms3208.github.io/equipment/trim-press/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)

- [ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)

- [矯正機](https://ygms3208.github.io/equipment/straightening-machine/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)

- [コーティング装置](https://ygms3208.github.io/equipment/coating-machine/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [重量測定・選別機](https://ygms3208.github.io/equipment/weight-sorting-machine/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)

## ガスタービン 圧縮機翼（動翼・静翼）の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[平面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/surface-grinder/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

---
出典：製造工程図鑑「ガスタービン 圧縮機翼（動翼・静翼）の製造工程」https://ygms3208.github.io/parts/gas-turbine-compressor-blades/（更新 2026-10-19、CC BY-NC 4.0）
