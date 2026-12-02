---
title: "絶縁・耐圧試験器とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/insulation-hipot-tester/
description: "高電圧をかけて絶縁抵抗や耐電圧を確認する装置。絶縁・耐圧試験器の仕組みと使われる部品・工程を図で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
性能・機能試験

# 絶縁・耐圧試験器

高電圧をかけて絶縁抵抗や耐電圧を確認する装置。

- 工程で使用：22
- 部品：18
- 系統：5

（図：絶縁・耐圧試験器の原理図（模式図））

## 絶縁・耐圧試験器のしくみと使われ方

絶縁・耐圧試験器は、電気製品の導体と外装などの間に高い電圧をかけ、絶縁が十分かを確かめる試験装置である。絶縁抵抗試験は直流電圧をかけて漏れ電流から抵抗値（MΩ級）を求め、耐電圧試験（耐圧試験、Hi-pot試験）は使用電圧より高い電圧を一定時間かけて絶縁破壊が起きないことを確かめる。モータや発電機の巻線では、短いパルス電圧で巻線同士の短絡（レヤーショート）を見るインパルス試験や、絶縁内部の小さな放電を測る部分放電試験も組み合わせる。

この図鑑では、[リチウムイオン電池セル（角形）](https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/)の正負極間の絶縁、[電池モジュール・パック](https://ygms3208.github.io/parts/battery-pack/)と[インバータ（組立）](https://ygms3208.github.io/parts/inverter/)のEOL試験、[駆動モータ ステータ](https://ygms3208.github.io/parts/traction-motor-stator/)の絶縁抵抗・耐電圧・部分放電・インパルス試験、[パワーモジュール（SiC・IGBT）](https://ygms3208.github.io/parts/power-module/)の絶縁耐圧に使われる。発電設備では、[同期発電機 固定子巻線・真空加圧含浸](https://ygms3208.github.io/parts/generator-stator-winding-vpi/)の含浸前後の試験（成極指数・tanδを含む）、[同期発電機 高圧形巻コイル](https://ygms3208.github.io/parts/generator-form-wound-coil/)のターン間試験、[データセンター用高圧配電盤（メタルクラッド形）](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/)の数十kV級の耐電圧・部分放電試験にも用いる。

試験電圧と時間は製品規格で決まり、試験器はその電圧を出せる容量と、漏れ電流の判定値を設定できる分解能で選ぶ。発電機巻線のように静電容量の大きい被試験品では、交流でかけると充電電流が大きくなるため、容量の大きい電源や直流試験を使い分ける。高電圧を扱うため、試験エリアの囲い、インターロック、試験後の放電（残留電荷の除去）を確実にすることが安全上の要点である。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[OMICRON](https://ygms3208.github.io/search/?q=OMICRON)[ムサシインテック](https://ygms3208.github.io/search/?q=%E3%83%A0%E3%82%B5%E3%82%B7%E3%82%A4%E3%83%B3%E3%83%86%E3%83%83%E3%82%AF)[菊水電子工業](https://ygms3208.github.io/search/?q=%E8%8F%8A%E6%B0%B4%E9%9B%BB%E5%AD%90%E5%B7%A5%E6%A5%AD)[電子制御国際](https://ygms3208.github.io/search/?q=%E9%9B%BB%E5%AD%90%E5%88%B6%E5%BE%A1%E5%9B%BD%E9%9A%9B)[日置電機](https://ygms3208.github.io/search/?q=%E6%97%A5%E7%BD%AE%E9%9B%BB%E6%A9%9F)

## 使われている部品と工程

### 電動化ユニット5

[**リチウムイオン電池セル（角形）**OP60巻回・積層 検査正負極間の絶縁（Hi-pot）菊水電子工業・日置電機](https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/#op60)[**電池モジュール・パック**OP80気密・EOL試験 検査絶縁抵抗・耐電圧菊水電子工業・日置電機](https://ygms3208.github.io/parts/battery-pack/#op80)[**駆動モータ ステータ**OP70電気検査 検査絶縁抵抗・耐電圧・部分放電・インパルス（レヤーショート）日置電機・電子制御国際](https://ygms3208.github.io/parts/traction-motor-stator/#op70)[**パワーモジュール（SiC・IGBT）**OP60電気特性試験 検査絶縁耐圧菊水電子工業](https://ygms3208.github.io/parts/power-module/#op60)[**インバータ（組立）**OP50EOL試験 検査絶縁・耐電圧菊水電子工業・日置電機](https://ygms3208.github.io/parts/inverter/#op50)

### データセンター向け発電機セット1

[**発電機セット組立（芯出し・連結）**OP70電気配線・制御盤取付け 検査主回路・制御回路の絶縁抵抗日置電機](https://ygms3208.github.io/parts/genset-assembly-alignment/#op70)

### 同期発電機5

[**同期発電機 高圧形巻コイル**OP40ターン間試験 検査サージ（インパルス）によるターン間試験 |](https://ygms3208.github.io/parts/generator-form-wound-coil/#op40)[**同期発電機 固定子巻線・真空加圧含浸**OP60含浸前の電気試験 検査巻線抵抗・絶縁抵抗・耐電圧・サージ比較試験日置電機](https://ygms3208.github.io/parts/generator-stator-winding-vpi/#op60)[**同期発電機 固定子巻線・真空加圧含浸**OP90含浸後の電気試験 検査絶縁抵抗・成極指数（PI）・耐電圧・tanδ・部分放電 |](https://ygms3208.github.io/parts/generator-stator-winding-vpi/#op90)[**同期発電機 突極形回転子**OP70電気試験 検査絶縁抵抗・耐電圧、極ごとの交流電圧降下の比較 |](https://ygms3208.github.io/parts/generator-salient-pole-rotor/#op70)[**同期発電機 組立・試験**OP70絶縁試験 検査絶縁抵抗・耐電圧日置電機](https://ygms3208.github.io/parts/generator-assembly-testing/#op70)

### データセンター向け電気・制御系10

[**データセンター用低圧配電盤（発電機盤・閉鎖形）**OP110耐電圧・絶縁抵抗試験 検査商用周波耐電圧・絶縁抵抗菊水電子工業・日置電機](https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/#op110)[**データセンター用高圧配電盤（メタルクラッド形）**OP50注形絶縁物の製作・組込み 検査注形品の部分放電測定（内部の空隙を見つける）OMICRON](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/#op50)[**データセンター用高圧配電盤（メタルクラッド形）**OP100耐電圧・部分放電試験 検査数十kV級の商用周波耐電圧試験装置ムサシインテック](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/#op100)[**データセンター用高圧配電盤（メタルクラッド形）**OP100耐電圧・部分放電試験 検査部分放電測定OMICRON](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/#op100)[**データセンター用真空遮断器（VCB）**OP80電圧コンディショニング 検査高電圧の印加と放電回数の監視 |](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op80)[**データセンター用真空遮断器（VCB）**OP130耐電圧・主回路抵抗試験 検査商用周波耐電圧ムサシインテック](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op130)[**データセンター用気中遮断器（ACB）**OP80耐電圧・主回路抵抗試験 検査商用周波耐電圧・絶縁抵抗菊水電子工業・日置電機](https://ygms3208.github.io/parts/air-circuit-breaker/#op80)[**データセンター用自動切替開閉器（ATS）**OP80耐電圧・主回路抵抗試験 検査商用周波耐電圧・絶縁抵抗菊水電子工業・日置電機](https://ygms3208.github.io/parts/automatic-transfer-switch/#op80)[**データセンター用発電機並列盤（同期・負荷分担）**OP100耐電圧・絶縁抵抗試験 検査絶縁抵抗・耐電圧菊水電子工業・日置電機](https://ygms3208.github.io/parts/generator-paralleling-switchgear/#op100)[**データセンター用大容量UPS（インバータ盤・蓄電池盤）**OP70耐電圧・絶縁抵抗試験 検査絶縁抵抗・耐電圧菊水電子工業・日置電機](https://ygms3208.github.io/parts/data-center-ups/#op70)

### 半導体製造装置の部品1

[**静電チャック**OP60洗浄・特性の試験 検査絶縁・耐電圧OMICRON・ムサシインテック・菊水電子工業・電子制御国際・日置電機](https://ygms3208.github.io/parts/electrostatic-chuck/#op60)

---
出典：製造工程図鑑「絶縁・耐圧試験器」https://ygms3208.github.io/equipment/insulation-hipot-tester/（更新 2026-12-01、CC BY-NC 4.0）
