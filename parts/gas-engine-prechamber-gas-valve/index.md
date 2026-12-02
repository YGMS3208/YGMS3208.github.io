---
title: "ガスエンジン 副室・ガス供給弁の製造工程｜鍛造から研削まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/gas-engine-prechamber-gas-valve/
description: "ガスエンジン副室・ガス供給弁は鍛造→切削→研削→巻線の流れでつくられる。全8工程の内容と、使う工作機械・検査機、鍛造欠陥などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[ガスタービン・ガスエンジン発電](https://ygms3208.github.io/systems/gas-turbine-gas-engine-power/)

# ガスエンジン 副室・ガス供給弁の製造工程

ガスエンジン 副室・ガス供給弁

耐熱鋼・Ni基耐熱合金（副室）、ステンレス鋼・焼入れ鋼（ガス供給弁）、電磁コイル

（図：ガスエンジン 副室・ガス供給弁のイメージ（模式図））

- 工程：8
- 加工・生産設備：10
- 検査・測定：3
- 業界 データセンター向け非常用発電

希薄燃焼の中大型ガスエンジンで使う専用部品。副室は点火プラグのまわりに濃い混合気をつくって点火し、噴孔から火炎を噴き出して主燃焼室の薄い混合気を燃やす小さな燃焼室。ガス供給弁は、各気筒の吸気ポートへ燃料ガスを決まった時間・量だけ送る電磁弁で、主に中速の大型機で使う（高速の中型機では、過給機の手前で空気とガスを混ぜる方式も多い）。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## ガスエンジン 副室・ガス供給弁の工程と設備

### OP10 副室の素材（鍛造）

耐熱鋼の棒材を型鍛造するか、丸棒から削り出す。精密鋳造でつくるものもある。

- **設備**：[誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)、[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：鍛造欠陥、硬さ、材料の成分

### OP20 副室の旋削（切削）

外形、シリンダヘッドへの取付ねじ、ガスを止めるシール面、内部の空間、点火プラグの取付穴を旋削する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：シール面の粗さ・振れ、内部の形状、プラグ穴のねじ

### OP30 噴孔の加工（切削）

副室の先端に、主燃焼室へ火炎を噴き出す数個〜十個前後の噴孔を、決まった角度で放射状にあける。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)、[放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)
- **検査**：—
- **管理ポイント**：噴孔の径・角度・位置、穴の出口のバリ

### OP40 副室の検査（検査）

噴孔の位置と径、シール面の形状を測り、副室へガスを送る逆止弁の座やシール面からの漏れを確かめる。

- **設備**：—
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：噴孔の寸法、漏れ量

### OP50 ガス供給弁の本体加工（切削）

ステンレスの弁本体と弁座、可動部の案内穴を加工する。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：案内穴の径、弁座の位置、穴の清浄度

### OP60 弁座・弁板の研削・ラップ（研削）

ガスを止める弁座と弁板（ディスク）の当たり面を平面研削とラッピングで仕上げ、漏れを防ぐ。

- **設備**：[平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)、[ラップ盤](https://ygms3208.github.io/equipment/lapping-machine/)
- **検査**：—
- **管理ポイント**：平面度、表面粗さ、当たり面の硬さ

### OP70 電磁コイルの巻線・封止（巻線）

弁を動かすソレノイドのコイルを巻き、湿気と振動に耐えるよう樹脂で封止する。

- **設備**：[巻線機](https://ygms3208.github.io/equipment/coil-winding-machine/)、[ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/equipment/resin-dispensing-system/)
- **検査**：—
- **管理ポイント**：巻線抵抗、絶縁抵抗、封止の空洞

### OP80 ガス供給弁の組立・作動試験（検査）

組み立てた弁に電流パルスを与え、開閉の応答時間、流量、閉じたときの漏れを試験する。

- **設備**：—
- **検査**：[流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：開閉の応答時間、流量のばらつき、漏れ量

## この部品で使う設備

加工・生産設備

- [NC旋盤 ×2](https://ygms3208.github.io/equipment/cnc-lathe/)

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)

- [平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)

- [ラップ盤](https://ygms3208.github.io/equipment/lapping-machine/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)

- [巻線機](https://ygms3208.github.io/equipment/coil-winding-machine/)

- [ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/equipment/resin-dispensing-system/)

検査・測定・試験機

- [リークテスタ ×2](https://ygms3208.github.io/equipment/leak-tester/)

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)

## ガスエンジン 副室・ガス供給弁の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[モータの巻線（ヘアピン巻線）とは](https://ygms3208.github.io/methods/coil-winding/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)[放電加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/edm/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[平面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/surface-grinder/)

---
出典：製造工程図鑑「ガスエンジン 副室・ガス供給弁の製造工程」https://ygms3208.github.io/parts/gas-engine-prechamber-gas-valve/（更新 2026-10-19、CC BY-NC 4.0）
