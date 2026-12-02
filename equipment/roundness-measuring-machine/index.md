---
title: "真円度・円筒形状測定機とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/roundness-measuring-machine/
description: "部品を精密な回転台で回し、真円度や円筒度をサブμmで測る。真円度・円筒形状測定機の仕組みと使われる部品・工程を図で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
寸法・形状測定

# 真円度・円筒形状測定機

部品を精密な回転台で回し、真円度や円筒度をサブμmで測る。

- 工程で使用：17
- 部品：17
- 系統：12

（図：真円度・円筒形状測定機の原理図（模式図））

## 真円度・円筒形状測定機のしくみと使われ方

部品を高精度の回転テーブルに載せて回し、検出器の触針を外周や内周に当てて半径方向の変化を記録し、真円度（断面がどれだけ真円に近いか）を求める測定機である。検出器を上下に動かす精密な直線軸を組み合わせ、複数の断面を測ることで、円筒度、真直度、同軸度、振れも評価できる。回転軸の精度はサブμm（1μm未満）のレベルにある。

図鑑では、[燃料噴射インジェクタ（直噴）](https://ygms3208.github.io/parts/fuel-injector/)の[シート](https://ygms3208.github.io/parts/seat/)・ニードル、[コモンレール・高圧燃料ポンプ（ディーゼル）](https://ygms3208.github.io/parts/diesel-common-rail/)のポンプ部品、[ハブベアリング（第3世代）](https://ygms3208.github.io/parts/hub-bearing/)の軌道面、[モータシャフト（中空）・レゾルバ](https://ygms3208.github.io/parts/motor-shaft-resolver/)の研削後の真円度や振れを測る。[CVTプーリ](https://ygms3208.github.io/parts/cvt-pulley/)ではシーブ面の形状と振れを、[ピストン](https://ygms3208.github.io/parts/piston/)ではスカートの楕円・プロファイル形状を測る。

測定データは1周あたりの山の数ごとの成分に分けて解析でき、研削時の振動（びびり）など形状誤差の原因を探る手がかりになる。測定前の芯出しが必要で1個に時間がかかるため、量産では研削工程の抜取検査や工程解析に使うことが多い。全数管理が必要な径は自動計測機で測り、精密な形状は本機で確認するのが一般的な使い分けである。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[Taylor Hobson](https://ygms3208.github.io/search/?q=Taylor%20Hobson)[ミツトヨ](https://ygms3208.github.io/search/?q=%E3%83%9F%E3%83%84%E3%83%88%E3%83%A8)[東京精密](https://ygms3208.github.io/search/?q=%E6%9D%B1%E4%BA%AC%E7%B2%BE%E5%AF%86)

## 使われている部品と工程

### エンジン3

[**ピストン**OP50スカート楕円・プロファイル旋削 検査楕円・プロファイル形状東京精密・ミツトヨ](https://ygms3208.github.io/parts/piston/#op50)[**燃料噴射インジェクタ（直噴）**OP40シート・ニードル精密研削 検査シート・ニードルの真円度東京精密・Taylor Hobson](https://ygms3208.github.io/parts/fuel-injector/#op40)[**コモンレール・高圧燃料ポンプ（ディーゼル）**OP60ポンプ部品の精密研削 検査真円度・円筒度東京精密](https://ygms3208.github.io/parts/diesel-common-rail/#op60)

### 駆動系1

[**CVTプーリ**OP50シーブ面・軸研削 検査シーブ面の形状・振れ東京精密・ミツトヨ](https://ygms3208.github.io/parts/cvt-pulley/#op50)

### シャシー1

[**ハブベアリング（第3世代）**OP40軌道面研削 検査軌道面の真円度東京精密・Taylor Hobson](https://ygms3208.github.io/parts/hub-bearing/#op40)

### 電動化ユニット1

[**モータシャフト（中空）・レゾルバ**OP50軸受部・圧入部の研削 検査真円度・振れ東京精密・ミツトヨ](https://ygms3208.github.io/parts/motor-shaft-resolver/#op50)

### 舶用2ストローク低速主機2

[**クロスヘッド（ピン・シュー）**OP60ピンの検査 検査大径ピンの真円度・円筒度東京精密・Taylor Hobson](https://ygms3208.github.io/parts/low-speed-engine-crosshead/#op60)[**低速機関排気弁（油圧駆動）**OP60弁座面・弁棒の研削 検査弁棒の真円度、弁座の振れ東京精密・Taylor Hobson](https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/#op60)

### 舶用4ストローク中速機関1

[**中速機関シリンダライナ**OP110最終検査 検査内径の真円度・円筒度東京精密・Taylor Hobson](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-liner/#op110)

### 大型過給機・燃料噴射・排ガス処理3

[**舶用過給機タービン翼車・ロータ**OP100ロータの仕上げ研削 検査軸受部の真円度・振れ東京精密・Taylor Hobson](https://ygms3208.github.io/parts/marine-turbocharger-turbine-rotor/#op100)[**中速機関燃料噴射ポンプ（プランジャ・バレル）**OP50ラップ仕上げ 検査真円度・円筒度東京精密・Taylor Hobson](https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/#op50)[**中速機関燃料弁（ノズル・電子制御噴射弁）**OP40案内穴・座の研削 検査案内穴・ニードルの真円度東京精密・Taylor Hobson](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/#op40)

### ガスタービン・ガスエンジン発電1

[**ガスタービン ロータ組立・試運転**OP40積み重ね・タイボルト締付け 検査積み重ね時の振れ・同心度（回転台） |](https://ygms3208.github.io/parts/gas-turbine-rotor-assembly-testing/#op40)

### 油圧・旋回・走行1

[**旋回ベアリング（旋回輪）**OP70組立・検査 検査振れTaylor Hobson・ミツトヨ・東京精密](https://ygms3208.github.io/parts/slewing-bearing/#op70)

### 台車・輪軸1

[**ブレーキディスク（鉄道車両）**OP40取付け穴の加工・両面の研削 検査面の振れ・平面度Taylor Hobson・ミツトヨ・東京精密](https://ygms3208.github.io/parts/railway-brake-disc/#op40)

### インプラント1

[**人工股関節ステム**OP30テーパの仕上げ 検査テーパの真円度・角度Taylor Hobson・ミツトヨ・東京精密](https://ygms3208.github.io/parts/hip-stem/#op30)

### 産業用ロボットの部品1

[**波動歯車装置（フレクスプライン）**OP20薄肉の旋削 検査壁厚のむら・真円度Taylor Hobson・ミツトヨ・東京精密](https://ygms3208.github.io/parts/flexspline/#op20)

---
出典：製造工程図鑑「真円度・円筒形状測定機」https://ygms3208.github.io/equipment/roundness-measuring-machine/（更新 2026-12-01、CC BY-NC 4.0）
