---
title: "アーク溶接ロボットとは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/arc-welding-robot/
description: "アーク放電で溶接ワイヤと母材を溶かして線状に溶接するロボット。サスペンションアームやサブフレームなど厚板部品に使う。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
溶接・接合

# アーク溶接ロボット

アーク放電で溶接ワイヤと母材を溶かして線状に溶接するロボット。サスペンションアームやサブフレームなど厚板部品に使う。

- 工程で使用：24
- 部品：22
- 系統：14

（図：アーク溶接ロボットの原理図（模式図））

## アーク溶接ロボットのしくみと使われ方

アーク溶接ロボットは、溶接トーチを持った多関節ロボットが、電極と母材の間に起こしたアーク放電の熱で金属を溶かしながら、決められた経路に沿って線状に溶接する設備である。ワイヤを送りながら溶かして足すMAG・MIG溶接が中心で、工作物を回したり傾けたりするポジショナ（回転傾斜装置）と組み合わせて、溶接しやすい下向きの姿勢をつくる。スポット溶接と違い、連続した継手が得られる。

この図鑑では、[ロアアーム（鋼板プレス）](https://ygms3208.github.io/parts/stamped-lower-control-arm/)と[サスペンションメンバ（サブフレーム）](https://ygms3208.github.io/parts/subframe/)の多ロボット溶接セル、[ショックアブソーバ](https://ygms3208.github.io/parts/shock-absorber/)のシェルの周溶接、[トルクコンバータ](https://ygms3208.github.io/parts/torque-converter/)の外周全周溶接、[排気系・触媒コンバータ](https://ygms3208.github.io/parts/catalytic-converter/)のステンレス管のMIG溶接、[バッテリケース（電池パック筐体）](https://ygms3208.github.io/parts/battery-case/)のアルミMIG溶接に使われる。舶用エンジンや発電設備では、[主機台板（溶接構造）](https://ygms3208.github.io/parts/low-speed-engine-bedplate/)や[架構（フレームボックス）](https://ygms3208.github.io/parts/low-speed-engine-frame-box/)の多層盛り溶接、[発電機セット共通台床（ベースフレーム）](https://ygms3208.github.io/parts/genset-base-frame/)、[発電機セット排気系（サイレンサ・伸縮継手）](https://ygms3208.github.io/parts/genset-exhaust-silencer/)の周継手、[同期発電機 固定子フレーム](https://ygms3208.github.io/parts/generator-stator-frame/)の厚板溶接など、ポジショナを併用した大物溶接にも用いる。

品質を左右するのは、部品のばらつきへの追従である。プレス品や切断品は継手の位置がずれるため、溶接前にワイヤを当てて位置を探るタッチセンシングや、アーク電流の変化で溝をなぞるアークセンサで経路を補正する。溶接条件の調整に加え、スパッタ（飛び散る溶融金属）を除くノズル清掃やチップ交換の自動化も稼働率に効く。治具の精度と熱ひずみの見込みも導入前に詰めておく。

## パワートレイン別の必要量

使用する工程の数に、部品の搭載数量を掛けた目安です。

ガソリン車12

ディーゼル車12

ハイブリッド車11 (−1)

軽自動車12

電気自動車11 (−1)

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[ダイヘン](https://ygms3208.github.io/search/?q=%E3%83%80%E3%82%A4%E3%83%98%E3%83%B3)[パナソニック](https://ygms3208.github.io/search/?q=%E3%83%91%E3%83%8A%E3%82%BD%E3%83%8B%E3%83%83%E3%82%AF)[パナソニック コネクト](https://ygms3208.github.io/search/?q=%E3%83%91%E3%83%8A%E3%82%BD%E3%83%8B%E3%83%83%E3%82%AF%20%E3%82%B3%E3%83%8D%E3%82%AF%E3%83%88)[ファナック](https://ygms3208.github.io/search/?q=%E3%83%95%E3%82%A1%E3%83%8A%E3%83%83%E3%82%AF)[安川電機](https://ygms3208.github.io/search/?q=%E5%AE%89%E5%B7%9D%E9%9B%BB%E6%A9%9F)[神戸製鋼所](https://ygms3208.github.io/search/?q=%E7%A5%9E%E6%88%B8%E8%A3%BD%E9%8B%BC%E6%89%80)

## 使われている部品と工程

### 完成車工場1

[**車体溶接工場（ボデー）**OP10サブアッセンブリ 設備厚板部・サスペンション取付部ダイヘン・パナソニック コネクト](https://ygms3208.github.io/parts/body-shop/#op10)

### エンジン1

[**排気系・触媒コンバータ**OP50パイプ曲げ・溶接 設備ステンレス管のMIG溶接ダイヘン・パナソニック コネクト](https://ygms3208.github.io/parts/catalytic-converter/#op50)

### 駆動系1

[**トルクコンバータ**OP50外周溶接・バランス・リーク 設備外周全周溶接ダイヘン・パナソニック コネクト](https://ygms3208.github.io/parts/torque-converter/#op50)

### シャシー4

[**ロアアーム（鋼板プレス）**OP20アーク溶接 設備2〜4台のロボットセル、ポジショナダイヘン・パナソニック コネクト・安川電機・ファナック](https://ygms3208.github.io/parts/stamped-lower-control-arm/#op20)[**ショックアブソーバ**OP40シェル溶接 設備周溶接ダイヘン・パナソニック コネクト](https://ygms3208.github.io/parts/shock-absorber/#op40)[**サスペンションメンバ（サブフレーム）**OP20アーク溶接 設備多ロボット溶接セル・ポジショナダイヘン・パナソニック コネクト・安川電機](https://ygms3208.github.io/parts/subframe/#op20)[**サスペンションメンバ（サブフレーム）**OP30ブラケット・カラー溶接 設備増し溶接ダイヘン](https://ygms3208.github.io/parts/subframe/#op30)

### 電動化ユニット1

[**バッテリケース（電池パック筐体）**OP40枠・クロスメンバの接合 設備アルミMIG溶接ダイヘン・パナソニック コネクト](https://ygms3208.github.io/parts/battery-case/#op40)

### 内装・安全部品1

[**シート**OP30フレーム溶接 設備溶接セルダイヘン・パナソニック コネクト・安川電機](https://ygms3208.github.io/parts/seat/#op30)

### 舶用2ストローク低速主機2

[**主機台板（溶接構造）**OP30組立・本溶接 設備大型ポジショナ・走行台車と組み合わせた多層盛り溶接（工場による）ダイヘン・パナソニック コネクト・安川電機](https://ygms3208.github.io/parts/low-speed-engine-bedplate/#op30)[**架構（フレームボックス）**OP20小組溶接 設備ポジショナと組み合わせた多層盛りダイヘン・パナソニック コネクト・安川電機](https://ygms3208.github.io/parts/low-speed-engine-frame-box/#op20)

### 大型過給機・燃料噴射・排ガス処理1

[**舶用SCR脱硝装置（反応器・触媒）**OP50反応器の溶接組立 設備繰り返しの多い補強材などの溶接ダイヘン・パナソニック コネクト](https://ygms3208.github.io/parts/marine-scr-denox-system/#op50)

### 舶用推進系1

[**舶用減速機（ケース・組立試験）**OP10ケースの溶接 設備ポジショナと組み合わせた溶接ダイヘン・パナソニック コネクト・安川電機](https://ygms3208.github.io/parts/marine-gearbox-assembly/#op10)

### データセンター向け発電機セット6

[**発電機セット共通台床（ベースフレーム）**OP30本溶接 設備ポジショナで向きを変えながらの多層盛り神戸製鋼所・ダイヘン・安川電機](https://ygms3208.github.io/parts/genset-base-frame/#op30)[**発電機セット用大型ラジエータ**OP90枠・ファンシュラウド製作 設備枠の溶接ダイヘン・安川電機](https://ygms3208.github.io/parts/genset-radiator/#op90)[**発電機セット防音パッケージ（エンクロージャ）**OP30骨組み溶接 設備底枠・柱の溶接神戸製鋼所・ダイヘン・安川電機](https://ygms3208.github.io/parts/genset-acoustic-enclosure/#op30)[**発電機セット燃料デイタンク（小出槽）**OP30溶接組立 設備長い直線継手の自動溶接ダイヘン・安川電機](https://ygms3208.github.io/parts/genset-fuel-day-tank/#op30)[**発電機セット排気系（サイレンサ・伸縮継手）**OP30長手継手の溶接 設備台車式・ポジショナ付きの自動溶接ダイヘン・安川電機](https://ygms3208.github.io/parts/genset-exhaust-silencer/#op30)[**発電機セット排気系（サイレンサ・伸縮継手）**OP50鏡板・フランジの溶接 設備ポジショナで回しながら周継手を溶接ダイヘン・安川電機](https://ygms3208.github.io/parts/genset-exhaust-silencer/#op50)

### 同期発電機2

[**同期発電機 固定子フレーム**OP30組立・溶接 設備厚板の多層盛り溶接、ポジショナ併用ダイヘン・パナソニック・安川電機](https://ygms3208.github.io/parts/generator-stator-frame/#op30)[**同期発電機 固定子鉄心**OP60外周溶接（コアパック化） 設備外周溝のTIG・MAG溶接、熱入力を抑えた条件 |](https://ygms3208.github.io/parts/generator-stator-core/#op60)

### 油圧・旋回・走行1

[**油圧シリンダ**OP50ボトム・ヘッドの溶接と加工 設備チューブとボトムの周溶接ダイヘン・パナソニック・パナソニック コネクト・ファナック・安川電機・神戸製鋼所](https://ygms3208.github.io/parts/hydraulic-cylinder/#op50)

### 作業機・足回り1

[**ブーム（油圧ショベル）**OP20組立溶接・本溶接 設備箱形の多層盛り溶接ダイヘン・パナソニック・パナソニック コネクト・ファナック・安川電機・神戸製鋼所](https://ygms3208.github.io/parts/excavator-boom/#op20)

### 台車・輪軸1

[**台車枠**OP30溶接 設備側はり・横はりの溶接ダイヘン・パナソニック・パナソニック コネクト・ファナック・安川電機・神戸製鋼所](https://ygms3208.github.io/parts/bogie-frame/#op30)

---
出典：製造工程図鑑「アーク溶接ロボット」https://ygms3208.github.io/equipment/arc-welding-robot/（更新 2026-12-01、CC BY-NC 4.0）
