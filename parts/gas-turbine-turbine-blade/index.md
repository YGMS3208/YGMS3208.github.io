---
title: "ガスタービン タービン動翼（一方向凝固・単結晶）の製造工程｜鋳造から切削まで13工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/gas-turbine-turbine-blade/
description: "ガスタービンタービン動翼（一方向凝固・単結晶）は鋳造→熱処理→研削→切削→…の流れでつくられる。全13工程の内容と、使う工作機械・検査機、中子の寸法・割れなどの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[ガスタービン・ガスエンジン発電](https://ygms3208.github.io/systems/gas-turbine-gas-engine-power/)

# ガスタービン タービン動翼（一方向凝固・単結晶）の製造工程

ガスタービン タービン動翼（一方向凝固・単結晶）

Ni基超合金（一方向凝固・単結晶用の鋳造合金）・セラミック中子・MCrAlY皮膜・ジルコニア系遮熱コーティング

（図：ガスタービン タービン動翼（一方向凝固・単結晶）のイメージ（模式図））

- 工程：13
- 加工・生産設備：14
- 検査・測定：8
- 業界 データセンター向け非常用発電

燃焼ガスを受けて回るタービンの翼。1,000℃を大きく超えるガスの中で強い遠心力を受けるため、結晶の向きをそろえたNi基超合金を精密鋳造し、内部の冷却通路と表面の冷却孔、遮熱コーティングで守る。温度の低い後段の翼や小型機の翼は、普通の精密鋳造（等軸晶）でつくることも多い。タービンの静翼（ノズル）もおおむね同じ流れでつくる。

## 13の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## ガスタービン タービン動翼（一方向凝固・単結晶）の工程と設備

### OP10 セラミック中子・ワックス模型（鋳造）

冷却通路の形をしたセラミック中子を射出成形して焼成し、金型に置いてワックスを射出し、翼の模型をつくる。

- **設備**：[射出成形機](https://ygms3208.github.io/equipment/injection-molding-machine/)、[セラミック焼成炉](https://ygms3208.github.io/equipment/ceramic-firing-kiln/)
- **検査**：[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)
- **管理ポイント**：中子の寸法・割れ、模型の寸法・ひけ、中子の位置

### OP20 ツリー組立・シェル造型（鋳造）

模型を湯口系のワックスに取り付け、単結晶では結晶を1つに絞るらせん状の通路（セレクタ）か種結晶を付ける。セラミックのスラリに浸してスタッコ（砂）をまぶす作業を、乾燥をはさんで何回も繰り返し、殻（シェル）をつくる。

- **設備**：[精密鋳造設備（ロストワックス）](https://ygms3208.github.io/equipment/investment-casting-equipment/)
- **検査**：—
- **管理ポイント**：スラリの粘度、乾燥の温湿度・時間、シェルの厚さ・割れ

### OP30 脱ろう・焼成（鋳造）

蒸気の加圧容器でワックスを溶かし出し、シェルを高温で焼いて強くする。

- **設備**：[オートクレーブ](https://ygms3208.github.io/equipment/autoclave/)、[精密鋳造設備（ロストワックス）](https://ygms3208.github.io/equipment/investment-casting-equipment/)
- **検査**：—
- **管理ポイント**：脱ろう時のシェル割れ、焼成温度、ワックスの残り

### OP40 一方向凝固・単結晶鋳造（鋳造）

真空炉の中でシェルを高温に保って溶かした超合金を注ぎ、鋳型を加熱部から冷却部へゆっくり引き下げて下から上へ固める。結晶粒界を翼の長さ方向にそろえる（一方向凝固）か、粒界のない1つの結晶にする（単結晶）。

- **設備**：[一方向凝固・単結晶鋳造炉](https://ygms3208.github.io/equipment/directional-solidification-furnace/)
- **検査**：—
- **管理ポイント**：引下げ速度、温度勾配、真空度、異結晶・フレックルなどの欠陥

### OP50 型ばらし・中子の除去（鋳造）

シェルを振動やブラストで落とし、湯口を切断する。内部のセラミック中子は、加圧したアルカリ液で溶かし出す。

- **設備**：[砂落とし・湯口切断機](https://ygms3208.github.io/equipment/shakeout-degating-machine/)、[オートクレーブ](https://ygms3208.github.io/equipment/autoclave/)
- **検査**：—
- **管理ポイント**：中子の残り、表面の傷、切断位置

### OP60 結晶・内部の検査（検査）

表面を薬品で腐食して結晶粒を目で確かめ、X線で中子の残りや鋳巣、肉厚を調べる。結晶の向き（方位）はX線回折で測る。

- **設備**：—
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)、[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)、[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)
- **管理ポイント**：異結晶・粒界、結晶方位のずれ（角度）、肉厚、中子の残り

### OP70 熱処理（HIP・溶体化）（熱処理）

必要に応じてHIPで内部の微小な空隙をつぶし、真空炉で溶体化処理して強化相（γ′相）の大きさと分布を整える。時効処理は、コーティングの拡散処理を兼ねてコーティング後に行うことが多い。

- **設備**：[熱間等方圧加圧装置（HIP）](https://ygms3208.github.io/equipment/hot-isostatic-press/)、[溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)
- **検査**：—
- **管理ポイント**：溶体化温度（局部溶融を避ける）、冷却速度、γ′相の大きさ、再結晶

### OP80 根元（ファーツリー）の研削（研削）

ディスクにはまるクリスマスツリー形の根元を、総形砥石のクリープフィード研削で深く一気に削る。翼形を基準に保持するため、翼を低融点合金で包んで治具に固定することもある。

- **設備**：[平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)、[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：—
- **管理ポイント**：根元の形状（十数μm級）、研削焼け、翼形との位置関係

### OP90 冷却孔の加工（切削）

翼の前縁・後縁や先端に、直径0.3〜1mm前後のフィルム冷却孔を数十〜数百個あける。放電加工が主で、レーザ加工も使う。出口を末広がりにした形の穴は形彫り放電でつくる。コーティングの後に穴をあける工程順をとることもある。

- **設備**：[放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)、[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)
- **検査**：—
- **管理ポイント**：穴の位置・角度・径、再凝固層（リキャスト層）、反対側の壁への損傷

### OP100 冷却空気の流量試験（検査）

内部の通路と冷却孔に空気を流し、決まった流量が出ているか、詰まった穴がないかを確かめる。

- **設備**：—
- **検査**：[流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)
- **管理ポイント**：流量（決まった範囲）、孔の詰まり

### OP110 ボンドコート（表面処理）

酸化・腐食を防ぐMCrAlY合金を減圧プラズマ溶射や高速フレーム溶射（HVOF）で付けるか、拡散アルミナイズ処理を行う。

- **設備**：[溶射装置](https://ygms3208.github.io/equipment/thermal-spray-system/)
- **検査**：—
- **管理ポイント**：膜厚、気孔率、母材との密着、冷却孔のふさがり（マスキング）

### OP120 遮熱コーティング（TBC）（表面処理）

ボンドコートの上にジルコニア系セラミックを大気プラズマ溶射か電子ビーム物理蒸着（EB-PVD）で付け、母材の温度を下げる。

- **設備**：[溶射装置](https://ygms3208.github.io/equipment/thermal-spray-system/)、[真空蒸着装置](https://ygms3208.github.io/equipment/vacuum-metallizing-system/)
- **検査**：—
- **管理ポイント**：膜厚・気孔率、皮膜の組織、熱サイクルでの密着、冷却孔のふさがり

### OP130 最終検査（検査）

時効処理のあと、翼形・根元の寸法、膜厚、モーメント重量を確かめる。

- **設備**：—
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)、[重量測定・選別機](https://ygms3208.github.io/equipment/weight-sorting-machine/)
- **管理ポイント**：寸法、膜厚、モーメント重量、外観

## この部品で使う設備

加工・生産設備

- [精密鋳造設備（ロストワックス） ×2](https://ygms3208.github.io/equipment/investment-casting-equipment/)

- [溶射装置 ×2](https://ygms3208.github.io/equipment/thermal-spray-system/)

- [オートクレーブ ×2](https://ygms3208.github.io/equipment/autoclave/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)

- [砂落とし・湯口切断機](https://ygms3208.github.io/equipment/shakeout-degating-machine/)

- [溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)

- [真空蒸着装置](https://ygms3208.github.io/equipment/vacuum-metallizing-system/)

- [射出成形機](https://ygms3208.github.io/equipment/injection-molding-machine/)

- [セラミック焼成炉](https://ygms3208.github.io/equipment/ceramic-firing-kiln/)

- [一方向凝固・単結晶鋳造炉](https://ygms3208.github.io/equipment/directional-solidification-furnace/)

- [熱間等方圧加圧装置（HIP）](https://ygms3208.github.io/equipment/hot-isostatic-press/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [重量測定・選別機](https://ygms3208.github.io/equipment/weight-sorting-machine/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)

## ガスタービン タービン動翼（一方向凝固・単結晶）の加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[平面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/surface-grinder/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)[放電加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/edm/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)

---
出典：製造工程図鑑「ガスタービン タービン動翼（一方向凝固・単結晶）の製造工程」https://ygms3208.github.io/parts/gas-turbine-turbine-blade/（更新 2026-10-19、CC BY-NC 4.0）
