---
title: "レーザトラッカとは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/laser-tracker/
description: "レーザで反射球の位置を追いかけ、数十mの範囲の3次元座標を測る可搬式の測定機。大物部品の芯出しや据付けの計測に使う。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
寸法・形状測定

# レーザトラッカ

レーザで反射球の位置を追いかけ、数十mの範囲の3次元座標を測る可搬式の測定機。大物部品の芯出しや据付けの計測に使う。

- 工程で使用：29
- 部品：19
- 系統：8

（図：レーザトラッカの原理図（模式図））

## レーザトラッカのしくみと使われ方

三脚などに据えた本体からレーザ光を出し、測りたい点に当てた反射球（中に3枚の鏡を組んだ反射体を入れた球）を自動で追いかけ、反射球までの距離と水平・垂直の2つの角度から3次元座標を求める可搬式の測定機である。反射球を工作物の面や穴に当てて動かせば、数十mの範囲で座標を連続して取れる。本体を移動して測るときは、共通の基準点を測ってデータをつなぎ合わせる。

この図鑑では、[主機台板（溶接構造）](https://ygms3208.github.io/parts/low-speed-engine-bedplate/)の墨出し・取り代の確認と主軸受穴のラインボーリングの一直線度、[舶用クランク軸（組立式）](https://ygms3208.github.io/parts/marine-crankshaft-semi-built/)の焼ばめ組立でのスローの位相角に使われる。[低速主機の組立・陸上運転](https://ygms3208.github.io/parts/low-speed-engine-assembly-shop-test/)では台板の水平・ねじれを、[固定ピッチプロペラ](https://ygms3208.github.io/parts/fixed-pitch-propeller/)ではピッチと翼輪郭を、[軸系の据付け・アライメント](https://ygms3208.github.io/parts/shafting-installation-alignment/)では軸心線を測る。[発電機セット共通台床（ベースフレーム）](https://ygms3208.github.io/parts/genset-base-frame/)の座面高さや[ガスタービン ケーシング](https://ygms3208.github.io/parts/gas-turbine-casing/)の同軸度の測定にも用いる。

精度は距離によって変わり、目安として十数μm＋1mあたり数μm前後とされる。[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)に載らない大物を、加工機の上や組立場でそのまま測れるのが最大の利点である。一方、空気の温度むらや床の振動、工作物の温度変化の影響を受けやすく、長い距離では測る時間帯や温度補正が結果を左右する。設計データと比べる解析ソフトと、どこを基準にとるかの決め方が導入効果を左右する。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[FARO](https://ygms3208.github.io/search/?q=FARO)[Hexagon（Leica）](https://ygms3208.github.io/search/?q=Hexagon%EF%BC%88Leica%EF%BC%89)

## 使われている部品と工程

### 舶用2ストローク低速主機11

[**主機台板（溶接構造）**OP60墨出し・取り代の確認 検査全長にわたる取り代の確認と基準線の設定Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/low-speed-engine-bedplate/#op60)[**主機台板（溶接構造）**OP80主軸受穴のラインボーリング 検査主軸受穴の中心の一直線度Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/low-speed-engine-bedplate/#op80)[**主機台板（溶接構造）**OP100最終検査・清掃・防錆 検査主要寸法・主軸受穴位置の記録Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/low-speed-engine-bedplate/#op100)[**架構（フレームボックス）**OP60上下面の加工 検査取り代と加工基準の確認Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/low-speed-engine-frame-box/#op60)[**架構（フレームボックス）**OP90寸法検査・清掃・塗装 検査ガイド面位置・全体寸法の記録Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/low-speed-engine-frame-box/#op90)[**シリンダフレーム（掃気室一体）**OP90寸法検査・清掃 検査ライナ穴位置・全体寸法Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/low-speed-engine-cylinder-frame/#op90)[**舶用クランク軸（組立式）**OP80焼ばめ組立 検査各スローの位相角・ピン位置の測定Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/marine-crankshaft-semi-built/#op80)[**舶用クランク軸（組立式）**OP110最終検査 検査振れ・位相・ストロークの測定Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/marine-crankshaft-semi-built/#op110)[**低速主機の組立・陸上運転**OP10台板の据付け・芯出し 検査台板の水平・ねじれ、主軸受穴の芯Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/low-speed-engine-assembly-shop-test/#op10)[**低速主機の組立・陸上運転**OP30架構・シリンダフレームの搭載 検査ガイド面と主軸受の位置関係Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/low-speed-engine-assembly-shop-test/#op30)[**低速主機の組立・陸上運転**OP100開放点検・分解・出荷 検査再組立に備えた位置の記録Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/low-speed-engine-assembly-shop-test/#op100)

### 舶用4ストローク中速機関1

[**中速機関シリンダブロック**OP120洗浄・最終検査 検査長い基準面・穴位置の確認Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/medium-speed-engine-block/#op120)

### 舶用推進系8

[**固定ピッチプロペラ**OP10鋳型の製作 検査鋳型の翼面形状の確認（工場による）Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/fixed-pitch-propeller/#op10)[**固定ピッチプロペラ**OP40形状測定・けがき 検査大物全体の基準づくりHexagon（Leica）・FARO](https://ygms3208.github.io/parts/fixed-pitch-propeller/#op40)[**固定ピッチプロペラ**OP80ピッチ・形状測定 検査ピッチ・翼輪郭の測定Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/fixed-pitch-propeller/#op80)[**可変ピッチプロペラ（ハブ・翼・油圧機構）**OP90ピッチ・静バランスの確認 検査翼ピッチの測定Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/controllable-pitch-propeller/#op90)[**プロペラ軸・中間軸**OP100最終検査 検査長尺軸の振れ・真直度Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/propeller-shaft-intermediate-shaft/#op100)[**船尾管軸受・シール**OP80軸受の組込み 検査軸受の位置と傾きHexagon（Leica）・FARO](https://ygms3208.github.io/parts/stern-tube-bearing-seal/#op80)[**軸系の据付け・アライメント**OP10軸心線の設定 検査軸心線の設定、船尾骨材の位置測定Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/shafting-installation-alignment/#op10)[**軸系の据付け・アライメント**OP30船尾管・軸受の据付け 検査位置・傾きの確認Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/shafting-installation-alignment/#op30)

### データセンター向け発電機セット4

[**発電機セット共通台床（ベースフレーム）**OP20組立・仮付け 検査対角寸法・ねじれの確認Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/genset-base-frame/#op20)[**発電機セット共通台床（ベースフレーム）**OP90寸法検査 検査座面高さ・穴位置の3次元測定Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/genset-base-frame/#op90)[**発電機セット防音パッケージ（エンクロージャ）**OP30骨組み溶接 検査対角寸法・ねじれHexagon（Leica）・FARO](https://ygms3208.github.io/parts/genset-acoustic-enclosure/#op30)[**発電機セット組立（芯出し・連結）**OP10台床据付け・レベル出し 検査座面の高さ・水平の確認Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/genset-assembly-alignment/#op10)

### 同期発電機1

[**同期発電機 固定子フレーム**OP80寸法検査 検査可搬式で同軸度・軸心高を測るHexagon（Leica）・FARO](https://ygms3208.github.io/parts/generator-stator-frame/#op80)

### ガスタービン・ガスエンジン発電2

[**ガスタービン ケーシング**OP70寸法検査 検査割り面・フランジの位置、同軸度Hexagon（Leica）・FARO](https://ygms3208.github.io/parts/gas-turbine-casing/#op70)[**ガスタービン ロータ組立・試運転**OP70本体組立 検査ケーシング・軸受の芯出しHexagon（Leica）・FARO](https://ygms3208.github.io/parts/gas-turbine-rotor-assembly-testing/#op70)

### 作業機・足回り1

[**ブーム（油圧ショベル）**OP40ボス穴の中ぐり 検査穴の位置・平行FARO・Hexagon（Leica）](https://ygms3208.github.io/parts/excavator-boom/#op40)

### 台車・輪軸1

[**台車枠**OP50機械加工 検査取付け座の位置FARO・Hexagon（Leica）](https://ygms3208.github.io/parts/bogie-frame/#op50)

---
出典：製造工程図鑑「レーザトラッカ」https://ygms3208.github.io/equipment/laser-tracker/（更新 2026-12-01、CC BY-NC 4.0）
