---
title: "歯車測定機とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/gear-measuring-machine/
description: "歯形・歯すじ・ピッチ誤差、歯面の形状を測る専用測定機。歯車測定機の仕組みと使われる部品・工程を図で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
寸法・形状測定

# 歯車測定機

歯形・歯すじ・ピッチ誤差、歯面の形状を測る専用測定機。

- 工程で使用：25
- 部品：14
- 系統：8

（図：歯車測定機の原理図（模式図））

## 歯車測定機のしくみと使われ方

歯車を回転テーブルに載せ、テーブルの回転と触針の直線運動を組み合わせて歯面をなぞり、理論上の歯面との差を測る専用測定機である。主な項目は、歯形誤差（歯先から歯元方向の形）、歯すじ誤差（歯幅方向の形）、ピッチ誤差（歯の間隔のばらつき）と歯溝の振れである。歯面全体の形を面で表す歯面トポグラフィ測定もできる。

図鑑では、[変速機ギヤ](https://ygms3208.github.io/parts/transmission-gear/)のホブ切り後の抜取検査と、歯面仕上げ（歯車研削・ギヤホーニング）後の測定に使う。[ディファレンシャルギヤ（ハイポイド）](https://ygms3208.github.io/parts/hypoid-gear/)では歯面トポグラフィを、[動力分割機構（遊星歯車）](https://ygms3208.github.io/parts/power-split-device/)ではリングギヤの内歯を、[モータシャフト（中空）・レゾルバ](https://ygms3208.github.io/parts/motor-shaft-resolver/)ではスプラインの歯すじを測る。[e-Axle減速機ギヤ](https://ygms3208.github.io/parts/e-axle-reduction-gear/)では歯面研削後にうねり解析も行う。

結果は歯切り盤や[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)の補正に使い、歯すじ中央をわずかにふくらませるクラウニングなどの修整が狙いどおりかも確認する。1個に時間がかかるため量産では抜取が中心で、全数判定は[歯車かみあい試験機](https://ygms3208.github.io/equipment/gear-rolling-tester/)と使い分ける。EVはエンジン音がなくギヤ音が目立ちやすいため、歯面の周期的な微小凹凸（うねり）の解析が重視される。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[Gleason](https://ygms3208.github.io/search/?q=Gleason)[Klingelnberg](https://ygms3208.github.io/search/?q=Klingelnberg)[大阪精密機械](https://ygms3208.github.io/search/?q=%E5%A4%A7%E9%98%AA%E7%B2%BE%E5%AF%86%E6%A9%9F%E6%A2%B0)

## 使われている部品と工程

### 駆動系4

[**変速機ギヤ**OP40歯切り（ホブ切り） 検査抜取（歯形・歯すじ・ピッチ）大阪精密機械・Klingelnberg・Gleason](https://ygms3208.github.io/parts/transmission-gear/#op40)[**変速機ギヤ**OP110歯面仕上げ（歯車研削・ギヤホーニング） 検査歯形・歯すじ・ピッチ・歯面トポグラフィ大阪精密機械・Klingelnberg・Gleason](https://ygms3208.github.io/parts/transmission-gear/#op110)[**ディファレンシャルギヤ（ハイポイド）**OP30歯切り（ハイポイド） 検査歯面トポグラフィKlingelnberg・Gleason](https://ygms3208.github.io/parts/hypoid-gear/#op30)[**ディファレンシャルギヤ（ハイポイド）**OP60かみあい試験・ペアリング 検査歯面トポグラフィKlingelnberg・Gleason・大阪精密機械](https://ygms3208.github.io/parts/hypoid-gear/#op60)

### 電動化ユニット4

[**モータシャフト（中空）・レゾルバ**OP30スプライン転造 検査オーバーピン寸法・歯すじ大阪精密機械](https://ygms3208.github.io/parts/motor-shaft-resolver/#op30)[**動力分割機構（遊星歯車）**OP30リングギヤ内歯の歯切り 検査内歯の歯形・歯すじ大阪精密機械・Klingelnberg](https://ygms3208.github.io/parts/power-split-device/#op30)[**動力分割機構（遊星歯車）**OP60歯面仕上げ 検査歯形・歯すじ誤差大阪精密機械](https://ygms3208.github.io/parts/power-split-device/#op60)[**e-Axle減速機ギヤ**OP60歯面研削 検査歯面トポグラフィ・うねり解析大阪精密機械・Klingelnberg](https://ygms3208.github.io/parts/e-axle-reduction-gear/#op60)

### 舶用推進系2

[**舶用減速機歯車**OP70歯面研削 検査大型歯車の歯形・歯すじ・ピッチ（機上測定も）Klingelnberg](https://ygms3208.github.io/parts/marine-reduction-gear/#op70)[**舶用減速機歯車**OP90バランス修正・最終検査 検査最終の歯形・ピッチの記録Klingelnberg](https://ygms3208.github.io/parts/marine-reduction-gear/#op90)

### 歯車7

[**量産歯車（はすば歯車）**OP40歯切り（ホブ切り） 検査歯形・歯すじ・ピッチの抜取り測定Gleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/gear-mass-production/#op40)[**量産歯車（はすば歯車）**OP60シェービング 検査歯形・歯すじGleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/gear-mass-production/#op60)[**量産歯車（はすば歯車）**OP100歯面研削（または歯面ホーニング） 検査歯形・歯すじ・ピッチ・歯面のうねりGleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/gear-mass-production/#op100)[**量産歯車（はすば歯車）**OP110洗浄・最終検査 検査定期の精密測定Gleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/gear-mass-production/#op110)[**大型歯車（一品生産）**OP50歯切り 検査機上計測による歯形・ピッチGleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/gear-large-one-off/#op50)[**大型歯車（一品生産）**OP80歯面研削（成形研削） 検査歯形・歯すじ・ピッチ・累積ピッチGleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/gear-large-one-off/#op80)[**大型歯車（一品生産）**OP100歯当たり確認・最終検査 検査最終の精密測定Gleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/gear-large-one-off/#op100)

### 航空エンジン部品1

[**エンジンシャフト（低圧タービン軸）**OP40スプライン・フランジの加工 検査スプラインの歯形・ピッチGleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/engine-shaft/#op40)

### 油圧・旋回・走行3

[**旋回ベアリング（旋回輪）**OP40歯切り 検査歯形・ピッチGleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/slewing-bearing/#op40)[**走行減速機（遊星歯車式）**OP40歯切り 検査歯形・歯すじGleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/final-drive/#op40)[**走行減速機（遊星歯車式）**OP60歯車研削 検査歯形・歯すじ・ピッチGleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/final-drive/#op60)

### 台車・輪軸2

[**駆動歯車装置（大歯車・小歯車）**OP30歯切り 検査歯形・歯すじ（研削代）Gleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/railway-drive-gear/#op30)[**駆動歯車装置（大歯車・小歯車）**OP50内径・歯の研削 検査歯形・歯すじ・ピッチGleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/railway-drive-gear/#op50)

### 産業用ロボットの部品2

[**精密減速機（RV形）**OP40歯形・穴の研削 検査歯形の測定Gleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/rv-reducer/#op40)[**波動歯車装置（フレクスプライン）**OP30歯切り 検査歯形・ピッチGleason・Klingelnberg・大阪精密機械](https://ygms3208.github.io/parts/flexspline/#op30)

---
出典：製造工程図鑑「歯車測定機」https://ygms3208.github.io/equipment/gear-measuring-machine/（更新 2026-12-01、CC BY-NC 4.0）
