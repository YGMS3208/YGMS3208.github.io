---
title: "同期発電機の部品と製造工程｜8部品・66工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/systems/synchronous-generator/
description: "データセンターの非常用発電機セットなどでエンジンに直結して電気をつくる、数百kVA〜数MVA級のブラシレス同期発電機。電磁鋼板と銅線・絶縁材料の工程に、大型の溶接構造物・軸・回転体の加工とバランスが組み合わさる…"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
SYSTEM 18

# 同期発電機の部品と製造工程

同期発電機

データセンターの非常用発電機セットなどでエンジンに直結して電気をつくる、数百kVA〜数MVA級のブラシレス同期発電機。電磁鋼板と銅線・絶縁材料の工程に、大型の溶接構造物・軸・回転体の加工とバランスが組み合わさる、自動車の駆動モータを何倍にも大きくしたような系統。

- 部品：8
- 工程：66
- 機械加工の工程：8
- 詳細工程図のある部品：0

## 同期発電機の部品

- [同期発電機 固定子フレーム 固定子鉄心を抱え、軸受ブラケット・機関側のアダプタ・端子箱を支える円筒形または箱形の枠。数百kVA〜数MVA級で外径1〜2m前後、重さ1〜数t。鉄心を受ける内径とブラケット嵌合部（インロー）の同軸度が、回転子とのすき間（エアギャップ）の均一さを左右する。 一般構造用圧延鋼板（SS400相当）の溶接構造（小容量では鋳鉄製もある）](https://ygms3208.github.io/parts/generator-stator-frame/)

- [同期発電機 固定子鉄心 薄い電磁鋼板を数百〜数千枚積み重ねて加圧し、一体にした鉄心。内径側のスロットにコイルを納める。外径0.6〜1.5m前後。1枚ごとの絶縁を保って渦電流を抑えるのが要で、バリや溶接・機械加工による鉄板どうしの短絡を嫌う。 無方向性電磁鋼板（板厚0.5mm前後、絶縁皮膜付き）・締付け板（鋼板）](https://ygms3208.github.io/parts/generator-stator-core/)

- [同期発電機 高圧形巻コイル 高圧（3.3kV・6.6kV級など）の発電機で使う亀甲形のコイル。平角線を巻いて形を整え、マイカテープで対地絶縁を巻いてから固定子に1本ずつ納める。1つのスロットに2本のコイルの辺が上下に入る2層巻が一般的で、樹脂を多く含んだテープを巻いてコイルごとに加熱硬化させる方式（レジンリッチ）もある。 平角銅線（ガラス巻・エナメル・マイカの素線絶縁）・マイカテープ・半導電性テープ](https://ygms3208.github.io/parts/generator-form-wound-coil/)

- [同期発電機 固定子巻線・真空加圧含浸 鉄心のスロットにコイルを納めて結線し、全体を樹脂の真空加圧含浸（VPI）で固めた固定子。低圧機（1kV以下）は丸線のランダム巻が多く（大容量では平角線の形巻もある）、高圧機は形巻コイルを使う。耐熱クラスF・H（155℃・180℃）が多く、絶縁の出来が寿命を決める。 固定子鉄心・丸線（エナメル線）または形巻コイル・絶縁紙・ウェッジ（ガラスエポキシ）・含浸樹脂（エポキシ・ポリエステル）](https://ygms3208.github.io/parts/generator-stator-winding-vpi/)

- [同期発電機 突極形回転子 直流で励磁される界磁極を持つ回転子。発電機セットでは4極が多く、50Hzで毎分1,500回転、60Hzで毎分1,800回転で回る。遠心力に耐えるよう界磁巻線とダンパ巻線をしっかり固定する。外径0.5〜1m前後、重さ1〜数t。 電磁鋼板または薄鋼板（磁極）・平角銅線（界磁巻線）・銅または銅合金（ダンパバー）・機械構造用鋼（軸）](https://ygms3208.github.io/parts/generator-salient-pole-rotor/)

- [同期発電機 回転子軸 回転子鉄心・励磁機・冷却ファン・カップリングを支える段付きの軸。数百kVA〜数MVA級で長さ2〜4m前後、太い部分の直径150〜400mm前後。エンジンに直結する単軸受形は、機関側のカップリング円板をエンジンのフライホイールにボルトで留め、反対側だけを軸受で支える。 機械構造用炭素鋼（S45C相当）・低合金鋼（SCM440相当など）の鍛鋼品](https://ygms3208.github.io/parts/generator-rotor-shaft/)

- [同期発電機 ブラシレス励磁機・AVR 主発電機の界磁巻線に直流を送る小さな交流発電機（励磁機）と、軸に載せた整流器（回転整流器）。ブラシとスリップリングがいらず保守が楽になる。AVR（自動電圧調整器）が励磁機の界磁電流を変えて出力電圧を一定に保つ。 電磁鋼板・銅線（励磁機）、ダイオード・バリスタ（回転整流器）、アルミ合金（整流器のハブ）、電子部品（AVR）](https://ygms3208.github.io/parts/generator-brushless-exciter-avr/)

- [同期発電機 組立・試験 固定子に回転子を通し、軸受とブラケットを付けて組み上げ、工場試験で電気的な性能を確かめる。単軸受形は、機関側を試験用の軸受台で支えて試験することが多い。 固定子・回転子・エンドブラケット（鋳鉄・鋼板溶接）・軸受・端子箱](https://ygms3208.github.io/parts/generator-assembly-testing/)

## 同期発電機を知る

エンジンに直結して電気をつくる同期発電機を、電磁鋼板の積層、銅線の巻線と絶縁、大型の溶接構造・軸・回転体の加工の順に見ていく。

## この系統の特徴

データセンターの非常用発電機セットでは、エンジンと同じ回転数で回るブラシレス同期発電機が使われる。4極機が多く、50Hzなら毎分1,500回転、60Hzなら毎分1,800回転で回る。容量は数百kVA〜数MVA級で、低圧（400V級）と高圧（6.6kV級など）がある。

しくみは自動車の駆動モータと同じ「電磁鋼板を積んだ鉄心＋銅の巻線」だが、[駆動モータ ロータ](https://ygms3208.github.io/parts/traction-motor-rotor/)が磁石を埋め込むのに対し、[同期発電機 突極形回転子](https://ygms3208.github.io/parts/generator-salient-pole-rotor/)は直流を流す界磁巻線で磁界をつくる。その直流は、同じ軸に載せた励磁機と回転整流器（[同期発電機 ブラシレス励磁機・AVR](https://ygms3208.github.io/parts/generator-brushless-exciter-avr/)）がつくる。外径は駆動モータの数倍、回転数は10分の1程度で、1台ずつ仕様の違う受注生産になる。ガスタービンの発電機では、2極の円筒形回転子を使うものもある。

## つくり方の見どころ

- 鉄心：[駆動モータ ステータ](https://ygms3208.github.io/parts/traction-motor-stator/)は薄い鋼板を[高速プレス](https://ygms3208.github.io/equipment/high-speed-press/)の順送型で抜いて型の中で積むが、[同期発電機 固定子鉄心](https://ygms3208.github.io/parts/generator-stator-core/)は0.5mm前後の鋼板をノッチングや大型の全抜き型で抜き、治具で数千枚を積んで加圧・溶接する。積んだ後の内径は、鉄板どうしが短絡するので削らない。
- 巻線と絶縁：低圧機は丸線のランダム巻、高圧機は[同期発電機 高圧形巻コイル](https://ygms3208.github.io/parts/generator-form-wound-coil/)にマイカテープを巻く。仕上げは直径数m級のタンクでの真空加圧含浸（VPI）で、絶縁の出来がそのまま寿命になる。
- 大物の機械加工：[同期発電機 固定子フレーム](https://ygms3208.github.io/parts/generator-stator-frame/)は溶接後に応力を抜いてから、[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)で内径とインロー、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)で脚面を加工する。[同期発電機 回転子軸](https://ygms3208.github.io/parts/generator-rotor-shaft/)は自由鍛造の素材を[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)で削る。
- 回転体：界磁巻線とダンパ巻線が遠心力で動かないよう固め、[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)で2面バランスと過速度試験を行う。

## 営業・現場で押さえたいポイント

- 精度の要は「エアギャップの均一さ」。回転子と固定子のすき間は数mm前後で、そのばらつきが振動や電圧波形に効く。フレームの内径・インローとエンドブラケットの軸受穴の同軸度を、立形旋盤の段取りでどこまで出せるかが機械選びの勘どころ。
- 主役は専用機ではなく、段取り替えのきく大型の汎用機（立形旋盤、横中ぐりフライス盤、[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)、大型旋盤（重切削））と、[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)・[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)による測定。
- 検査は電気系の比重が大きい。[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)（絶縁抵抗、耐電圧、tanδ、部分放電）、[鉄心試験装置（ループ試験）](https://ygms3208.github.io/equipment/stator-core-loop-tester/)、[負荷試験装置（ロードバンク）](https://ygms3208.github.io/equipment/load-bank/)による温度上昇試験が、自動車部品の寸法検査に当たる重みを持つ。

## データセンター向け非常用発電のほかの系統

[データセンター向け発電機セット](https://ygms3208.github.io/systems/data-center-generator-set/)[データセンター向け電気・制御系](https://ygms3208.github.io/systems/data-center-power-distribution/)[ガスタービン・ガスエンジン発電](https://ygms3208.github.io/systems/gas-turbine-gas-engine-power/)

---
出典：製造工程図鑑「同期発電機の部品と製造工程」https://ygms3208.github.io/systems/synchronous-generator/（更新 2026-10-19、CC BY-NC 4.0）
