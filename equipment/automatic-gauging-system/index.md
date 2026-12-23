---
title: "自動計測機（エア・電気マイクロ）とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/automatic-gauging-system/
description: "空気の流量や電気的な変位センサで径・厚さなどを全数自動測定する装置。加工ラインに組み込み、ランク分けや工程補正に使う。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
寸法・形状測定

# 自動計測機（エア・電気マイクロ）

空気の流量や電気的な変位センサで径・厚さなどを全数自動測定する装置。加工ラインに組み込み、ランク分けや工程補正に使う。

- 工程で使用：31
- 部品：26
- 系統：13

（図：自動計測機（エア・電気マイクロ）の原理図（模式図））

## 自動計測機（エア・電気マイクロ）のしくみと使われ方

加工後の部品の径・厚さ・振れなどを、測定ヘッドに組み込んだセンサで自動測定する装置である。エアマイクロは、ノズルから出る空気の流量や背圧が部品とのすき間で変わることを利用する。電気マイクロは、差動トランス（変位を電気信号に変えるセンサ）などの接触式検出器で変位を読む。寸法の分かったマスターとの差を測る比較測定が基本である。

図鑑では、[シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)のボア径・円筒度、[コネクティングロッド](https://ygms3208.github.io/parts/connecting-rod/)の穴径や中心間距離、[ピストン](https://ygms3208.github.io/parts/piston/)のピン穴、[バルブボディ（AT油圧制御）](https://ygms3208.github.io/parts/valve-body/)のスプール穴、[ブレーキディスクロータ](https://ygms3208.github.io/parts/brake-rotor/)の厚み差（DTV）と面振れを全数測定する。[トランスミッション組立・試験](https://ygms3208.github.io/parts/transmission-assembly/)のシム選択では、積層寸法を測って適切な厚さのシムを選ぶ。

加工機の直後に置くポストプロセス計測で全数を測り、結果を加工機へ送って工具摩耗による寸法変化を自動補正する。加工中に測るインプロセス計測もある。測った寸法でランク分けし、相手部品と組み合わせる選択はめあいにも使う。測れる寸法は測定ヘッドの構造で決まるため、形状全体の評価は[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)と使い分ける。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[Marposs](https://ygms3208.github.io/search/?q=Marposs)[東京精密](https://ygms3208.github.io/search/?q=%E6%9D%B1%E4%BA%AC%E7%B2%BE%E5%AF%86)

## 使われている部品と工程

### エンジン7

[**シリンダーブロック**OP80クランクジャーナル穴ラインボーリング 検査ジャーナル穴径・真円度東京精密・Marposs](https://ygms3208.github.io/parts/cylinder-block/#op80)[**シリンダーブロック**OP110ボアホーニング 検査ボア径・円筒度の全数ポストプロセス計測東京精密・Marposs](https://ygms3208.github.io/parts/cylinder-block/#op110)[**シリンダーヘッド**OP80シート・ガイド仕上げ 検査ガイド径・シート振れ東京精密・Marposs](https://ygms3208.github.io/parts/cylinder-head/#op80)[**コネクティングロッド**OP60ボルト締結・大端仕上げ 検査穴径・真円度・中心間距離・平行度・ねじれ東京精密・Marposs](https://ygms3208.github.io/parts/connecting-rod/#op60)[**ピストン**OP40ピン穴仕上げ 検査ピン穴径・真円度東京精密・Marposs](https://ygms3208.github.io/parts/piston/#op40)[**ピストン**OP80検査・重量選別 検査外径・ピン穴の全数測定東京精密・Marposs](https://ygms3208.github.io/parts/piston/#op80)[**吸排気バルブ**OP80検査 検査軸径・全長・シート振れ東京精密・Marposs](https://ygms3208.github.io/parts/engine-valve/#op80)

### 駆動系5

[**変速機ギヤ**OP30旋削（ブランク加工） 検査内径・端面振れ東京精密・Marposs](https://ygms3208.github.io/parts/transmission-gear/#op30)[**変速機シャフト**OP30スプライン転造 検査オーバーピン寸法東京精密](https://ygms3208.github.io/parts/transmission-shaft/#op30)[**バルブボディ（AT油圧制御）**OP30スプール穴加工 検査穴径・真円度・円筒度東京精密・Marposs](https://ygms3208.github.io/parts/valve-body/#op30)[**CVTスチールベルト**OP40リング積層 検査リング周長の全数測定 |](https://ygms3208.github.io/parts/cvt-steel-belt/#op40)[**トランスミッション組立・試験**OP30シム選択 検査積層寸法の自動測定東京精密](https://ygms3208.github.io/parts/transmission-assembly/#op30)

### シャシー5

[**ステアリングナックル**OP50最終検査 検査ハブ穴径東京精密](https://ygms3208.github.io/parts/steering-knuckle/#op50)[**ブレーキディスクロータ**OP30旋削 検査厚み差（DTV）・面振れ東京精密・Marposs](https://ygms3208.github.io/parts/brake-rotor/#op30)[**ブレーキディスクロータ**OP60防錆・最終検査 検査DTV・振れの全数測定東京精密](https://ygms3208.github.io/parts/brake-rotor/#op60)[**ブレーキキャリパ**OP20機械加工 検査シリンダ径・シール溝東京精密・Marposs](https://ygms3208.github.io/parts/brake-caliper/#op20)[**ブレーキパッド**OP70検査 検査厚み |](https://ygms3208.github.io/parts/brake-pad/#op70)

### 電動化ユニット1

[**モータシャフト（中空）・レゾルバ**OP20旋削 検査外径・段差東京精密・Marposs](https://ygms3208.github.io/parts/motor-shaft-resolver/#op20)

### 内装・安全部品1

[**インストルメントパネル**OP40エアバッグ開裂線加工 検査残厚の全数測定 |](https://ygms3208.github.io/parts/instrument-panel/#op40)

### タイヤ・ホイール1

[**アルミホイール**OP90最終検査 検査ラジアル・ラテラル振れ |](https://ygms3208.github.io/parts/aluminum-wheel/#op90)

### 締結・共通部品2

[**焼結部品**OP60検査 検査寸法 |](https://ygms3208.github.io/parts/sintered-parts/#op60)[**転がり軸受（深溝玉軸受）**OP70検査 検査寸法 |](https://ygms3208.github.io/parts/ball-bearing/#op70)

### 舶用4ストローク中速機関2

[**中速機関主軸受メタル**OP50内面の精密中ぐり 検査肉厚の多点測定 |](https://ygms3208.github.io/parts/medium-speed-engine-main-bearing/#op50)[**中速機関主軸受メタル**OP70最終検査 検査荷重をかけたクラッシュハイト・肉厚の測定 |](https://ygms3208.github.io/parts/medium-speed-engine-main-bearing/#op70)

### 大型過給機・燃料噴射・排ガス処理2

[**中速機関燃料噴射ポンプ（プランジャ・バレル）**OP40精密研削 検査外径・内径の測定東京精密・Marposs](https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/#op40)[**中速機関燃料噴射ポンプ（プランジャ・バレル）**OP60選択組合せ（ペアリング） 検査空気マイクロによる径の測定と組合せ選択東京精密・Marposs](https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/#op60)

### 歯車1

[**量産歯車（はすば歯車）**OP30旋削（ブランク加工） 検査内径・幅の自動計測Marposs・東京精密](https://ygms3208.github.io/parts/gear-mass-production/#op30)

### 機体構造・降着装置1

[**チタンファスナ（航空機用ボルト）**OP30軸径の研削・頭部の仕上げ 検査軸径の全数測定Marposs・東京精密](https://ygms3208.github.io/parts/titanium-fastener/#op30)

### 作業機・足回り1

[**履帯リンク（クローラ）**OP30穴あけ・座面の加工 検査穴径・ピッチMarposs・東京精密](https://ygms3208.github.io/parts/track-link/#op30)

### 産業用ロボットの部品2

[**精密減速機（RV形）**OP60選択組立 検査部品寸法の自動計測Marposs・東京精密](https://ygms3208.github.io/parts/rv-reducer/#op60)[**ロボットアーム（鋳物）**OP40軸受穴の仕上げ 検査穴径の計測Marposs・東京精密](https://ygms3208.github.io/parts/robot-arm/#op40)

---
出典：製造工程図鑑「自動計測機（エア・電気マイクロ）」https://ygms3208.github.io/equipment/automatic-gauging-system/（更新 2026-12-01、CC BY-NC 4.0）
