---
title: "大型歯車（一品生産）の製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/gear-large-one-off/
description: "製鉄の圧延機、セメントのミル、船舶の減速機、風力発電の増速機、大型の産業用減速機に使う、直径1〜4m級・モジュール10〜40級の大型歯車。注文ごとに1個〜数個を、数か月かけてつくる。素材・熱処理・研削のどこで失敗しても作り直しの損失が非常に大きいため、各工程で測り、確かめながら進める。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-06
updated: 2026-11-25
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[歯車](https://ygms3208.github.io/systems/gears/)

# 大型歯車（一品生産）の製造工程

大型歯車（一品生産）

肌焼鋼・調質鋼（Ni-Cr-Mo系の鍛鋼）

（図：大型歯車（一品生産）のイメージ（模式図））

- 工程：10
- 加工・生産設備：11
- 検査・測定：6
- 業界 機械要素・金型

製鉄の圧延機、セメントのミル、船舶の減速機、風力発電の増速機、大型の産業用減速機に使う、直径1〜4m級・モジュール10〜40級の大型歯車。注文ごとに1個〜数個を、数か月かけてつくる。素材・熱処理・研削のどこで失敗しても作り直しの損失が非常に大きいため、各工程で測り、確かめながら進める。

## つくり方の勘どころ

- 1個ずつ確かめながらつくる: 量産のように統計で保証できないため、素材の探傷、熱処理後の硬さ、研削後の歯形を、その1個について全部測って記録を残す。
- 熱処理ひずみが大きい: 大きく重い歯車は浸炭焼入れでの変形が大きい。歯切りの段階で研削の取り代を多めに残し、焼入れ後に基準面をつくり直してから歯面を研削する。
- 成形研削で仕上げる: 大きなモジュールの歯は、1歯ずつ砥石で削る成形研削が主流。1個の研削に数日かかることもある。
- 相手と合わせて確かめる: 最後は相手の歯車と組み合わせて歯当たり（歯面のどこが当たっているか）を見て、設計どおりの当たりかを確かめる。

[歯車の種類・モジュール・精度・加工法を基礎から読む（歯車の教科書）](https://ygms3208.github.io/machine-elements/gear-guide/)

## 10の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 大型歯車（一品生産）の工程と設備

### OP10 鍛造（リング圧延・自由鍛造）（鍛造）

歯車のリム（歯を切る外周部）はリング圧延で、ピニオン軸は鋼塊からの自由鍛造でつくる。大きなものは溶接構造のハブにリムを組み合わせることもある。

- **設備**：[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)、[リングローリングミル](https://ygms3208.github.io/equipment/ring-rolling-mill/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：鍛錬比、内部欠陥・偏析（浸炭の品質に影響）

### OP20 荒旋削（切削）

鍛造の黒皮を取り、内部の検査ができる形に削る。熱処理の前に形を近づけておくと、焼入れが均一に入りやすい。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)、[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：取り代の配分、探傷できる面の確保

### OP30 焼ならし・調質（熱処理）

組織を細かくそろえ、芯の強さを決める。浸炭しない歯車は、焼入れ焼戻し（調質）で必要な硬さにする。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さのばらつき、組織

### OP40 中仕上げ旋削（切削）

歯切りの基準となる内径・端面・外径を仕上げる。研削で使う基準面の位置もここで決める。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：内径と端面の直角度、歯先円の振れ

### OP50 歯切り（歯車）

大型ホブ盤で歯を削る。モジュールが非常に大きい歯は、歯溝の形をした工具で1歯ずつ削る成形歯切りも使う。焼入れ後の研削の取り代を残しておく。

- **設備**：[ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)、[ギヤシェーパ（歯車形削り盤）](https://ygms3208.github.io/equipment/gear-shaping-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：研削取り代（片側0.3〜0.6mm程度の目安）、ホブの摩耗（1個の加工が長い）

### OP60 浸炭焼入れ・焼戻し（熱処理）

竪型（ピット形）の大型浸炭炉で数十時間かけて浸炭し、焼入れ・焼戻しを行う。同じ炉に試験片を入れて、硬さと硬化層の深さを確かめる。

- **設備**：[浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)、[金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)
- **管理ポイント**：有効硬化層深さ（大モジュールでは数mm）、熱処理ひずみ

### OP70 基準面のつくり直し（切削）

焼入れで動いた内径・端面を硬い状態のまま削り直し、歯面研削の基準を新しくつくる。軸ものは円筒研削で軸受部を仕上げる。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)、[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：—
- **管理ポイント**：歯面の取り代が均一になる芯の取り方、基準面の振れ

### OP80 歯面研削（成形研削）（歯車）

歯溝の形にドレスした砥石で1歯ずつ研削する。機上で歯形を測りながら、取り代の偏りと修整（クラウニング・歯形修整）を確かめて仕上げる。

- **設備**：[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：研削焼け、取り代の偏り（片当たり）、精度等級

### OP90 非破壊検査（検査）

研削焼けを酸で腐食させて調べ（ナイタルエッチング）、表面の割れを磁粉探傷で調べる。

- **設備**：—
- **検査**：[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)、[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：研削焼けの有無、割れ

### OP100 歯当たり確認・最終検査（検査）

相手の歯車と組み合わせ、歯面に塗った光明丹（赤い塗料）の付き方で歯当たりを確かめる。測定記録とあわせて検査成績書にまとめる。

- **設備**：—
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)、[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：歯当たりの位置と大きさ、検査記録の完全さ

## この部品で使う設備

加工・生産設備

- [自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)

- [リングローリングミル](https://ygms3208.github.io/equipment/ring-rolling-mill/)

- [立形旋盤 ×3](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)

- [ギヤシェーパ（歯車形削り盤）](https://ygms3208.github.io/equipment/gear-shaping-machine/)

- [浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)

検査・測定・試験機

- [超音波探傷装置 ×2](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [硬さ試験機 ×3](https://ygms3208.github.io/equipment/hardness-tester/)

- [歯車測定機 ×3](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

## 大型歯車（一品生産）の加工法と工作機械を詳しく

[歯車の教科書](https://ygms3208.github.io/machine-elements/gear-guide/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[ホブ盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)[歯車研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

## かみ合いを3Dで見る

図をドラッグすると向きを変えられます。歯の形と、ピッチ円（点線）どうしがすべらずに転がる様子を、好きな角度から確かめてください。

---
出典：製造工程図鑑「大型歯車（一品生産）の製造工程」https://ygms3208.github.io/parts/gear-large-one-off/（更新 2026-11-25、CC BY-NC 4.0）
