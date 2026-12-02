---
title: "舶用減速機歯車の製造工程｜鍛造から研削まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/marine-reduction-gear/
description: "舶用減速機歯車は鍛造→熱処理→切削→歯切り→…の流れでつくられる。全9工程の内容と、使う工作機械・検査機、鍛錬比などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用推進系](https://ygms3208.github.io/systems/marine-propulsion/)

# 舶用減速機歯車の製造工程

舶用減速機歯車

肌焼鋼（Ni-Cr-Mo系の浸炭用鍛鋼）

（図：舶用減速機歯車のイメージ（模式図））

- 工程：9
- 加工・生産設備：11
- 検査・測定：7
- 業界 舶用エンジン

中速機関の毎分数百〜1,000回転前後を、プロペラに合った毎分100〜300回転前後へ落とす大型のはすば歯車（やまば歯車もある）とピニオン。大歯車は直径1〜3m級・重さ数t〜数十tで、浸炭焼入れの後に歯面を研削して仕上げる。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 舶用減速機歯車の工程と設備

### OP10 鍛造（鍛造）

ピニオン軸は鋼塊から自由鍛造し、大歯車のリム（歯を切る外周部）はリング圧延などで素材をつくる。

- **設備**：[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)、[リングローリングミル](https://ygms3208.github.io/equipment/ring-rolling-mill/)
- **検査**：—
- **管理ポイント**：鍛錬比、内部欠陥、偏析（浸炭の品質に影響）

### OP20 予備熱処理・探傷（熱処理）

焼ならし・焼戻しで組織を整え、超音波で内部の欠陥を調べる。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：組織・硬さの均一性、内部欠陥、機械的性質

### OP30 ブランクの旋削（切削）

大歯車は大型立形旋盤、ピニオン軸は大型旋盤で外形・基準面を削る。リムを溶接構造の本体やボスと組み合わせる大歯車もある。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)、[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)
- **検査**：—
- **管理ポイント**：取り代（浸炭ひずみの見込み）、基準面の振れ、外径

### OP40 歯切り（歯車）

大型ホブ盤で歯を創成する。大きなモジュールでは総形カッタでのミーリングを使うこともある。

- **設備**：[ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)、[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：—
- **管理ポイント**：歯形・歯すじ（研削取り代の均一）、ピッチ、ねじれ角

### OP50 浸炭焼入れ・焼戻し（熱処理）

竪型（ピット形）の大型浸炭炉で数十時間かけて浸炭し、油焼入れ・焼戻しを行う。大物ほど時間がかかり、ひずみも大きくなる。

- **設備**：[浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)、[金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)
- **管理ポイント**：有効硬化層深さ（モジュールに応じて1.5〜4mm前後）、表面硬さ（HRC58〜62前後）、焼入れひずみ（振れ・歯すじ）

### OP60 軸受部・基準面の仕上げ（研削）

焼入れ後に軸受部・はめあい部を研削し、歯面研削の基準をつくる。

- **設備**：[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：[インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)
- **管理ポイント**：軸受部の真円度・径、基準面の振れ

### OP70 歯面研削（歯車）

大型の成形（プロファイル）歯車研削盤で歯面を1歯ずつ研削し、騒音と歯当たりを良くするクラウニングや歯形修整を付ける。

- **設備**：[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：歯形・歯すじ誤差（高精度級、4〜6級前後）、修整量、研削焼け、歯面粗さ

### OP80 研削焼け・割れの検査（検査）

歯面を薄い酸で腐食させて色の違いで研削焼けを調べ（ナイタルエッチ）、磁粉探傷で歯元や歯面の割れを確かめる。

- **設備**：—
- **検査**：[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)、[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：研削焼けの有無、割れ、表面硬さ

### OP90 バランス修正・最終検査（検査）

回転体のアンバランスを測って修正し、最終の歯車精度を記録する。主要な検査は船級協会が立ち会う。

- **設備**：—
- **検査**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)、[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：残留アンバランス、検査成績書、船級立会の記録

## この部品で使う設備

加工・生産設備

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)

- [歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)

- [リングローリングミル](https://ygms3208.github.io/equipment/ring-rolling-mill/)

- [浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)

- [自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)

検査・測定・試験機

- [歯車測定機 ×2](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [硬さ試験機 ×2](https://ygms3208.github.io/equipment/hardness-tester/)

- [インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)

- [バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)

## 舶用減速機歯車の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[ホブ盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)[歯車研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)

---
出典：製造工程図鑑「舶用減速機歯車の製造工程」https://ygms3208.github.io/parts/marine-reduction-gear/（更新 2026-10-19、CC BY-NC 4.0）
