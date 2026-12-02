---
title: "ガスタービン ロータ組立・試運転の製造工程｜研削など9工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/gas-turbine-rotor-assembly-testing/
description: "ガスタービンロータ組立・試運転は研削の流れでつくられる。全9工程の内容と、使う工作機械・検査機、計算上の残留アンバランスなどの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[ガスタービン・ガスエンジン発電](https://ygms3208.github.io/systems/gas-turbine-gas-engine-power/)

# ガスタービン ロータ組立・試運転の製造工程

ガスタービン ロータ組立・試運転

ディスク・動翼・タイボルト・ケーシング・軸受・燃焼器

（図：ガスタービン ロータ組立・試運転のイメージ（模式図））

- 工程：9
- 加工・生産設備：5
- 検査・測定：9
- 業界 データセンター向け非常用発電

ディスクに動翼を植え込んで積み重ね、タイボルトで一体のロータにしてバランスを取る（ディスクどうしを溶接して一体にする形式などもある）。ケーシングに静翼・燃焼器とともに組み込み、パッケージに収めて試運転する。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## ガスタービン ロータ組立・試運転の工程と設備

### OP10 動翼の配列決め（組立）

1段分の動翼のモーメント重量をもとに、ロータ全体のつり合いがとれるよう、溝に入れる翼の順番を計算で決める。

- **設備**：—
- **検査**：[重量測定・選別機](https://ygms3208.github.io/equipment/weight-sorting-machine/)
- **管理ポイント**：計算上の残留アンバランス、翼の番号管理

### OP20 動翼の植込み（組立）

決めた順番でディスクの溝に動翼を差し込み、ロックプレートやピンで抜け止めする。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：根元のガタ、ロック部品の取付け、翼端の高さ

### OP30 段ごとのバランス（検査）

動翼を付けたディスクを1段ずつ回して、バランスを修正する。

- **設備**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **検査**：—
- **管理ポイント**：残留アンバランス

### OP40 積み重ね・タイボルト締付け（組立）

ディスクを立てて積み重ね、結合部で芯を合わせ、多数のタイボルトを油圧テンショナやボルトの加熱で均等に締める。積むたびに振れを測る。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)、[油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)、[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)
- **管理ポイント**：ボルトの伸び（軸力）、各段の振れ、同心度

### OP50 翼端の研削（研削）

ロータを回しながら動翼の先端を研削し、ケーシングとのすき間（翼端すき間）を決まった値にそろえる。

- **設備**：[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：—
- **管理ポイント**：翼端の直径、すき間のばらつき

### OP60 高速バランス（検査）

真空の防護室（スピンピット）でロータを運転速度まで回し、複数の面でバランスを修正する。過速度試験を行うこともある。

- **設備**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **検査**：[スピン試験装置](https://ygms3208.github.io/equipment/spin-test-rig/)
- **管理ポイント**：運転速度での振動、残留アンバランス、過速度後の寸法の変化

### OP70 本体組立（組立）

下半のケーシングに軸受・静翼を入れ、ロータを吊り込んで翼端・シールのすき間を測り、上半のケーシング・燃焼器・配管を組む。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：翼端・シールのすき間、軸受の芯、割り面の締付け

### OP80 パッケージ組立（組立）

減速機（小型機）や発電機と共通台床に載せ、潤滑油系、燃料ガス系、吸気フィルタ、排気ダクト、防音エンクロージャを組み込む。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：[軸芯出し装置](https://ygms3208.github.io/equipment/shaft-alignment-system/)
- **管理ポイント**：軸の芯ずれ、配管内の清浄度（フラッシング）、ガス配管の気密

### OP90 試運転（検査）

試験台で燃料（ガス、非常用では液体燃料のことも多い）を使って起動し、定格回転での無負荷運転や、試験設備に応じた負荷運転で、振動、温度、排ガス、燃焼の安定を確かめる。燃焼器ごとの排気温度のばらつきや、燃焼振動（燃焼で起こる圧力の脈動）も監視する。

- **設備**：—
- **検査**：[エンジン試験装置](https://ygms3208.github.io/equipment/engine-test-bench/)、[異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)、[排出ガス分析計](https://ygms3208.github.io/equipment/exhaust-gas-analyzer/)、[負荷試験装置（ロードバンク）](https://ygms3208.github.io/equipment/load-bank/)
- **管理ポイント**：振動値、排気温度の分布、NOx・CO、起動時間

## この部品で使う設備

加工・生産設備

- [天井クレーン（大型） ×3](https://ygms3208.github.io/equipment/overhead-crane/)

- [専用組立機 ×2](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [バランシングマシン ×2](https://ygms3208.github.io/equipment/balancing-machine/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)

検査・測定・試験機

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

- [重量測定・選別機](https://ygms3208.github.io/equipment/weight-sorting-machine/)

- [エンジン試験装置](https://ygms3208.github.io/equipment/engine-test-bench/)

- [排出ガス分析計](https://ygms3208.github.io/equipment/exhaust-gas-analyzer/)

- [異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)

- [レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)

- [負荷試験装置（ロードバンク）](https://ygms3208.github.io/equipment/load-bank/)

- [スピン試験装置](https://ygms3208.github.io/equipment/spin-test-rig/)

- [軸芯出し装置](https://ygms3208.github.io/equipment/shaft-alignment-system/)

## ガスタービン ロータ組立・試運転の加工法と工作機械を詳しく

[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「ガスタービン ロータ組立・試運転の製造工程」https://ygms3208.github.io/parts/gas-turbine-rotor-assembly-testing/（更新 2026-10-19、CC BY-NC 4.0）
