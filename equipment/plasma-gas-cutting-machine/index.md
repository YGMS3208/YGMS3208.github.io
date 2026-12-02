---
title: "プラズマ・ガス切断機とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/
description: "NCで動くトーチのプラズマアークやガス炎で鋼板を溶かし切る切断機。数mm〜100mm超の厚板を大きな定盤の上で切り出し、トーチを傾けて溶接用の開先も同時に付けられる。台床・タンク・サイレンサなど製缶品の最初の工程に使う。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
マシニング・穴加工

# プラズマ・ガス切断機

NCで動くトーチのプラズマアークやガス炎で鋼板を溶かし切る切断機。数mm〜100mm超の厚板を大きな定盤の上で切り出し、トーチを傾けて溶接用の開先も同時に付けられる。台床・タンク・サイレンサなど製缶品の最初の工程に使う。

- 工程で使用：10
- 部品：10
- 系統：7

（図：プラズマ・ガス切断機の原理図（模式図））

## プラズマ・ガス切断機のしくみと使われ方

鋼板を載せた大きな定盤の上を門形のガントリーが走り、そのトーチをNCで動かして板を切り出す切断機である。ガス切断は、予熱炎で鋼を熱してから高純度の酸素を吹き付け、鉄を燃やしながら溶けた酸化物を吹き飛ばす。プラズマ切断は、細く絞った高温のプラズマアークで金属を溶かし、ガスの流れで吹き飛ばす。トーチを傾けるベベルヘッドを使えば、溶接用の斜めの切り口（開先）を切断と同時に付けられる。

この図鑑では、[主機台板（溶接構造）](https://ygms3208.github.io/parts/low-speed-engine-bedplate/)と[架構（フレームボックス）](https://ygms3208.github.io/parts/low-speed-engine-frame-box/)の鋼板の切断・開先加工で、厚さ数十〜百数十mmの厚板を切り出す。[発電機セット共通台床（ベースフレーム）](https://ygms3208.github.io/parts/genset-base-frame/)の鋼材、[発電機セット排気系（サイレンサ・伸縮継手）](https://ygms3208.github.io/parts/genset-exhaust-silencer/)の胴板、[同期発電機 固定子フレーム](https://ygms3208.github.io/parts/generator-stator-frame/)の端板・脚、[データセンター用主燃料タンク・移送ポンプユニット](https://ygms3208.github.io/parts/data-center-main-fuel-tank/)の胴板、[舶用排ガススクラバ（SOx洗浄塔）](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/)の胴板の切断にも使われる。

ガス切断は軟鋼の厚板に強く、速度は遅いが複数のトーチで同時に切れる。プラズマは数mm〜数十mmの板を速く切れ、ステンレスやアルミにも使えるため、板厚と材質で使い分けたり両方のトーチを1台に載せたりする。切断面の硬化層や切り口の傾き、裏に付く溶けかす（ドロス）は後の溶接や加工に影響する。定盤の大きさ、トーチの数、ベベルの角度範囲と、板取り（ネスティング）ソフトによる歩留まりが選定のポイントになる。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[Messer](https://ygms3208.github.io/search/?q=Messer)[コマツ産機](https://ygms3208.github.io/search/?q=%E3%82%B3%E3%83%9E%E3%83%84%E7%94%A3%E6%A9%9F)[小池酸素工業](https://ygms3208.github.io/search/?q=%E5%B0%8F%E6%B1%A0%E9%85%B8%E7%B4%A0%E5%B7%A5%E6%A5%AD)[日酸TANAKA](https://ygms3208.github.io/search/?q=%E6%97%A5%E9%85%B8TANAKA)

## 使われている部品と工程

### 舶用2ストローク低速主機2

[**主機台板（溶接構造）**OP10鋼板の受入・切断・開先加工 設備厚板のNCガス切断・プラズマ切断、ベベルトーチで開先も同時に切る小池酸素工業・日酸TANAKA・Messer](https://ygms3208.github.io/parts/low-speed-engine-bedplate/#op10)[**架構（フレームボックス）**OP10鋼板の切断・開先加工 設備厚板のNCガス・プラズマ切断、開先切断小池酸素工業・日酸TANAKA・Messer](https://ygms3208.github.io/parts/low-speed-engine-frame-box/#op10)

### 大型過給機・燃料噴射・排ガス処理2

[**舶用SCR脱硝装置（反応器・触媒）**OP40鋼板の切断・曲げ 設備厚板の切断・開先加工小池酸素工業・Messer](https://ygms3208.github.io/parts/marine-scr-denox-system/#op40)[**舶用排ガススクラバ（SOx洗浄塔）**OP20切断・板曲げ 設備胴板の切断・開先加工小池酸素工業・Messer](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/#op20)

### データセンター向け発電機セット2

[**発電機セット共通台床（ベースフレーム）**OP10鋼材受入・切断 設備厚板（十数〜40mm前後）の切断・開先切断小池酸素工業・日酸TANAKA・コマツ産機](https://ygms3208.github.io/parts/genset-base-frame/#op10)[**発電機セット排気系（サイレンサ・伸縮継手）**OP10胴板・仕切り板の切断 設備胴板・鏡板・仕切り板の切断小池酸素工業・日酸TANAKA](https://ygms3208.github.io/parts/genset-exhaust-silencer/#op10)

### 同期発電機1

[**同期発電機 固定子フレーム**OP10鋼板の切断 設備厚い端板・脚の切断、溶接開先の同時加工 |](https://ygms3208.github.io/parts/generator-stator-frame/#op10)

### データセンター向け電気・制御系1

[**データセンター用主燃料タンク・移送ポンプユニット**OP10鋼板の切断・開先 設備厚板の切断と開先切断小池酸素工業・日酸TANAKA・コマツ産機](https://ygms3208.github.io/parts/data-center-main-fuel-tank/#op10)

### 作業機・足回り1

[**ブーム（油圧ショベル）**OP10鋼板の切断・曲げ 設備厚板の切断・開先Messer・コマツ産機・小池酸素工業・日酸TANAKA](https://ygms3208.github.io/parts/excavator-boom/#op10)

### 台車・輪軸1

[**台車枠**OP10鋼板の切断 設備厚板の切断Messer・コマツ産機・小池酸素工業・日酸TANAKA](https://ygms3208.github.io/parts/bogie-frame/#op10)

---
出典：製造工程図鑑「プラズマ・ガス切断機」https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/（更新 2026-12-01、CC BY-NC 4.0）
