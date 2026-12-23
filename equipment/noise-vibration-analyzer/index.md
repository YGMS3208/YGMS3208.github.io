---
title: "異音・振動診断装置とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/noise-vibration-analyzer/
description: "音や振動を計測・解析して異常を見つける。異音・振動診断装置の仕組みと使われる部品・工程を図で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
性能・機能試験

# 異音・振動診断装置

音や振動を計測・解析して異常を見つける。

- 工程で使用：18
- 部品：18
- 系統：13

（図：異音・振動診断装置の原理図（模式図））

## 異音・振動診断装置のしくみと使われ方

異音・振動診断装置は、機械や製品が動いているときの音と振動を加速度センサやマイクロホンで測り、周波数ごとの成分に分けて解析して、異常の有無や原因を調べる装置である。振動の大きさに加え、FFT解析（周波数分析）でどの回転数に同期した成分が大きいかを見ると、軸受の傷、歯車のかみ合い、回転体の不釣合い、取付けのゆるみなどを見分けられる。量産品の全数検査に組み込む専用機と、試運転や設備保全に使う可搬式の計測器がある。

この図鑑では、[完成検査・出荷](https://ygms3208.github.io/parts/final-inspection/)の走行確認で車内の音と振動を計測する工程に使われる。舶用エンジンや発電設備では、[低速主機の組立・陸上運転](https://ygms3208.github.io/parts/low-speed-engine-assembly-shop-test/)と[中速機関組立・試運転](https://ygms3208.github.io/parts/medium-speed-engine-assembly-test/)の機関振動の計測、[舶用過給機（ケーシング・組立・試験）](https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/)の回転数ごとの振動の確認、[軸系の据付け・アライメント](https://ygms3208.github.io/parts/shafting-installation-alignment/)での海上試運転時のねじり振動の計測、[発電機セット工場負荷試験](https://ygms3208.github.io/parts/genset-factory-load-test/)の振動・騒音測定、[ガスタービン 圧縮機翼（動翼・静翼）](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/)の固有振動数の確認、[ガスタービン ロータ組立・試運転](https://ygms3208.github.io/parts/gas-turbine-rotor-assembly-testing/)の軸振動・燃焼振動の監視など、出荷前の試運転で幅広く用いる。

異音検査の自動化は、人の耳による官能検査を数値の判定に置き換えることが目的だが、良品のばらつきの範囲と、不良品の特徴が現れる周波数帯を実測データで決めないと、過検出や見逃しが起こる。工場内の騒音や、治具・試験台そのものの振動を拾わないよう、センサの取付け位置と防振に注意する。設備保全では振動の傾向を継続して記録し、値が上がり始めた段階で軸受交換などを計画する予知保全に使われる。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[リオン](https://ygms3208.github.io/search/?q=%E3%83%AA%E3%82%AA%E3%83%B3)[小野測器](https://ygms3208.github.io/search/?q=%E5%B0%8F%E9%87%8E%E6%B8%AC%E5%99%A8)

## 使われている部品と工程

### 完成車工場1

[**完成検査・出荷**OP70走行確認・出荷 検査車内音・振動の計測小野測器](https://ygms3208.github.io/parts/final-inspection/#op70)

### 舶用2ストローク低速主機1

[**低速主機の組立・陸上運転**OP90陸上運転（工場試運転） 検査機関の振動計測 |](https://ygms3208.github.io/parts/low-speed-engine-assembly-shop-test/#op90)

### 舶用4ストローク中速機関1

[**中速機関組立・試運転**OP90立会試験・排ガス認証 検査機関と台座の振動計測 |](https://ygms3208.github.io/parts/medium-speed-engine-assembly-test/#op90)

### 大型過給機・燃料噴射・排ガス処理1

[**舶用過給機（ケーシング・組立・試験）**OP60ロータのバランス確認 検査回転数ごとの振動 |](https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/#op60)

### 舶用推進系2

[**舶用減速機（ケース・組立試験）**OP80運転試験・開放点検 検査振動・騒音の計測 |](https://ygms3208.github.io/parts/marine-gearbox-assembly/#op80)[**軸系の据付け・アライメント**OP80海上試運転での確認 検査ねじり振動・軸受温度・船尾振動の計測 |](https://ygms3208.github.io/parts/shafting-installation-alignment/#op80)

### データセンター向け発電機セット4

[**発電機セット用高速ディーゼル機関（組立・試運転）**OP110性能・調速試験 検査運転中の振動・異音小野測器・リオン](https://ygms3208.github.io/parts/genset-high-speed-diesel-engine/#op110)[**発電機セット用大型ラジエータ**OP110ファン組付け・振動確認 検査回転時の振動・異音小野測器・リオン](https://ygms3208.github.io/parts/genset-radiator/#op110)[**発電機セット防音パッケージ（エンクロージャ）**OP110騒音測定 検査騒音計による外周の音圧レベルリオン・小野測器](https://ygms3208.github.io/parts/genset-acoustic-enclosure/#op110)[**発電機セット工場負荷試験**OP70振動・騒音測定 検査振動計・騒音計リオン・小野測器](https://ygms3208.github.io/parts/genset-factory-load-test/#op70)

### 同期発電機1

[**同期発電機 組立・試験**OP50無負荷・短絡特性試験 検査軸受の振動 |](https://ygms3208.github.io/parts/generator-assembly-testing/#op50)

### データセンター向け電気・制御系1

[**データセンター用主燃料タンク・移送ポンプユニット**OP110ポンプユニットの運転試験 検査ポンプ・電動機の振動・騒音小野測器・リオン](https://ygms3208.github.io/parts/data-center-main-fuel-tank/#op110)

### ガスタービン・ガスエンジン発電2

[**ガスタービン 圧縮機翼（動翼・静翼）**OP80固有振動数の確認 検査加振して固有振動数を測る |](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/#op80)[**ガスタービン ロータ組立・試運転**OP90試運転 検査軸振動・燃焼振動 |](https://ygms3208.github.io/parts/gas-turbine-rotor-assembly-testing/#op90)

### 歯車1

[**量産歯車（はすば歯車）**OP110洗浄・最終検査 検査騒音の周波数分析リオン・小野測器](https://ygms3208.github.io/parts/gear-mass-production/#op110)

### 油圧・旋回・走行1

[**油圧ポンプ（斜板式ピストンポンプ）**OP60性能試験 検査音と振動リオン・小野測器](https://ygms3208.github.io/parts/hydraulic-pump-block/#op60)

### 台車・輪軸1

[**軸箱（軸受箱）**OP60回転試験 検査回転時の音と振動リオン・小野測器](https://ygms3208.github.io/parts/axle-box/#op60)

### 産業用ロボットの部品1

[**精密減速機（RV形）**OP70性能試験 検査振動・異音リオン・小野測器](https://ygms3208.github.io/parts/rv-reducer/#op70)

---
出典：製造工程図鑑「異音・振動診断装置」https://ygms3208.github.io/equipment/noise-vibration-analyzer/（更新 2026-12-01、CC BY-NC 4.0）
