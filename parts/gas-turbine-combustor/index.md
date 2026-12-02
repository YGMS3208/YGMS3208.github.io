---
title: "ガスタービン 燃焼器（ライナ・尾筒）の製造工程｜プレスから切削まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/gas-turbine-combustor/
description: "ガスタービン燃焼器（ライナ・尾筒）はプレス→接合→切削→熱処理→…の流れでつくられる。全8工程の内容と、使う工作機械・検査機、切断面の酸化・熱影響などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[ガスタービン・ガスエンジン発電](https://ygms3208.github.io/systems/gas-turbine-gas-engine-power/)

# ガスタービン 燃焼器（ライナ・尾筒）の製造工程

ガスタービン 燃焼器（ライナ・尾筒）

固溶強化形のNi基・Co基耐熱合金板・遮熱コーティング（ジルコニア系）

（図：ガスタービン 燃焼器（ライナ・尾筒）のイメージ（模式図））

- 工程：8
- 加工・生産設備：11
- 検査・測定：6
- 業界 データセンター向け非常用発電

圧縮した空気に燃料ガスを混ぜて燃やす筒。缶形を周方向に数本〜十数本並べる形式と、環状の形式がある。燃焼ガスを受ける薄い耐熱合金の筒を、多数の冷却孔と遮熱コーティングで守る。常用の中大型機では、NOxを減らすため燃やす前に燃料と空気を混ぜておく予混合燃焼が主流で、非常用の小型機では拡散燃焼のものも多い。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## ガスタービン 燃焼器（ライナ・尾筒）の工程と設備

### OP10 板の切断（素材）

耐熱合金の薄板をレーザで展開形状に切断する。

- **設備**：[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)
- **検査**：—
- **管理ポイント**：切断面の酸化・熱影響、寸法

### OP20 成形（プレス）

ライナは板を丸めて継ぎ目を溶接し、拡管やへら絞りで円すい部をつくる。尾筒（トランジションピース）は丸から扇形へ形が変わるため、左右2つ割りをプレスで成形して合わせることが多い。

- **設備**：[ベンディングロール（板曲げロール）](https://ygms3208.github.io/equipment/plate-bending-roll/)、[プレス金型](https://ygms3208.github.io/equipment/stamping-die/)
- **検査**：[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)
- **管理ポイント**：板厚の減少、しわ・割れ、スプリングバック

### OP30 溶接（接合）

継ぎ目や冷却用のリング、取付金具をTIG・レーザ・電子ビームで溶接する。裏側にもガスを流して酸化を防ぐ。

- **設備**：[レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)、[電子ビーム溶接機](https://ygms3208.github.io/equipment/electron-beam-welding-machine/)
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)
- **管理ポイント**：溶込み、溶接割れ、ひずみ、裏側の酸化

### OP40 冷却孔の加工（切削）

壁に小さな冷却孔（フィルム冷却・多孔冷却）を、レーザで斜めに打ち抜く。形式によっては数千個以上になる。

- **設備**：[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)
- **検査**：—
- **管理ポイント**：穴径・角度、再凝固層、穴の数・位置、反対側の壁への損傷

### OP50 熱処理（熱処理）

成形・溶接で生じた残留応力とひずみを取り、組織を整える。酸化を避けて真空炉で処理する。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：—
- **管理ポイント**：温度・保持時間、ひずみ、酸化

### OP60 遮熱コーティング（表面処理）

燃焼ガスに触れる内面に、ボンドコートとジルコニア系の遮熱コーティングを溶射する。

- **設備**：[溶射装置](https://ygms3208.github.io/equipment/thermal-spray-system/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：膜厚、密着、冷却孔のふさがり

### OP70 燃料ノズル（バーナ）の加工・組立（切削）

燃料と空気を混ぜる旋回羽根（スワラ）や燃料の噴射孔を持つノズルを、旋削・5軸加工・放電加工でつくり、ろう付けで組む。複雑な内部流路を持つものは金属積層造形（3Dプリンタ）でつくる例もある。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)、[放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)、[ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)
- **検査**：—
- **管理ポイント**：噴射孔の径、羽根の角度、ろう付けの回り

### OP80 流量試験・最終検査（検査）

ノズルの燃料・空気の流量と、ライナの冷却孔の空気流量を測り、取合い寸法と溶接部を確かめる。

- **設備**：—
- **検査**：[流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)、[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)
- **管理ポイント**：流量（決まった範囲）、取合い寸法、表面の割れ

## この部品で使う設備

加工・生産設備

- [レーザ加工機 ×2](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)

- [プレス金型](https://ygms3208.github.io/equipment/stamping-die/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)

- [溶射装置](https://ygms3208.github.io/equipment/thermal-spray-system/)

- [レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)

- [電子ビーム溶接機](https://ygms3208.github.io/equipment/electron-beam-welding-machine/)

- [アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

- [ベンディングロール（板曲げロール）](https://ygms3208.github.io/equipment/plate-bending-roll/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)

## ガスタービン 燃焼器（ライナ・尾筒）の加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)[放電加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/edm/)

---
出典：製造工程図鑑「ガスタービン 燃焼器（ライナ・尾筒）の製造工程」https://ygms3208.github.io/parts/gas-turbine-combustor/（更新 2026-10-19、CC BY-NC 4.0）
