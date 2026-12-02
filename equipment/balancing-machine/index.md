---
title: "バランシングマシンとは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/balancing-machine/
description: "回転体を回してアンバランスの量と位置を測り、穴あけや削りで修正する。バランシングマシンの仕組みと使われる部品・工程を図で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
性能・機能試験

# バランシングマシン

回転体を回してアンバランスの量と位置を測り、穴あけや削りで修正する。

- 工程で使用：22
- 部品：20
- 系統：12

（図：バランシングマシンの原理図（模式図））

## バランシングマシンのしくみと使われ方

回転体を支持台に載せて回し、質量の偏り（アンバランス）で生じる振動や力を軸受部のセンサで測り、回転位置の信号と合わせて修正すべき量と角度を求める装置である。修正面を2か所にとる2面修正では、重心の偏りと、軸を傾けるように働く偏りの両方を直せる。測定部、駆動部、ドリルや切削などの修正装置で構成される。

図鑑では、[クランクシャフト](https://ygms3208.github.io/parts/crankshaft/)の測定と自動穴あけ修正、[ブレーキディスクロータ](https://ygms3208.github.io/parts/brake-rotor/)の外周切削による修正、[トルクコンバータ](https://ygms3208.github.io/parts/torque-converter/)の溶接ウェイトによる修正に使う。[ターボチャージャー](https://ygms3208.github.io/parts/turbocharger/)では部品単体の低速バランスに加え、回転体と軸受ハウジングを組んだCHRAを高速で回すバランス（VSR）を行う。[駆動モータ ロータ](https://ygms3208.github.io/parts/traction-motor-rotor/)の測定・自動修正にも使う。舶用エンジンや発電設備では、[中速機関クランク軸（一体鍛造）](https://ygms3208.github.io/parts/medium-speed-engine-crankshaft/)を数十t級の大型横形機で、[同期発電機 突極形回転子](https://ygms3208.github.io/parts/generator-salient-pole-rotor/)を両持ち形の2面修正で釣り合わせるほか、[舶用過給機（ケーシング・組立・試験）](https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/)のロータや[ガスタービン ロータ組立・試運転](https://ygms3208.github.io/parts/gas-turbine-rotor-assembly-testing/)では高速バランスを行う。

アンバランスが残ると、回転に伴う振動・騒音や軸受の寿命低下を招くため、高速で回る部品ほど許容値が厳しい。許容値は回転数と質量から決める釣合い良さの等級で表すのが一般的である。量産では全数を測定・修正し、修正後に再測定して合否を判定する。EVの駆動モータは高回転で使われるため、ロータのバランス精度の重要性が高まっている。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[Schenck](https://ygms3208.github.io/search/?q=Schenck)[国際計測器](https://ygms3208.github.io/search/?q=%E5%9B%BD%E9%9A%9B%E8%A8%88%E6%B8%AC%E5%99%A8)[長浜製作所](https://ygms3208.github.io/search/?q=%E9%95%B7%E6%B5%9C%E8%A3%BD%E4%BD%9C%E6%89%80)

## 使われている部品と工程

### エンジン2

[**クランクシャフト**OP150バランス修正 設備測定＋自動穴あけ修正長浜製作所・国際計測器・Schenck](https://ygms3208.github.io/parts/crankshaft/#op150)[**ターボチャージャー**OP60CHRA組立・高速バランス 設備部品単体の低速バランス＋CHRAの高速バランス（VSR）Schenck・長浜製作所](https://ygms3208.github.io/parts/turbocharger/#op60)

### 駆動系1

[**トルクコンバータ**OP50外周溶接・バランス・リーク 設備溶接ウェイトによる修正長浜製作所・国際計測器](https://ygms3208.github.io/parts/torque-converter/#op50)

### シャシー1

[**ブレーキディスクロータ**OP50バランス修正 設備自動測定・外周切削修正長浜製作所・国際計測器](https://ygms3208.github.io/parts/brake-rotor/#op50)

### 電動化ユニット2

[**駆動モータ ロータ**OP40バランス修正 設備測定・自動修正長浜製作所・国際計測器](https://ygms3208.github.io/parts/traction-motor-rotor/#op40)[**モータシャフト（中空）・レゾルバ**OP70バランス修正 検査2面修正国際計測器・Schenck](https://ygms3208.github.io/parts/motor-shaft-resolver/#op70)

### 舶用4ストローク中速機関1

[**中速機関クランク軸（一体鍛造）**OP120釣合い重りの取付け・バランス 設備大型横形（数十t級）Schenck](https://ygms3208.github.io/parts/medium-speed-engine-crankshaft/#op120)

### 大型過給機・燃料噴射・排ガス処理3

[**舶用過給機タービン翼車・ロータ**OP110過回転試験・バランス 設備単体・ロータの2面バランス修正Schenck](https://ygms3208.github.io/parts/marine-turbocharger-turbine-rotor/#op110)[**舶用過給機コンプレッサ羽根車**OP80過回転試験・バランス 設備単体バランス修正Schenck・長浜製作所](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/#op80)[**舶用過給機（ケーシング・組立・試験）**OP60ロータのバランス確認 設備ロータの組立バランス・高速バランスSchenck](https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/#op60)

### 舶用推進系3

[**舶用減速機歯車**OP90バランス修正・最終検査 検査大型回転体の動バランスSchenck・長浜製作所](https://ygms3208.github.io/parts/marine-reduction-gear/#op90)[**固定ピッチプロペラ**OP90静的バランス 設備静バランス台（ナイフエッジ・ころ支持） |](https://ygms3208.github.io/parts/fixed-pitch-propeller/#op90)[**可変ピッチプロペラ（ハブ・翼・油圧機構）**OP90ピッチ・静バランスの確認 設備静バランス台 |](https://ygms3208.github.io/parts/controllable-pitch-propeller/#op90)

### データセンター向け発電機セット1

[**発電機セット用大型ラジエータ**OP110ファン組付け・振動確認 設備ファン羽根車のバランス修正長浜製作所・国際計測器](https://ygms3208.github.io/parts/genset-radiator/#op110)

### 同期発電機2

[**同期発電機 突極形回転子**OP80バランス修正 設備大型の両持ち形（ローラ支持）、2面修正Schenck・長浜製作所](https://ygms3208.github.io/parts/generator-salient-pole-rotor/#op80)[**同期発電機 突極形回転子**OP90過速度試験 設備防護室の中での高速回転試験Schenck](https://ygms3208.github.io/parts/generator-salient-pole-rotor/#op90)

### ガスタービン・ガスエンジン発電2

[**ガスタービン ロータ組立・試運転**OP30段ごとのバランス 設備立形・単段のバランスSchenck・長浜製作所](https://ygms3208.github.io/parts/gas-turbine-rotor-assembly-testing/#op30)[**ガスタービン ロータ組立・試運転**OP60高速バランス 設備高速バランス設備（真空の防護室）Schenck](https://ygms3208.github.io/parts/gas-turbine-rotor-assembly-testing/#op60)

### 航空エンジン部品2

[**ブリスク（一体翼車）**OP70バランス・回転試験 検査釣合い修正Schenck・国際計測器・長浜製作所](https://ygms3208.github.io/parts/blisk/#op70)[**エンジンシャフト（低圧タービン軸）**OP60非破壊検査・バランス 検査釣合い修正Schenck・国際計測器・長浜製作所](https://ygms3208.github.io/parts/engine-shaft/#op60)

### 台車・輪軸2

[**鉄道車輪（一体圧延車輪）**OP60バランス・最終検査 検査静的アンバランスSchenck・国際計測器・長浜製作所](https://ygms3208.github.io/parts/railway-wheel/#op60)[**ブレーキディスク（鉄道車両）**OP50検査 検査釣合いSchenck・国際計測器・長浜製作所](https://ygms3208.github.io/parts/railway-brake-disc/#op50)

---
出典：製造工程図鑑「バランシングマシン」https://ygms3208.github.io/equipment/balancing-machine/（更新 2026-12-01、CC BY-NC 4.0）
