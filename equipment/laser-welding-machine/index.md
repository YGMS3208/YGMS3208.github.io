---
title: "レーザ溶接機とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/laser-welding-machine/
description: "レーザで局所的に溶かして溶接する。ひずみが小さく高速で、ルーフのブレージング、電池の封口・バスバー、モータの端末溶接に使う。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
溶接・接合

# レーザ溶接機

レーザで局所的に溶かして溶接する。ひずみが小さく高速で、ルーフのブレージング、電池の封口・バスバー、モータの端末溶接に使う。

- 工程で使用：14
- 部品：13
- 系統：8

（図：レーザ溶接機の原理図（模式図））

## レーザ溶接機のしくみと使われ方

レーザ光をレンズで小さな点に集め、高いエネルギー密度で金属を局所的に溶かして接合する装置である。発振器、光ファイバ、加工ヘッド、ヘッドを動かすロボットで構成される。ミラーで光を振るガルバノスキャナを使い、離れた位置から高速で多点を溶接する方式をリモートレーザ溶接という。入熱が小さく、ひずみや熱で性質が変わる範囲（熱影響部）が小さい。

図鑑では、[車体溶接工場（ボデー）](https://ygms3208.github.io/parts/body-shop/)でルーフのレーザブレージング（ろう材を溶かす接合）に使い、[ホットスタンプ部品（Bピラー等）](https://ygms3208.github.io/parts/hot-stamped-parts/)では板厚の違う鋼板を突き合わせたテーラードウェルドブランクをつくる。[リチウムイオン電池セル（角形）](https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/)の封口溶接、[電池モジュール・パック](https://ygms3208.github.io/parts/battery-pack/)のバスバー溶接、[駆動モータ ステータ](https://ygms3208.github.io/parts/traction-motor-stator/)の端末溶接にも使う。

非接触で片側から溶接できるため設計の自由度が高い。一方、突合せ部のすき間や位置ずれの許容が小さく、治具精度や継ぎ目の追従が重要になる。銅やアルミは光を反射しやすいため、波長やビーム形状を工夫する。EV化で電池とモータの溶接箇所が増え、用途が大きく広がっている。

## パワートレイン別の必要量

使用する工程の数に、部品の搭載数量を掛けた目安です。

ガソリン車9

ディーゼル車9

ハイブリッド車14 (+5)

軽自動車9

電気自動車9

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[IPG](https://ygms3208.github.io/search/?q=IPG)[TRUMPF](https://ygms3208.github.io/search/?q=TRUMPF)[ファナック](https://ygms3208.github.io/search/?q=%E3%83%95%E3%82%A1%E3%83%8A%E3%83%83%E3%82%AF)

## 使われている部品と工程

### 完成車工場1

[**車体溶接工場（ボデー）**OP30メインボデー組立（フレーミング） 設備ルーフのレーザブレージング、リモートレーザ溶接TRUMPF・ファナック](https://ygms3208.github.io/parts/body-shop/#op30)

### ボディ部品1

[**ホットスタンプ部品（Bピラー等）**OP10ブランキング 設備テーラードウェルドブランク（TWB）の突合せ溶接TRUMPF](https://ygms3208.github.io/parts/hot-stamped-parts/#op10)

### エンジン1

[**燃料噴射インジェクタ（直噴）**OP50駆動部組付け・溶接 設備全周溶接 |](https://ygms3208.github.io/parts/fuel-injector/#op50)

### 駆動系2

[**CVTスチールベルト**OP30リング製造 設備薄板リングの溶接 |](https://ygms3208.github.io/parts/cvt-steel-belt/#op30)[**トルクコンバータ**OP30シェル溶接 設備高速溶接TRUMPF](https://ygms3208.github.io/parts/torque-converter/#op30)

### 電動化ユニット5

[**リチウムイオン電池セル（角形）**OP70タブ溶接・缶挿入 設備集電体と端子の溶接TRUMPF](https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/#op70)[**リチウムイオン電池セル（角形）**OP80封口溶接 設備全周溶接TRUMPF・IPG](https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/#op80)[**電池モジュール・パック**OP30バスバー溶接 設備ガルバノスキャナによる高速溶接TRUMPF・IPG](https://ygms3208.github.io/parts/battery-pack/#op30)[**駆動モータ ステータ**OP50端末溶接 設備端末溶接TRUMPF](https://ygms3208.github.io/parts/traction-motor-stator/#op50)[**インバータ（組立）**OP30パワー部組付け 設備バスバー溶接TRUMPF](https://ygms3208.github.io/parts/inverter/#op30)

### 内装・安全部品2

[**シート**OP30フレーム溶接 設備リモートレーザ溶接 |](https://ygms3208.github.io/parts/seat/#op30)[**エアバッグ**OP50インフレータ製造 設備封止溶接 |](https://ygms3208.github.io/parts/airbag/#op50)

### データセンター向け発電機セット1

[**発電機セット排気系（サイレンサ・伸縮継手）**OP70ベローズ成形（伸縮継手） 設備薄肉円筒の長手継手（TIG・プラズマ自動溶接も多い）TRUMPF](https://ygms3208.github.io/parts/genset-exhaust-silencer/#op70)

### ガスタービン・ガスエンジン発電1

[**ガスタービン 燃焼器（ライナ・尾筒）**OP30溶接 設備継ぎ目の溶接 |](https://ygms3208.github.io/parts/gas-turbine-combustor/#op30)

---
出典：製造工程図鑑「レーザ溶接機」https://ygms3208.github.io/equipment/laser-welding-machine/（更新 2026-10-19、CC BY-NC 4.0）
