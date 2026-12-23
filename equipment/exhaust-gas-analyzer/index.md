---
title: "排出ガス分析計とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/exhaust-gas-analyzer/
description: "排出ガスの成分を測る。排出ガス分析計の仕組みと使われる部品・工程を図で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
性能・機能試験

# 排出ガス分析計

排出ガスの成分を測る。

- 工程で使用：11
- 部品：9
- 系統：6

（図：排出ガス分析計の原理図（模式図））

## 排出ガス分析計のしくみと使われ方

排出ガス分析計は、エンジンやガスタービンなどの排気に含まれる成分の濃度を測る計測器である。排ガス測定では、NOx（窒素酸化物）は化学発光法、CO・CO2は赤外線の吸収を使う非分散赤外線法（NDIR）、O2は磁気式やジルコニア式、炭化水素は水素炎イオン化法（FID）など、成分ごとに原理の違う分析計を組み合わせる。排気を導く採取配管、水分を除く除湿器、校正用の標準ガスを含めた測定システムとして使われる。

この図鑑では、[完成検査・出荷](https://ygms3208.github.io/parts/final-inspection/)のドラムテスタでエンジン車の排出ガスを確かめる工程に使われる。舶用エンジンや発電設備では、[低速主機の組立・陸上運転](https://ygms3208.github.io/parts/low-speed-engine-assembly-shop-test/)と[中速機関組立・試運転](https://ygms3208.github.io/parts/medium-speed-engine-assembly-test/)のNOx排出量の計測（国際規制への適合確認と認証）、[舶用SCR脱硝装置（反応器・触媒）](https://ygms3208.github.io/parts/marine-scr-denox-system/)の入口・出口のNOxとアンモニアのすり抜け、[舶用排ガススクラバ（SOx洗浄塔）](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/)のSO2/CO2比の連続計測、[発電機セット工場負荷試験](https://ygms3208.github.io/parts/genset-factory-load-test/)の排出ガス測定、[ガスエンジン発電設備 組立・試験](https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/)の燃焼調整にも用いる。

測定値の信頼性は、校正と採取系の管理で決まる。測定前に標準ガスでゼロ点と感度を合わせ、配管の漏れを防ぐとともに、排気中の水分が結露して成分が溶け失われないよう、採取配管を加熱することもある。舶用エンジンの認証計測では、測定機器と手順が国際的な規則で細かく定められており、計測器の仕様だけでなく校正記録の整備も求められる。ガスエンジンでは燃焼の調整でNOxと効率の兼ね合いを見るため、試運転中の連続測定が欠かせない。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[堀場製作所](https://ygms3208.github.io/search/?q=%E5%A0%80%E5%A0%B4%E8%A3%BD%E4%BD%9C%E6%89%80)

## 使われている部品と工程

### 完成車工場1

[**完成検査・出荷**OP40ドラムテスタ（速度・制動） 検査エンジン車の排出ガス測定堀場製作所](https://ygms3208.github.io/parts/final-inspection/#op40)

### 舶用2ストローク低速主機1

[**低速主機の組立・陸上運転**OP90陸上運転（工場試運転） 検査NOx排出量の計測（国際規制への適合確認） |](https://ygms3208.github.io/parts/low-speed-engine-assembly-shop-test/#op90)

### 舶用4ストローク中速機関2

[**中速機関組立・試運転**OP80試運転（陸上試験） 検査NOx・CO・CO2・O2の計測堀場製作所](https://ygms3208.github.io/parts/medium-speed-engine-assembly-test/#op80)[**中速機関組立・試運転**OP90立会試験・排ガス認証 検査NOx排出量の認証計測堀場製作所](https://ygms3208.github.io/parts/medium-speed-engine-assembly-test/#op90)

### 大型過給機・燃料噴射・排ガス処理3

[**舶用SCR脱硝装置（反応器・触媒）**OP80作動試験・NOx計測 検査入口・出口のNOx、アンモニアのすり抜け堀場製作所](https://ygms3208.github.io/parts/marine-scr-denox-system/#op80)[**舶用排ガススクラバ（SOx洗浄塔）**OP70付帯機器・計測器の組付け 検査SO2/CO2比の連続計測堀場製作所](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/#op70)[**舶用排ガススクラバ（SOx洗浄塔）**OP80作動試験・性能確認 検査SO2/CO2比の計測堀場製作所](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/#op80)

### データセンター向け発電機セット2

[**発電機セット用高速ディーゼル機関（組立・試運転）**OP110性能・調速試験 検査NOx・スモークの計測堀場製作所](https://ygms3208.github.io/parts/genset-high-speed-diesel-engine/#op110)[**発電機セット工場負荷試験**OP80排出ガス測定 検査排気中の成分濃度堀場製作所](https://ygms3208.github.io/parts/genset-factory-load-test/#op80)

### ガスタービン・ガスエンジン発電2

[**ガスタービン ロータ組立・試運転**OP90試運転 検査NOx・CO |](https://ygms3208.github.io/parts/gas-turbine-rotor-assembly-testing/#op90)[**ガスエンジン発電設備 組立・試験**OP70試運転・燃焼調整 検査NOx・CO・O2 |](https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/#op70)

---
出典：製造工程図鑑「排出ガス分析計」https://ygms3208.github.io/equipment/exhaust-gas-analyzer/（更新 2026-10-19、CC BY-NC 4.0）
