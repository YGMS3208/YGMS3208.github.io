---
title: "シリンダーヘッドの製造工程｜鋳造から切削まで11工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/cylinder-head/
description: "シリンダーヘッドは鋳造→熱処理→切削の流れでつくられる。全11工程の内容と、使う工作機械・検査機、中子強度などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[エンジン](https://ygms3208.github.io/systems/engine/)

# シリンダーヘッドの製造工程

シリンダーヘッド

アルミ合金（AC4B・AC2B等）

（図：シリンダーヘッドのイメージ（模式図））

- 工程：11
- 加工・生産設備：11
- 検査・測定：6
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

燃焼室、吸排気ポート、バルブ、カムシャフトを収める複雑な部品。ポートや水路を砂中子で形づくるため、低圧鋳造や重力鋳造が主流。

## 部位と断面

1. 1
**燃焼室・デッキ面**ブロックとの合わせ面。平面度管理
2. 2
**吸気ポート**砂中子で形づくる曲がった流路
3. 3
**バルブシート**焼結合金を圧入。シート当たり幅を管理
4. 4
**バルブガイド**シートと同軸に仕上げる（数μm）
5. 5
**カムジャーナル**カムシャフトの軸受。キャップと共加工
6. 6
**ウォータジャケット**燃焼室まわりを冷やす水路
7. 7
**点火プラグ穴**燃焼室中央へ通じるねじ穴

## 11の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## シリンダーヘッドの工程と設備

### OP10 中子造型（鋳造）

ウォータジャケット、吸排気ポート、油路の形を砂中子でつくる。

- **設備**：[中子造型機](https://ygms3208.github.io/equipment/core-shooter/)
- **検査**：—
- **管理ポイント**：中子強度、ガス発生量、寸法、組中子の位置

### OP20 鋳造（低圧・重力）（鋳造）

金型に砂中子を組み込み、低圧または重力で注湯する。燃焼室側を急冷して組織を細かくする。

- **設備**：[低圧鋳造機](https://ygms3208.github.io/equipment/low-pressure-casting-machine/)、[重力金型鋳造機](https://ygms3208.github.io/equipment/gravity-die-casting-machine/)
- **検査**：—
- **管理ポイント**：燃焼室まわりの組織（DAS）、ガス欠陥、湯回り不良

### OP30 砂落とし・湯口切断（鋳造）

中子砂を振動・加熱で落とし、湯口を切断する。

- **設備**：[砂落とし・湯口切断機](https://ygms3208.github.io/equipment/shakeout-degating-machine/)、[ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)
- **検査**：—
- **管理ポイント**：砂の残り（エンジン内の異物になる）

### OP40 熱処理（T6）（熱処理）

溶体化・焼入れ・時効で強度を出す。

- **設備**：[溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さ、ひずみ、焼入れ時の割れ

### OP50 鋳物検査（検査）

内部欠陥と水路の漏れを確認する。

- **設備**：—
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：鋳巣、水路の貫通

### OP60 機械加工（面・穴）（切削）

デッキ面、カバー面、ボルト穴、インジェクタ・プラグ穴を加工する。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：—
- **管理ポイント**：デッキ面の平面度、穴位置

### OP70 バルブシート・ガイド圧入（組立）

焼結合金のバルブシートとガイドを圧入または冷やしばめする。バルブシートをレーザで直接肉盛りする方式もある。

- **設備**：[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)、[レーザクラッド装置](https://ygms3208.github.io/equipment/laser-cladding-system/)
- **検査**：—
- **管理ポイント**：圧入荷重、脱落防止、シートの密着

### OP80 シート・ガイド仕上げ（切削）

バルブシート面とガイド穴を1本の複合工具で同時に仕上げ、同軸を出す。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)
- **管理ポイント**：シートとガイドの同軸度（数μm）、シート当たり幅

### OP90 カムジャーナル仕上げ（切削）

カムキャップと共加工でカムジャーナル穴を一直線に仕上げる。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：—
- **管理ポイント**：同軸度、真円度

### OP100 洗浄・リーク検査（検査）

洗浄後、水路・油路・燃焼室の漏れを確認する。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)、[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：清浄度、リーク量

### OP110 動弁サブ組立（組立）

バルブ、スプリング、リテーナ、コッターを組み付け、カムシャフトを載せる。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：コッターの外れ、バルブの着座

## この部品で使う設備

加工・生産設備

- [横形マシニングセンタ ×3](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [低圧鋳造機](https://ygms3208.github.io/equipment/low-pressure-casting-machine/)

- [重力金型鋳造機](https://ygms3208.github.io/equipment/gravity-die-casting-machine/)

- [中子造型機](https://ygms3208.github.io/equipment/core-shooter/)

- [砂落とし・湯口切断機](https://ygms3208.github.io/equipment/shakeout-degating-machine/)

- [ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)

- [溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [レーザクラッド装置](https://ygms3208.github.io/equipment/laser-cladding-system/)

- [圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

検査・測定・試験機

- [リークテスタ ×2](https://ygms3208.github.io/equipment/leak-tester/)

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

## シリンダーヘッドの加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)

---
出典：製造工程図鑑「シリンダーヘッドの製造工程」https://ygms3208.github.io/parts/cylinder-head/（更新 2026-10-19、CC BY-NC 4.0）
