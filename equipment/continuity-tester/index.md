---
title: "導通検査装置とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/continuity-tester/
description: "ハーネスや電装品の回路の導通・誤配線を確認する装置。導通検査装置の仕組みと使われる部品・工程を図で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
性能・機能試験

# 導通検査装置

ハーネスや電装品の回路の導通・誤配線を確認する装置。

- 工程で使用：11
- 部品：11
- 系統：6

（図：導通検査装置の原理図（模式図））

## 導通検査装置のしくみと使われ方

導通検査装置は、[ワイヤハーネス](https://ygms3208.github.io/parts/wire-harness/)や電装品、制御盤の配線について、決められた端子同士が正しくつながっているか（導通）、つながってはいけない回路が触れていないか（短絡・誤配線）を確かめる検査装置である。コネクタを差し込む検査治具（チェッカー盤）と、各端子に順番に小さな電流を流して接続を調べる検査器で構成し、数百の回路を数秒で判定できる。端子がコネクタに確実に固定されているかを見る端子ロック検出や、嵌合（はめ合い）の検査を同時に行う装置も多い。

この図鑑では、ワイヤハーネスの全回路導通・誤配線・端子ロック検出、[インストルメントパネル](https://ygms3208.github.io/parts/instrument-panel/)の電装回路、[エアバッグ](https://ygms3208.github.io/parts/airbag/)の点火回路の抵抗の検査に使われる。発電設備では、[発電機セット用高速ディーゼル機関（組立・試運転）](https://ygms3208.github.io/parts/genset-high-speed-diesel-engine/)の機関制御装置・センサの配線、[同期発電機 組立・試験](https://ygms3208.github.io/parts/generator-assembly-testing/)の端子箱まわりの配線、[データセンター用低圧配電盤（発電機盤・閉鎖形）](https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/)や[データセンター用発電機並列盤（同期・負荷分担）](https://ygms3208.github.io/parts/generator-paralleling-switchgear/)、[データセンター用大容量UPS（インバータ盤・蓄電池盤）](https://ygms3208.github.io/parts/data-center-ups/)の盤内配線の導通・誤配線の確認にも用いる。

量産のハーネス検査では、品番ごとに回路表（どの端子がどこにつながるか）を登録し、専用の検査治具を用意する。抵抗値を測る検査では、接触抵抗や配線の長さで値がばらつくため、判定値に余裕をとる。少量生産の制御盤では、人が1本ずつ確かめる方法から、配線データに基づいて全回路を自動で調べる検査器への置き換えが、検査時間の短縮と見落とし防止に効く。

## 使われている部品と工程

### 電装・電子1

[**ワイヤハーネス**OP50導通・嵌合検査 検査全回路導通・誤配線・端子ロック検出 |](https://ygms3208.github.io/parts/wire-harness/#op50)

### 内装・安全部品2

[**インストルメントパネル**OP70検査 検査電装回路 |](https://ygms3208.github.io/parts/instrument-panel/#op70)[**エアバッグ**OP70検査 検査点火回路の抵抗 |](https://ygms3208.github.io/parts/airbag/#op70)

### データセンター向け発電機セット2

[**発電機セット用高速ディーゼル機関（組立・試運転）**OP70機関制御装置・センサ・配線 検査配線の導通・誤配線 |](https://ygms3208.github.io/parts/genset-high-speed-diesel-engine/#op70)[**発電機セット組立（芯出し・連結）**OP70電気配線・制御盤取付け 検査配線の導通・誤配線 |](https://ygms3208.github.io/parts/genset-assembly-alignment/#op70)

### 同期発電機1

[**同期発電機 組立・試験**OP40端子箱・付属品の取付け 検査配線の導通・誤配線 |](https://ygms3208.github.io/parts/generator-assembly-testing/#op40)

### データセンター向け電気・制御系4

[**データセンター用低圧配電盤（発電機盤・閉鎖形）**OP100配線チェック・シーケンス試験 検査配線の導通・誤配線 |](https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/#op100)[**データセンター用高圧配電盤（メタルクラッド形）**OP80制御配線 検査配線の導通・誤配線 |](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/#op80)[**データセンター用発電機並列盤（同期・負荷分担）**OP40配線チェック 検査配線の導通・誤配線 |](https://ygms3208.github.io/parts/generator-paralleling-switchgear/#op40)[**データセンター用大容量UPS（インバータ盤・蓄電池盤）**OP60盤内組立・配線 検査配線の導通・誤配線 |](https://ygms3208.github.io/parts/data-center-ups/#op60)

### ガスタービン・ガスエンジン発電1

[**ガスエンジン発電設備 組立・試験**OP30点火系の組付け 検査点火回路の配線確認 |](https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/#op30)

---
出典：製造工程図鑑「導通検査装置」https://ygms3208.github.io/equipment/continuity-tester/（更新 2026-10-19、CC BY-NC 4.0）
