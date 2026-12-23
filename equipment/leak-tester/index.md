---
title: "リークテスタとは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/leak-tester/
description: "部品に空気圧をかけ、圧力変化から漏れを測る。鋳物の水路・油路、組立品の気密に使う。リークテスタの仕組みと使われる部品・工程を図で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
非破壊・材質検査

# リークテスタ

部品に空気圧をかけ、圧力変化から漏れを測る。鋳物の水路・油路、組立品の気密に使う。

- 工程で使用：47
- 部品：41
- 系統：15

（図：リークテスタの原理図（模式図））

## リークテスタのしくみと使われ方

部品の内部に空気を一定の圧力で入れて封じ、一定時間の圧力の変化から漏れの有無と量を測る装置である。広く使われる差圧式は、検査品と漏れのない基準容器（マスター）に同じ圧力をかけ、両者の圧力差を高感度の差圧センサで読むため、温度などの影響を打ち消しやすい。加圧・計測回路、差圧センサ、開口部をふさぐシール治具で構成される。

図鑑では、[シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)と[トランスミッションケース](https://ygms3208.github.io/parts/transmission-case/)をエア差圧式で検査し、[シリンダーヘッド](https://ygms3208.github.io/parts/cylinder-head/)では水路・油路・燃焼室の漏れを見る。[エンジン組立・試験](https://ygms3208.github.io/parts/engine-assembly/)では組立品のエアリークを測る。[モータ・e-Axleハウジング](https://ygms3208.github.io/parts/e-axle-housing/)、[バッテリケース（電池パック筐体）](https://ygms3208.github.io/parts/battery-case/)では冷却水路や筐体の気密を、[ECU（電子制御ユニット）](https://ygms3208.github.io/parts/ecu/)では防水性を確認する。舶用エンジンや発電設備では、[中速機関燃料弁（ノズル・電子制御噴射弁）](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/)の座の漏れ、[発電機セット用大型ラジエータ](https://ygms3208.github.io/parts/genset-radiator/)や[発電機セット燃料デイタンク（小出槽）](https://ygms3208.github.io/parts/genset-fuel-day-tank/)の漏れ試験、[ガスエンジン発電設備 組立・試験](https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/)のガス配管の気密試験にも使われる。

鋳物は鋳巣が貫通すると漏れになるため、加工後の全数検査が基本である。測定値は洗浄直後のワークの温度変化や加圧による容器の膨らみの影響を受けるため、待ち時間や補正の設定が重要になる。より小さな漏れの検出には、ヘリウムなどのトレーサガスを使う方式と使い分ける。EV化で冷却水路や電池パックなど気密を求める部位が増えている。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[コスモ計器](https://ygms3208.github.io/search/?q=%E3%82%B3%E3%82%B9%E3%83%A2%E8%A8%88%E5%99%A8)[フクダ](https://ygms3208.github.io/search/?q=%E3%83%95%E3%82%AF%E3%83%80)

## 使われている部品と工程

### 完成車工場1

[**組立工場**OP60ファイナルライン：シート・液類充填 検査冷媒・ブレーキ系の真空保持確認コスモ計器・フクダ](https://ygms3208.github.io/parts/final-assembly/#op60)

### エンジン8

[**シリンダーブロック**OP130リークテスト 検査エア差圧式リークテスタコスモ計器・フクダ](https://ygms3208.github.io/parts/cylinder-block/#op130)[**シリンダーヘッド**OP50鋳物検査 検査粗材段階のウォータジャケット漏れコスモ計器・フクダ](https://ygms3208.github.io/parts/cylinder-head/#op50)[**シリンダーヘッド**OP100洗浄・リーク検査 検査水路・油路・燃焼室コスモ計器・フクダ](https://ygms3208.github.io/parts/cylinder-head/#op100)[**ターボチャージャー**OP70最終組立・性能確認 検査オイル・排気の漏れコスモ計器](https://ygms3208.github.io/parts/turbocharger/#op70)[**燃料噴射インジェクタ（直噴）**OP60流量・噴霧試験 検査高圧燃料の漏れコスモ計器](https://ygms3208.github.io/parts/fuel-injector/#op60)[**コモンレール・高圧燃料ポンプ（ディーゼル）**OP80耐圧・流量試験 検査高圧での漏れコスモ計器](https://ygms3208.github.io/parts/diesel-common-rail/#op80)[**排気系・触媒コンバータ**OP60気密試験 検査排気系の気密コスモ計器](https://ygms3208.github.io/parts/catalytic-converter/#op60)[**エンジン組立・試験**OP50組立後リーク 検査組立エンジンのエアリークコスモ計器・フクダ](https://ygms3208.github.io/parts/engine-assembly/#op50)

### 駆動系3

[**トランスミッションケース**OP70リークテスト・最終検査 検査エア差圧式コスモ計器・フクダ](https://ygms3208.github.io/parts/transmission-case/#op70)[**トルクコンバータ**OP50外周溶接・バランス・リーク 検査気密コスモ計器](https://ygms3208.github.io/parts/torque-converter/#op50)[**トランスミッション組立・試験**OP50油充填・リークテスト 検査組立品のエアリークコスモ計器・フクダ](https://ygms3208.github.io/parts/transmission-assembly/#op50)

### シャシー2

[**ブレーキキャリパ**OP60気密・作動検査 検査油圧回路の気密コスモ計器・フクダ](https://ygms3208.github.io/parts/brake-caliper/#op60)[**ABS・ESC油圧ユニット**OP60ECU結合・機能検査 検査高圧回路の気密コスモ計器](https://ygms3208.github.io/parts/abs-esc-hydraulic-unit/#op60)

### 電動化ユニット6

[**電池モジュール・パック**OP50パックケース製作 検査ケースの気密コスモ計器](https://ygms3208.github.io/parts/battery-pack/#op50)[**モータ・e-Axleハウジング**OP40洗浄・リーク 検査水路の気密コスモ計器](https://ygms3208.github.io/parts/e-axle-housing/#op40)[**インバータ（組立）**OP20ケース加工 検査水路の気密コスモ計器](https://ygms3208.github.io/parts/inverter/#op20)[**インバータ（組立）**OP50EOL試験 検査防水・冷却水路コスモ計器](https://ygms3208.github.io/parts/inverter/#op50)[**バッテリケース（電池パック筐体）**OP80気密・耐圧試験 検査筐体と水路の気密コスモ計器・フクダ](https://ygms3208.github.io/parts/battery-case/#op80)[**e-Axle組立・試験**OP40油充填・リーク 検査油・水路コスモ計器・フクダ](https://ygms3208.github.io/parts/e-axle-assembly/#op40)

### 電装・電子2

[**ECU（電子制御ユニット）**OP90筐体組付け・防水検査 検査防水・気密コスモ計器](https://ygms3208.github.io/parts/ecu/#op90)[**ヘッドランプ**OP70光軸・配光検査 検査防水気密コスモ計器](https://ygms3208.github.io/parts/headlamp/#op70)

### 熱マネジメント1

[**ラジエータ・熱交換器**OP60リークテスト 検査水没・エア差圧コスモ計器](https://ygms3208.github.io/parts/radiator-heat-exchanger/#op60)

### 舶用2ストローク低速主機3

[**シリンダフレーム（掃気室一体）**OP80気密・水圧試験 検査掃気室などの空気圧試験 |](https://ygms3208.github.io/parts/low-speed-engine-cylinder-frame/#op80)[**低速機関ピストン（クラウン・ピストン棒）**OP110組立・試験 検査冷却油路の油圧・気密試験 |](https://ygms3208.github.io/parts/low-speed-engine-piston/#op110)[**低速機関排気弁（油圧駆動）**OP100組立・作動試験 検査冷却水路・空気室の漏れコスモ計器](https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/#op100)

### 舶用4ストローク中速機関1

[**中速機関シリンダヘッド**OP110弁・動弁部品の組付けと気密確認 検査弁当たりの負圧（真空）試験 |](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-head/#op110)

### 大型過給機・燃料噴射・排ガス処理4

[**中速機関燃料噴射ポンプ（プランジャ・バレル）**OP90噴射量の調整試験 検査高圧部の漏れ |](https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/#op90)[**中速機関燃料弁（ノズル・電子制御噴射弁）**OP90噴射・流量試験 検査座の漏れ |](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/#op90)[**中速機関高圧燃料管・コモンレール**OP80耐圧試験 検査油圧による耐圧・漏れ試験 |](https://ygms3208.github.io/parts/medium-speed-high-pressure-fuel-line/#op80)[**舶用排ガススクラバ（SOx洗浄塔）**OP60水張り・漏れ試験 検査水張り・気密試験 |](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/#op60)

### 舶用推進系2

[**可変ピッチプロペラ（ハブ・翼・油圧機構）**OP80圧力・作動試験 検査ハブ内の油圧試験 |](https://ygms3208.github.io/parts/controllable-pitch-propeller/#op80)[**船尾管軸受・シール**OP70シール組立・圧力試験 検査シール組立品の圧力試験 |](https://ygms3208.github.io/parts/stern-tube-bearing-seal/#op70)

### データセンター向け発電機セット7

[**発電機セット用高速ディーゼル機関（組立・試運転）**OP80漏れ試験 検査系統ごとの加圧保持試験コスモ計器・フクダ](https://ygms3208.github.io/parts/genset-high-speed-diesel-engine/#op80)[**発電機セット共通台床（ベースフレーム）**OP80タンク内蔵形の漏れ試験 検査加圧保持と発泡液での漏れ探し |](https://ygms3208.github.io/parts/genset-base-frame/#op80)[**発電機セット用大型ラジエータ**OP80漏れ試験 検査水没発泡・圧力降下（大型治具） |](https://ygms3208.github.io/parts/genset-radiator/#op80)[**発電機セット燃料デイタンク（小出槽）**OP40漏れ試験 検査空気圧での加圧と発泡液による漏れ探し |](https://ygms3208.github.io/parts/genset-fuel-day-tank/#op40)[**発電機セット排気系（サイレンサ・伸縮継手）**OP60溶接部検査・漏れ試験 検査加圧発泡試験 |](https://ygms3208.github.io/parts/genset-exhaust-silencer/#op60)[**発電機セット排気系（サイレンサ・伸縮継手）**OP80伸縮継手の組立・試験 検査加圧保持・発泡試験 |](https://ygms3208.github.io/parts/genset-exhaust-silencer/#op80)[**発電機セット組立（芯出し・連結）**OP60冷却・燃料・排気の配管 検査配管の加圧試験 |](https://ygms3208.github.io/parts/genset-assembly-alignment/#op60)

### データセンター向け電気・制御系2

[**データセンター用主燃料タンク・移送ポンプユニット**OP60水圧・気密試験 検査気密試験（空気圧と発泡液） |](https://ygms3208.github.io/parts/data-center-main-fuel-tank/#op60)[**データセンター用主燃料タンク・移送ポンプユニット**OP100配管の加圧試験 検査加圧保持試験 |](https://ygms3208.github.io/parts/data-center-main-fuel-tank/#op100)

### ガスタービン・ガスエンジン発電4

[**ガスエンジン 副室・ガス供給弁**OP40副室の検査 検査逆止弁座・シール面の漏れ |](https://ygms3208.github.io/parts/gas-engine-prechamber-gas-valve/#op40)[**ガスエンジン 副室・ガス供給弁**OP80ガス供給弁の組立・作動試験 検査弁座の漏れ |](https://ygms3208.github.io/parts/gas-engine-prechamber-gas-valve/#op80)[**ガスエンジン発電設備 組立・試験**OP20副室・ガス供給弁の取付け 検査気筒ごとのガス配管の漏れ |](https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/#op20)[**ガスエンジン発電設備 組立・試験**OP50ガストレインの組立 検査ガス配管の気密試験 |](https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/#op50)

### 油圧・旋回・走行1

[**走行減速機（遊星歯車式）**OP70組立・試験 検査漏れ試験コスモ計器・フクダ](https://ygms3208.github.io/parts/final-drive/#op70)

---
出典：製造工程図鑑「リークテスタ」https://ygms3208.github.io/equipment/leak-tester/（更新 2026-12-01、CC BY-NC 4.0）
