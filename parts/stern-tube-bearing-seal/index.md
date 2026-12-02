---
title: "船尾管軸受・シールの製造工程｜鋳造から切削まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/stern-tube-bearing-seal/
description: "船尾管軸受・シールは鋳造→切削→成形の流れでつくられる。全8工程の内容と、使う工作機械・検査機、鋳造欠陥などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用推進系](https://ygms3208.github.io/systems/marine-propulsion/)

# 船尾管軸受・シールの製造工程

船尾管軸受・シール

軸受：鋳鉄・鋼の裏金＋ホワイトメタル（油潤滑）、樹脂（水潤滑）／シール：ゴム（フッ素ゴムなど）＋クロム鋼のライナ

（図：船尾管軸受・シールのイメージ（模式図））

- 工程：8
- 加工・生産設備：9
- 検査・測定：4
- 業界 舶用エンジン

船体を貫くプロペラ軸を支える船尾管の軸受と、海水の浸入と油の流出を防ぐシール。重いプロペラのため後部の軸受に荷重が偏るので、内面をわずかに傾けて加工（スロープボーリング）することもある。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 船尾管軸受・シールの工程と設備

### OP10 裏金（ブッシュ）の製作（鋳造）

鋳鉄や鋼で軸受の筒（裏金）をつくり、外径と内径を荒加工する。

- **設備**：[遠心鋳造機](https://ygms3208.github.io/equipment/centrifugal-casting-machine/)、[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：鋳造欠陥、取り代、ホワイトメタルの保持溝

### OP20 ホワイトメタルの鋳込み（鋳造）

裏金の内面を清浄にして錫の下地をつけ（ティンニング）、回転させながらホワイトメタルを鋳込む。

- **設備**：[遠心鋳造機](https://ygms3208.github.io/equipment/centrifugal-casting-machine/)、[めっき設備](https://ygms3208.github.io/equipment/plating-line/)、[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)
- **検査**：—
- **管理ポイント**：接着の状態、鋳込み温度と冷却、メタルの組織

### OP30 接着検査（検査）

超音波で裏金とホワイトメタルの接着を全面にわたって調べ、表面の巣・割れを浸透探傷で確かめる。

- **設備**：—
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)、[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)
- **管理ポイント**：接着不良の面積、巣、割れ

### OP40 内面の中ぐり（スロープボーリング）（切削）

内面を仕上げ中ぐりし、油溝を加工する。軸のたわみに合わせて後部の内面をわずかに傾けて削ることもある。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)、[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：内径と軸とのすき間、傾きの量、油溝の形

### OP50 シールハウジング・ライナの加工（切削）

シールの環状ハウジング（青銅・ステンレスの鋳物など）と、軸側のライナ（クロム鋼）を旋削し、ライナの外周を研削する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：—
- **管理ポイント**：ライナの外径と振れ、表面粗さ（シールの寿命）、硬さ

### OP60 シールリングの成形（成形）

フッ素ゴムなどでリップ形のシールリングを金型で成形・加硫する（専門メーカーでつくることが多い）。

- **設備**：[加硫装置](https://ygms3208.github.io/equipment/vulcanizing-equipment/)
- **検査**：—
- **管理ポイント**：リップの寸法と形、ゴム硬さ、接合部の品質

### OP70 シール組立・圧力試験（検査）

ハウジングにシールリングを組み、油や水の圧力をかけて漏れがないことを確かめる。

- **設備**：—
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：漏れの有無、リップの締め代、組立の向き

### OP80 軸受の組込み（組立）

船尾管（または船体側の穴）に軸受を圧入や冷やしばめで収め、すき間と位置を確かめる。

- **設備**：[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：はめあい、軸受の位置と傾き、すき間

## この部品で使う設備

加工・生産設備

- [立形旋盤 ×2](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [遠心鋳造機 ×2](https://ygms3208.github.io/equipment/centrifugal-casting-machine/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [加硫装置](https://ygms3208.github.io/equipment/vulcanizing-equipment/)

- [圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

検査・測定・試験機

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)

## 船尾管軸受・シールの加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[樹脂成形・成形加工とは](https://ygms3208.github.io/methods/molding/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「船尾管軸受・シールの製造工程」https://ygms3208.github.io/parts/stern-tube-bearing-seal/（更新 2026-10-19、CC BY-NC 4.0）
