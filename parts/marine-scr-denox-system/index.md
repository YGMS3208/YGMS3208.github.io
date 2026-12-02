---
title: "舶用SCR脱硝装置（反応器・触媒）の製造工程｜成形から接合まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/marine-scr-denox-system/
description: "舶用SCR脱硝装置（反応器・触媒）は成形→熱処理→プレス→接合の流れでつくられる。全8工程の内容と、使う工作機械・検査機、セルの大きさ（すすで詰まらない目の粗さ）などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[大型過給機・燃料噴射・排ガス処理](https://ygms3208.github.io/systems/large-engine-turbo-injection-aftertreatment/)

# 舶用SCR脱硝装置（反応器・触媒）の製造工程

舶用SCR脱硝装置（反応器・触媒）

反応器：鋼板（耐熱鋼・ステンレス鋼）／触媒：酸化チタン・バナジウム系のハニカムなど

（図：舶用SCR脱硝装置（反応器・触媒）のイメージ（模式図））

- 工程：8
- 加工・生産設備：10
- 検査・測定：4
- 業界 舶用エンジン

排ガスに尿素水を吹き込み、触媒の上でアンモニアと窒素酸化物（NOx）を反応させて窒素と水に分解する装置。数m級の箱形の反応器に、触媒のブロックを段に並べて収める（板状の触媒を使うものもある）。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 舶用SCR脱硝装置（反応器・触媒）の工程と設備

### OP10 触媒の押出成形（成形）

酸化チタンを主成分にバナジウムやタングステンの酸化物を加えた練り土を、ハニカムの口金から押し出す。

- **設備**：[押出成形機](https://ygms3208.github.io/equipment/extruder/)
- **検査**：—
- **管理ポイント**：セルの大きさ（すすで詰まらない目の粗さ）、壁の厚さ、成分

### OP20 乾燥・焼成（熱処理）

ひびが入らないようゆっくり乾燥させ、焼成して強度と触媒の働きを出す。

- **設備**：[セラミック焼成炉](https://ygms3208.github.io/equipment/ceramic-firing-kiln/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：乾燥割れ、焼成温度、寸法と強度

### OP30 触媒モジュールの組立（組立）

切りそろえた触媒ブロックを鋼製の枠に詰め、すき間を耐熱マットでふさいで、交換単位のモジュールにする。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：すき間（排ガスの素通り防止）、ブロックの割れ・欠け、モジュールの重量と識別

### OP40 鋼板の切断・曲げ（プレス）

反応器の外板、補強材、フランジを鋼板から切り出し、曲げ加工する。

- **設備**：[プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)、[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)、[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)
- **検査**：—
- **管理ポイント**：寸法、切断面の品質、曲げ角度

### OP50 反応器の溶接組立（接合）

外板と補強材、出入口のダクトやフランジを溶接して箱をつくる。高温の排ガスで伸び縮みするため、溶接の品質とひずみの管理が重要。

- **設備**：[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)、[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)
- **検査**：[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)
- **管理ポイント**：溶接の溶込みと割れ、ひずみ、気密

### OP60 尿素噴射・混合管の製作（接合）

排気管の途中に、尿素水を霧にして吹き込むノズルと、排ガスと均一に混ぜる混合器（ミキサ）を組み込んだ管をつくる。

- **設備**：[ベンディングロール（板曲げロール）](https://ygms3208.github.io/equipment/plate-bending-roll/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)
- **検査**：—
- **管理ポイント**：混合器の羽根の角度、ノズルの取付け位置、溶接の品質

### OP70 付帯機器・断熱の組付け（組立）

触媒モジュールを収め、圧縮空気ですすを吹き飛ばす装置（スートブロワ）と温度・差圧・NOxの計器を付け、外側を断熱材で覆う。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：モジュールの密閉、計器の取付け、断熱の施工

### OP80 作動試験・NOx計測（検査）

尿素水の供給装置と制御の作動を確かめ、機関と組み合わせた運転でNOxの低減率を測る。窒素酸化物の排出規制（IMOの3次規制など）に合っていることの認証を受ける。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)、[排出ガス分析計](https://ygms3208.github.io/equipment/exhaust-gas-analyzer/)
- **管理ポイント**：NOx低減率、アンモニアのすり抜け量、排ガス温度（低すぎると硫黄分と反応した塩が析出する）

## この部品で使う設備

加工・生産設備

- [アーク溶接機（半自動・TIG） ×2](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [押出成形機](https://ygms3208.github.io/equipment/extruder/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [セラミック焼成炉](https://ygms3208.github.io/equipment/ceramic-firing-kiln/)

- [プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)

- [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)

- [プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)

- [ベンディングロール（板曲げロール）](https://ygms3208.github.io/equipment/plate-bending-roll/)

検査・測定・試験機

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

- [排出ガス分析計](https://ygms3208.github.io/equipment/exhaust-gas-analyzer/)

## 舶用SCR脱硝装置（反応器・触媒）の加工法と工作機械を詳しく

[樹脂成形・成形加工とは](https://ygms3208.github.io/methods/molding/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)

---
出典：製造工程図鑑「舶用SCR脱硝装置（反応器・触媒）の製造工程」https://ygms3208.github.io/parts/marine-scr-denox-system/（更新 2026-10-19、CC BY-NC 4.0）
