---
title: "負荷試験装置（ロードバンク）とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/load-bank/
description: "抵抗器などで電気の負荷をつくり、発電機に実際の負荷をかけて出力・電圧・周波数の変動を確かめる試験装置。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
性能・機能試験

# 負荷試験装置（ロードバンク）

抵抗器などで電気の負荷をつくり、発電機に実際の負荷をかけて出力・電圧・周波数の変動を確かめる試験装置。

- 工程で使用：11
- 部品：7
- 系統：5

（図：負荷試験装置（ロードバンク）の原理図（模式図））

## 負荷試験装置（ロードバンク）のしくみと使われ方

発電機の出力端子につないで電気の負荷をつくり、実際の設備をつながずに定格までの負荷運転を行う試験装置である。電力を熱に変える抵抗器（空気で冷やす乾式と、水に電極を入れる水抵抗器がある）で有効電力の負荷をつくり、リアクトル（コイル）を組み合わせて遅れ力率の負荷も再現する。負荷は段階的に切り替え、出力・電圧・周波数・電流を計測しながら運転する。トレーラに載せて現地へ運ぶ可搬式もある。

この図鑑では、[発電機セット工場負荷試験](https://ygms3208.github.io/parts/genset-factory-load-test/)の段階負荷運転、ステップ負荷・過渡応答試験、連続運転・温度上昇試験に使われ、抵抗とリアクトルで力率0.8前後を再現する。[同期発電機 組立・試験](https://ygms3208.github.io/parts/generator-assembly-testing/)の負荷・温度上昇試験、[中速機関組立・試運転](https://ygms3208.github.io/parts/medium-speed-engine-assembly-test/)の陸上試験、[データセンター用大容量UPS（インバータ盤・蓄電池盤）](https://ygms3208.github.io/parts/data-center-ups/)のヒートラン、[ガスエンジン発電設備 組立・試験](https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/)の負荷投入試験にも用いる。

データセンターの非常用発電機は、停電時に大きな負荷が一度にかかるため、負荷を瞬時に投入したときの電圧と周波数の落ち込み、回復までの時間を確かめるステップ負荷試験が重視される。装置選びでは容量だけでなく、投入・遮断の速さと計測の記録周期も確認する。抵抗器は大量の熱を出すため、排熱の向きと設置場所を考えておく。据付け後の現地試験や、定期点検での負荷運転にも使われる。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[Avtron](https://ygms3208.github.io/search/?q=Avtron)[辰巳菱機](https://ygms3208.github.io/search/?q=%E8%BE%B0%E5%B7%B3%E8%8F%B1%E6%A9%9F)

## 使われている部品と工程

### 舶用4ストローク中速機関1

[**中速機関組立・試運転**OP80試運転（陸上試験） 検査発電機をつないだ負荷運転（抵抗器・水抵抗器） |](https://ygms3208.github.io/parts/medium-speed-engine-assembly-test/#op80)

### データセンター向け発電機セット4

[**発電機セット工場負荷試験**OP10試験準備・計測接続 設備抵抗負荷＋リアクトル負荷で力率0.8前後も再現辰巳菱機・Avtron](https://ygms3208.github.io/parts/genset-factory-load-test/#op10)[**発電機セット工場負荷試験**OP40段階負荷運転 設備段階的な負荷の投入辰巳菱機・Avtron](https://ygms3208.github.io/parts/genset-factory-load-test/#op40)[**発電機セット工場負荷試験**OP50ステップ負荷・過渡応答試験 設備高速投入できる負荷ステップ辰巳菱機・Avtron](https://ygms3208.github.io/parts/genset-factory-load-test/#op50)[**発電機セット工場負荷試験**OP60連続運転・温度上昇試験 設備定格負荷の連続運転辰巳菱機・Avtron](https://ygms3208.github.io/parts/genset-factory-load-test/#op60)

### 同期発電機1

[**同期発電機 組立・試験**OP60負荷・温度上昇試験 検査抵抗・リアクトル負荷による定格運転 |](https://ygms3208.github.io/parts/generator-assembly-testing/#op60)

### データセンター向け電気・制御系3

[**データセンター用発電機並列盤（同期・負荷分担）**OP110発電機セットとの組合せ試験 設備並列運転時の実負荷辰巳菱機・Avtron](https://ygms3208.github.io/parts/generator-paralleling-switchgear/#op110)[**データセンター用大容量UPS（インバータ盤・蓄電池盤）**OP80総合特性試験 設備抵抗・リアクトル負荷、整流器を含む負荷辰巳菱機・Avtron](https://ygms3208.github.io/parts/data-center-ups/#op80)[**データセンター用大容量UPS（インバータ盤・蓄電池盤）**OP100ヒートラン（連続負荷運転） 設備定格負荷の連続運転辰巳菱機・Avtron](https://ygms3208.github.io/parts/data-center-ups/#op100)

### ガスタービン・ガスエンジン発電2

[**ガスタービン ロータ組立・試運転**OP90試運転 検査発電機の負荷 |](https://ygms3208.github.io/parts/gas-turbine-rotor-assembly-testing/#op90)[**ガスエンジン発電設備 組立・試験**OP70試運転・燃焼調整 検査段階負荷・負荷投入試験 |](https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/#op70)

---
出典：製造工程図鑑「負荷試験装置（ロードバンク）」https://ygms3208.github.io/equipment/load-bank/（更新 2026-10-19、CC BY-NC 4.0）
