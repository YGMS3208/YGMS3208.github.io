---
title: "同期発電機 突極形回転子の製造工程｜プレスから表面処理まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/generator-salient-pole-rotor/
description: "同期発電機突極形回転子はプレス→接合→巻線→表面処理の流れでつくられる。全9工程の内容と、使う工作機械・検査機、外形・穴の位置などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[同期発電機](https://ygms3208.github.io/systems/synchronous-generator/)

# 同期発電機 突極形回転子の製造工程

同期発電機 突極形回転子

電磁鋼板または薄鋼板（磁極）・平角銅線（界磁巻線）・銅または銅合金（ダンパバー）・機械構造用鋼（軸）

（図：同期発電機 突極形回転子のイメージ（模式図））

- 工程：9
- 加工・生産設備：9
- 検査・測定：1
- 業界 データセンター向け非常用発電

直流で励磁される界磁極を持つ回転子。発電機セットでは4極が多く、50Hzで毎分1,500回転、60Hzで毎分1,800回転で回る。遠心力に耐えるよう界磁巻線とダンパ巻線をしっかり固定する。外径0.5〜1m前後、重さ1〜数t。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 同期発電機 突極形回転子の工程と設備

### OP10 磁極鉄板の打抜き（プレス）

継鉄と4つの磁極を一体にした十字形に近い鉄板、または磁極だけの鉄板を打ち抜く。磁極の先端にはダンパバーを通す穴も一緒に抜く。

- **設備**：[プレス金型](https://ygms3208.github.io/equipment/stamping-die/)、[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)
- **検査**：—
- **管理ポイント**：外形・穴の位置、バリ、型の摩耗

### OP20 積層・軸への組付け（組立）

鉄板をキー付きの軸に積み、油圧で加圧して両端の押え板で締め付ける。別に積んだ磁極を、軸や継鉄にボルトやあり溝で取り付ける構造もある。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)、[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：積厚、磁極の角度（等分）、締付け力、軸方向の位置

### OP30 ダンパ巻線の取付け（接合）

磁極先端の穴に銅または銅合金のバーを通し、両端を短絡板にろう付けする。負荷の急変や並列運転のときの回転の揺れ（乱調）を抑え、不平衡負荷や整流器負荷による電圧波形のひずみを小さくする役割がある。巻線のあとに付ける構造もある。

- **設備**：[誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)
- **検査**：—
- **管理ポイント**：ろうの回り（空洞）、バーのゆるみ、熱による周囲の絶縁の傷み

### OP40 界磁巻線（巻線）

平角銅線を磁極に直接巻くか、巻型で巻いたコイルを磁極にはめ込む。大きめの機種では銅帯を縦にして巻くエッジワイズ巻きも使う。層の間と磁極との間には絶縁を入れ、樹脂を塗りながら巻くことも多い。

- **設備**：[巻線機](https://ygms3208.github.io/equipment/coil-winding-machine/)
- **検査**：—
- **管理ポイント**：ターン数、巻き締まり、層間・対地の絶縁、コイルの寸法

### OP50 極間の支え・結線（組立）

隣り合うコイルの間にくさびや支え金具を入れて遠心力でコイルが広がらないようにし、極どうしを直列に結線して引出線を励磁機側へ出す。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：支えの締まり、極性（N・Sの交互）、引出線の固定

### OP60 含浸・硬化（表面処理）

回転子全体を樹脂で含浸し、回しながら加熱して硬化させ、コイルが動かないように固める。

- **設備**：[含浸装置](https://ygms3208.github.io/equipment/vacuum-impregnation-system/)、[熱硬化炉](https://ygms3208.github.io/equipment/post-curing-oven/)
- **検査**：—
- **管理ポイント**：樹脂の行きわたり、硬化温度・時間、樹脂のたれ

### OP70 電気試験（検査）

界磁巻線の抵抗、絶縁抵抗、耐電圧を測る。交流をかけて極ごとの電圧を比べ、ターン間の短絡がないかも確かめる（極ごとの電圧降下試験）。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：極ごとの電圧のばらつき、絶縁抵抗、巻線抵抗

### OP80 バランス修正（検査）

励磁機の回転子・回転整流器・冷却ファンを付けた状態で回し、両端の2面でアンバランスを測ってバランスウェイトで修正する。

- **設備**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **検査**：—
- **管理ポイント**：残留アンバランス（等級で指定）、ウェイトの固定

### OP90 過速度試験（検査）

定格を上回る速度（1.2倍前後が多い）で一定時間回し、巻線・ダンパ・支えに動きやゆるみが出ないことを確かめ、試験後にバランスと外径を確認する。

- **設備**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **検査**：—
- **管理ポイント**：試験前後のアンバランスの変化、巻線の動き、外径の変化

## この部品で使う設備

加工・生産設備

- [専用組立機 ×2](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [バランシングマシン ×2](https://ygms3208.github.io/equipment/balancing-machine/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)

- [プレス金型](https://ygms3208.github.io/equipment/stamping-die/)

- [熱硬化炉](https://ygms3208.github.io/equipment/post-curing-oven/)

- [含浸装置](https://ygms3208.github.io/equipment/vacuum-impregnation-system/)

- [巻線機](https://ygms3208.github.io/equipment/coil-winding-machine/)

- [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)

検査・測定・試験機

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

## 同期発電機 突極形回転子の加工法と工作機械を詳しく

[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[モータの巻線（ヘアピン巻線）とは](https://ygms3208.github.io/methods/coil-winding/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)

---
出典：製造工程図鑑「同期発電機 突極形回転子の製造工程」https://ygms3208.github.io/parts/generator-salient-pole-rotor/（更新 2026-10-19、CC BY-NC 4.0）
