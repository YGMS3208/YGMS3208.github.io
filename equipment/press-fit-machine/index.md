---
title: "圧入機とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/press-fit-machine/
description: "部品を穴に押し込んではめ合わせる装置。荷重と変位を監視して良否を判定する。圧入機の仕組みと使われる部品・工程を図で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
組立・搬送

# 圧入機

部品を穴に押し込んではめ合わせる装置。荷重と変位を監視して良否を判定する。

- 工程で使用：22
- 部品：21
- 系統：12

（図：圧入機の原理図（模式図））

## 圧入機のしくみと使われ方

軸・軸受・ブッシュなどを、少し小さい穴へ押し込んで固定する（しまりばめ）装置である。サーボモータでボールねじを動かす[サーボプレス](https://ygms3208.github.io/equipment/servo-press/)が主流で、荷重センサ（ロードセル）と変位センサで圧入中の荷重と位置を連続して記録し、荷重－変位の波形が決めた判定範囲に収まるかで良否を判定する。位置決め治具や芯合わせ機構も備える。

図鑑では、[シリンダーヘッド](https://ygms3208.github.io/parts/cylinder-head/)のバルブ[シート](https://ygms3208.github.io/parts/seat/)・ガイド圧入（液体窒素で冷やす冷やしばめも併用）、[トランスミッション組立・試験](https://ygms3208.github.io/parts/transmission-assembly/)のギヤトレイン・シャフトサブ組立、[ロアアーム（鋼板プレス）](https://ygms3208.github.io/parts/stamped-lower-control-arm/)のブッシュ圧入に使う。[駆動モータ ロータ](https://ygms3208.github.io/parts/traction-motor-rotor/)のコア圧入、[モータシャフト（中空）・レゾルバ](https://ygms3208.github.io/parts/motor-shaft-resolver/)の圧入、[ECU（電子制御ユニット）](https://ygms3208.github.io/parts/ecu/)のプレスフィットコネクタにも用いる。

荷重が低すぎればはめあいのゆるみ、高すぎればかじり（金属どうしのむしれ）や変形が疑われ、波形の形から傾きや異物の噛み込みもわかる。全数の波形を保存し、製品ごとの履歴をたどるトレーサビリティに使うのが一般的である。はめあいや材質によっては、加熱して穴を広げる焼きばめなどと使い分ける。

## パワートレイン別の必要量

使用する工程の数に、部品の搭載数量を掛けた目安です。

ガソリン車12

ディーゼル車12

ハイブリッド車16 (+4)

軽自動車11 (−1)

電気自動車7 (−5)

## 使われている部品と工程

### エンジン3

[**シリンダーヘッド**OP70バルブシート・ガイド圧入 設備サーボ圧入（荷重・変位監視）、液体窒素による冷やしばめ |](https://ygms3208.github.io/parts/cylinder-head/#op70)[**カムシャフト**OP30カム組付け（拡管・圧入） 設備位相決め圧入・拡管機 |](https://ygms3208.github.io/parts/camshaft/#op30)[**燃料噴射インジェクタ（直噴）**OP50駆動部組付け・溶接 設備精密圧入 |](https://ygms3208.github.io/parts/fuel-injector/#op50)

### 駆動系1

[**トランスミッション組立・試験**OP10ギヤトレイン・シャフトサブ組立 設備サーボ圧入（荷重・変位監視） |](https://ygms3208.github.io/parts/transmission-assembly/#op10)

### シャシー2

[**ロアアーム（鋼板プレス）**OP40ブッシュ圧入・ボールジョイント組付け 設備ブッシュ圧入（荷重監視） |](https://ygms3208.github.io/parts/stamped-lower-control-arm/#op40)[**ABS・ESC油圧ユニット**OP50弁・ポンプ組付け 設備精密圧入 |](https://ygms3208.github.io/parts/abs-esc-hydraulic-unit/#op50)

### 電動化ユニット3

[**駆動モータ ロータ**OP30シャフト加工・圧入 設備コア圧入 |](https://ygms3208.github.io/parts/traction-motor-rotor/#op30)[**モータシャフト（中空）・レゾルバ**OP60ロータコア・レゾルバ圧入 設備サーボ圧入（荷重・変位の波形判定） |](https://ygms3208.github.io/parts/motor-shaft-resolver/#op60)[**e-Axle組立・試験**OP10減速機サブ組立 設備軸受・ギヤ圧入 |](https://ygms3208.github.io/parts/e-axle-assembly/#op10)

### 電装・電子1

[**ECU（電子制御ユニット）**OP60挿入部品・プレスフィット 設備プレスフィットコネクタ |](https://ygms3208.github.io/parts/ecu/#op60)

### 舶用4ストローク中速機関3

[**中速機関シリンダヘッド**OP90弁座リング・弁ガイドの組付け 設備弁ガイドの圧入 |](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-head/#op90)[**中速機関コンロッド（斜め割り・マリン形）**OP70大端・小端穴の仕上げ 設備小端ブッシュの冷やしばめ・圧入 |](https://ygms3208.github.io/parts/medium-speed-engine-connecting-rod/#op70)[**中速機関シリンダライナ**OP100アンチポリッシングリングの組付け 設備リングのはめ込み |](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-liner/#op100)

### 大型過給機・燃料噴射・排ガス処理1

[**舶用過給機（ケーシング・組立・試験）**OP50軸受・ロータの組付け 設備軸受ブシュ・軸受部品の組付け（はめあいに応じて） |](https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/#op50)

### 舶用推進系3

[**船尾管軸受・シール**OP80軸受の組込み 設備油圧ジャッキでの軸受の挿入 |](https://ygms3208.github.io/parts/stern-tube-bearing-seal/#op80)[**軸系の据付け・アライメント**OP30船尾管・軸受の据付け 設備油圧ジャッキでの挿入 |](https://ygms3208.github.io/parts/shafting-installation-alignment/#op30)[**軸系の据付け・アライメント**OP50プロペラの嵌合（油圧押込み） 設備油圧ナットと高圧油の注入、押込み量と荷重の記録 |](https://ygms3208.github.io/parts/shafting-installation-alignment/#op50)

### 同期発電機1

[**同期発電機 ブラシレス励磁機・AVR**OP70軸への組付け 設備電機子・ハブの圧入 |](https://ygms3208.github.io/parts/generator-brushless-exciter-avr/#op70)

### 治具・金型・成形ロール1

[**高精度治具（加工・検査治具）**OP80組立・調整 設備ピン・ブッシュの圧入—](https://ygms3208.github.io/parts/precision-jig/#op80)

### 作業機・足回り1

[**履帯リンク（クローラ）**OP50ピン・ブシュの圧入 設備ピン・ブシュの圧入（荷重監視）—](https://ygms3208.github.io/parts/track-link/#op50)

### 台車・輪軸2

[**鉄道車軸・輪軸**OP70輪軸の組立（圧入） 設備車輪の圧入（力と変位の記録）—](https://ygms3208.github.io/parts/railway-axle/#op70)[**駆動歯車装置（大歯車・小歯車）**OP60圧入・歯当たり確認 設備大歯車の圧入（荷重の曲線を記録）—](https://ygms3208.github.io/parts/railway-drive-gear/#op60)

---
出典：製造工程図鑑「圧入機」https://ygms3208.github.io/equipment/press-fit-machine/（更新 2026-12-01、CC BY-NC 4.0）
