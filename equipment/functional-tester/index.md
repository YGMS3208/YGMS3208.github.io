---
title: "機能試験装置とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/functional-tester/
description: "組み立てた部品を実際に動かして、作動トルク・油圧・電気機能などを確認する試験装置の総称。機能試験装置の仕組みと使われる部品・工程を図で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
性能・機能試験

# 機能試験装置

組み立てた部品を実際に動かして、作動トルク・油圧・電気機能などを確認する試験装置の総称。

- 工程で使用：59
- 部品：38
- 系統：17

（図：機能試験装置の原理図（模式図））

## 機能試験装置のしくみと使われ方

機能試験装置は、組み立てた部品やユニットを実際に動かし、作動トルク、油圧、応答、電気機能などが設計どおりかを確かめる試験装置の総称である。モータや油圧源で被試験品を駆動・加圧し、トルク計、圧力センサ、流量計、電流・電圧の計測器で特性を取り込み、基準値と比べて合否を判定する。量産ラインの最後で全数を確かめるものは、EOL（エンドオブライン）試験機とも呼ばれる。

この図鑑では、[バルブボディ（AT油圧制御）](https://ygms3208.github.io/parts/valve-body/)の油圧特性・リーク、[ハブベアリング（第3世代）](https://ygms3208.github.io/parts/hub-bearing/)の回転トルク・予圧・音響、[電動パワーステアリング（ラック＆ピニオン）](https://ygms3208.github.io/parts/electric-power-steering/)のアシスト特性、[インバータ（組立）](https://ygms3208.github.io/parts/inverter/)のEOL試験、[ECU（電子制御ユニット）](https://ygms3208.github.io/parts/ecu/)の機能試験（FCT）などに使われる。舶用エンジンや発電設備では、[中速機関燃料弁（ノズル・電子制御噴射弁）](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/)の開弁圧の確認、[可変ピッチプロペラ（ハブ・翼・油圧機構）](https://ygms3208.github.io/parts/controllable-pitch-propeller/)のピッチ変更作動、[発電機セット工場負荷試験](https://ygms3208.github.io/parts/genset-factory-load-test/)のステップ負荷・過渡応答試験、[データセンター用真空遮断器（VCB）](https://ygms3208.github.io/parts/vacuum-circuit-breaker/)の開閉特性試験にも用いる。

試験装置で重要なのは、測る値そのものより判定の確からしさである。治具への取付けのばらつき、油温や室温、慣らし運転の有無で値が変わるため、条件をそろえる仕組みと、基準品（マスタワーク）による日常点検が欠かせない。計測器の校正周期、判定値の根拠、試験データの保存方法も仕様に含めて決めておく。試験時間がライン全体の能力を決めることも多く、多連化や並行試験で時間を短くする工夫が求められる。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[OMICRON](https://ygms3208.github.io/search/?q=OMICRON)[ムサシインテック](https://ygms3208.github.io/search/?q=%E3%83%A0%E3%82%B5%E3%82%B7%E3%82%A4%E3%83%B3%E3%83%86%E3%83%83%E3%82%AF)

## 使われている部品と工程

### 駆動系4

[**バルブボディ（AT油圧制御）**OP70油圧機能試験 検査油圧特性・応答・リーク |](https://ygms3208.github.io/parts/valve-body/#op70)[**CVTプーリ**OP70組立・検査 検査作動・油圧 |](https://ygms3208.github.io/parts/cvt-pulley/#op70)[**ディファレンシャルギヤ（ハイポイド）**OP70デフ組立・プリロード調整 検査回転トルク・バックラッシ |](https://ygms3208.github.io/parts/hypoid-gear/#op70)[**ドライブシャフト（等速ジョイント）**OP80検査 検査回転トルク・ガタ・作動角 |](https://ygms3208.github.io/parts/driveshaft-cv-joint/#op80)

### シャシー5

[**ハブベアリング（第3世代）**OP70機能検査 検査回転トルク・予圧・音響 |](https://ygms3208.github.io/parts/hub-bearing/#op70)[**ブレーキキャリパ**OP60気密・作動検査 検査作動圧・戻り量 |](https://ygms3208.github.io/parts/brake-caliper/#op60)[**ABS・ESC油圧ユニット**OP60ECU結合・機能検査 検査液圧・応答特性 |](https://ygms3208.github.io/parts/abs-esc-hydraulic-unit/#op60)[**電動パワーステアリング（ラック＆ピニオン）**OP80組立・性能試験 検査作動トルク・アシスト特性・異音 |](https://ygms3208.github.io/parts/electric-power-steering/#op80)[**タイロッド・ボールジョイント**OP50検査 検査揺動・回転トルク、ガタ |](https://ygms3208.github.io/parts/tie-rod-ball-joint/#op50)

### 電動化ユニット1

[**インバータ（組立）**OP50EOL試験 検査電力変換・保護機能 |](https://ygms3208.github.io/parts/inverter/#op50)

### 電装・電子1

[**ECU（電子制御ユニット）**OP80ICT・機能検査 検査機能試験（FCT） |](https://ygms3208.github.io/parts/ecu/#op80)

### 内装・安全部品2

[**シート**OP100機能検査 検査作動力・電装機能 |](https://ygms3208.github.io/parts/seat/#op100)[**シートベルト**OP50組立・機能検査 検査ロック作動・引出し力 |](https://ygms3208.github.io/parts/seat-belt/#op50)

### 熱マネジメント1

[**電動コンプレッサ（スクロール）**OP50性能・リーク試験 検査冷媒性能 |](https://ygms3208.github.io/parts/electric-compressor/#op50)

### 舶用2ストローク低速主機1

[**低速機関排気弁（油圧駆動）**OP100組立・作動試験 検査油圧・空気による開閉試験、リフトの計測 |](https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/#op100)

### 大型過給機・燃料噴射・排ガス処理4

[**中速機関燃料弁（ノズル・電子制御噴射弁）**OP70組立・開弁圧の設定 検査開弁圧・座の漏れの確認 |](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/#op70)[**中速機関燃料弁（ノズル・電子制御噴射弁）**OP80電子制御噴射弁の組付け 検査応答時間・作動の確認 |](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/#op80)[**舶用SCR脱硝装置（反応器・触媒）**OP80作動試験・NOx計測 検査尿素水の供給・噴射と制御の確認 |](https://ygms3208.github.io/parts/marine-scr-denox-system/#op80)[**舶用排ガススクラバ（SOx洗浄塔）**OP80作動試験・性能確認 検査ポンプ・弁・制御の作動確認 |](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/#op80)

### 舶用推進系2

[**舶用減速機（ケース・組立試験）**OP60クラッチ・推力軸受の組立 検査クラッチの作動油圧・入り切りの確認 |](https://ygms3208.github.io/parts/marine-gearbox-assembly/#op60)[**可変ピッチプロペラ（ハブ・翼・油圧機構）**OP80圧力・作動試験 検査油圧ユニットでのピッチ変更作動、角度検出の校正 |](https://ygms3208.github.io/parts/controllable-pitch-propeller/#op80)

### データセンター向け発電機セット5

[**発電機セット燃料デイタンク（小出槽）**OP80液面制御の機能試験 検査液位を変えたスイッチ・警報の動作確認 |](https://ygms3208.github.io/parts/genset-fuel-day-tank/#op80)[**発電機セット工場負荷試験**OP20始動試験 検査波形記録計で始動時間を記録 |](https://ygms3208.github.io/parts/genset-factory-load-test/#op20)[**発電機セット工場負荷試験**OP30保護装置の作動試験 検査模擬信号による警報・停止の確認 |](https://ygms3208.github.io/parts/genset-factory-load-test/#op30)[**発電機セット工場負荷試験**OP50ステップ負荷・過渡応答試験 検査波形記録計で電圧・周波数の過渡変化を記録 |](https://ygms3208.github.io/parts/genset-factory-load-test/#op50)[**発電機セット工場負荷試験**OP90並列運転試験 検査同期投入・負荷分担の記録 |](https://ygms3208.github.io/parts/genset-factory-load-test/#op90)

### 同期発電機1

[**同期発電機 ブラシレス励磁機・AVR**OP90AVRの機能検査 検査模擬入力による電圧調整・保護機能の確認 |](https://ygms3208.github.io/parts/generator-brushless-exciter-avr/#op90)

### データセンター向け電気・制御系24

[**データセンター用低圧配電盤（発電機盤・閉鎖形）**OP80ブスバー組立・締付け 検査マイクロオーム計で接続部の抵抗 |](https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/#op80)[**データセンター用低圧配電盤（発電機盤・閉鎖形）**OP100配線チェック・シーケンス試験 検査模擬信号によるシーケンスの確認 |](https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/#op100)[**データセンター用高圧配電盤（メタルクラッド形）**OP70主回路組立 検査マイクロオーム計で主回路抵抗 |](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/#op70)[**データセンター用高圧配電盤（メタルクラッド形）**OP90保護継電器試験 検査三相電流・電圧を出す継電器試験装置OMICRON・ムサシインテック](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/#op90)[**データセンター用高圧配電盤（メタルクラッド形）**OP110シーケンス・総合試験 検査模擬信号によるシーケンスの確認 |](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/#op110)[**データセンター用真空遮断器（VCB）**OP70気密・真空度検査 検査マグネトロン法による内圧の測定（磁界中の放電電流から求める） |](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op70)[**データセンター用真空遮断器（VCB）**OP120開閉特性・耐久試験 検査開閉特性試験器（ストローク・時間・速度） |](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op120)[**データセンター用真空遮断器（VCB）**OP130耐電圧・主回路抵抗試験 検査マイクロオーム計で主回路抵抗 |](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op130)[**データセンター用真空遮断器（VCB）**OP140短絡遮断試験（形式試験） 検査短絡発電機などを使う大電力試験設備 |](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op140)[**データセンター用気中遮断器（ACB）**OP70開閉・引外し特性試験 検査開閉時間の測定、引外し装置の電流注入試験 |](https://ygms3208.github.io/parts/air-circuit-breaker/#op70)[**データセンター用気中遮断器（ACB）**OP80耐電圧・主回路抵抗試験 検査マイクロオーム計で主回路抵抗 |](https://ygms3208.github.io/parts/air-circuit-breaker/#op80)[**データセンター用気中遮断器（ACB）**OP90短絡遮断・温度上昇試験（形式試験） 検査大電力試験設備、大電流の通電試験設備 |](https://ygms3208.github.io/parts/air-circuit-breaker/#op90)[**データセンター用自動切替開閉器（ATS）**OP70切替動作試験 検査2電源の模擬と切替時間の記録 |](https://ygms3208.github.io/parts/automatic-transfer-switch/#op70)[**データセンター用自動切替開閉器（ATS）**OP80耐電圧・主回路抵抗試験 検査マイクロオーム計で主回路抵抗 |](https://ygms3208.github.io/parts/automatic-transfer-switch/#op80)[**データセンター用自動切替開閉器（ATS）**OP90耐久・短時間耐電流試験（形式試験） 検査大電力試験設備での短時間耐電流 |](https://ygms3208.github.io/parts/automatic-transfer-switch/#op90)[**データセンター用発電機並列盤（同期・負荷分担）**OP50PLCプログラムの書込み・入出力確認 検査入出力シミュレータ |](https://ygms3208.github.io/parts/generator-paralleling-switchgear/#op50)[**データセンター用発電機並列盤（同期・負荷分担）**OP60保護継電器試験 検査三相電流・電圧を出す継電器試験装置OMICRON・ムサシインテック](https://ygms3208.github.io/parts/generator-paralleling-switchgear/#op60)[**データセンター用発電機並列盤（同期・負荷分担）**OP70同期投入試験 検査2系統の可変電源、位相差の設定 |](https://ygms3208.github.io/parts/generator-paralleling-switchgear/#op70)[**データセンター用発電機並列盤（同期・負荷分担）**OP80負荷分担・台数制御の試験 検査発電機・負荷のシミュレータ |](https://ygms3208.github.io/parts/generator-paralleling-switchgear/#op80)[**データセンター用発電機並列盤（同期・負荷分担）**OP90監視システムとの通信試験 検査通信テスタ・監視装置の模擬 |](https://ygms3208.github.io/parts/generator-paralleling-switchgear/#op90)[**データセンター用大容量UPS（インバータ盤・蓄電池盤）**OP80総合特性試験 検査電力分析計・波形記録計 |](https://ygms3208.github.io/parts/data-center-ups/#op80)[**データセンター用大容量UPS（インバータ盤・蓄電池盤）**OP90並列運転試験 検査並列運転時の電流・分担の記録 |](https://ygms3208.github.io/parts/data-center-ups/#op90)[**データセンター用大容量UPS（インバータ盤・蓄電池盤）**OP100ヒートラン（連続負荷運転） 検査部品温度の連続記録 |](https://ygms3208.github.io/parts/data-center-ups/#op100)[**データセンター用主燃料タンク・移送ポンプユニット**OP80漏えい検知の試験 検査検知層の加圧・減圧試験と警報の確認 |](https://ygms3208.github.io/parts/data-center-main-fuel-tank/#op80)

### ガスタービン・ガスエンジン発電1

[**ガスエンジン発電設備 組立・試験**OP40ノッキング・燃焼監視の組付け 検査センサ信号と制御の確認 |](https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/#op40)

### ボールねじ2

[**精密ボールねじ（研削ボールねじ）**OP90組立・予圧調整 検査予圧トルクの測定OMICRON・ムサシインテック](https://ygms3208.github.io/parts/precision-ball-screw/#op90)[**精密ボールねじ（研削ボールねじ）**OP100リード精度・トルク検査 検査トルク変動OMICRON・ムサシインテック](https://ygms3208.github.io/parts/precision-ball-screw/#op100)

### 油圧・旋回・走行2

[**油圧シリンダ**OP80耐圧・作動試験・塗装 検査作動・ストロークOMICRON・ムサシインテック](https://ygms3208.github.io/parts/hydraulic-cylinder/#op80)[**旋回ベアリング（旋回輪）**OP70組立・検査 検査回転トルク・すきまOMICRON・ムサシインテック](https://ygms3208.github.io/parts/slewing-bearing/#op70)

### 手術器具1

[**骨用ドリル（手術用）**OP60検査・切れ味の試験 検査模擬骨の穴あけ試験（抜取り）OMICRON・ムサシインテック](https://ygms3208.github.io/parts/bone-drill/#op60)

### 産業用ロボットの部品2

[**精密減速機（RV形）**OP70性能試験 検査ロストモーション・角度伝達誤差OMICRON・ムサシインテック](https://ygms3208.github.io/parts/rv-reducer/#op70)[**波動歯車装置（フレクスプライン）**OP60角度伝達・寿命の試験 検査角度伝達誤差・ロストモーションOMICRON・ムサシインテック](https://ygms3208.github.io/parts/flexspline/#op60)

---
出典：製造工程図鑑「機能試験装置」https://ygms3208.github.io/equipment/functional-tester/（更新 2026-12-01、CC BY-NC 4.0）
