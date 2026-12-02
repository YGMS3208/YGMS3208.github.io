---
title: "変速機ギヤの製造工程｜鍛造から研削まで12工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/transmission-gear/
description: "変速機ギヤは鍛造→熱処理→切削→歯切り→…の流れでつくられる。全12工程の内容と、使う工作機械・検査機、欠肉などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-11-25
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[駆動系](https://ygms3208.github.io/systems/drivetrain/)

# 変速機ギヤの製造工程

変速機ギヤ

肌焼鋼（SCr420H・SCM420H・SNCM系）

（図：変速機ギヤのイメージ（模式図））

- 工程：12
- 加工・生産設備：17
- 検査・測定：8
- 搭載するパワートレイン ガソリン ×10 ディーゼル ×10 ハイブリッド ×4 軽 ×4 EV

AT・DCT・MT・HEV用トランスアクスルのギヤ。浸炭焼入れで表面を硬く芯を粘り強くし、歯面を研削やホーニングで仕上げる。近年はNVH（ギヤノイズ）対策で研削仕上げが増えている。

## 部位と断面

1. 1
**歯（歯面）**はすば歯。歯形・歯すじ誤差はJIS N4〜5級、研削・ホーニング仕上げ
2. 2
**歯底・歯元**曲げ疲労の起点。浸炭＋ショットピーニングで強化
3. 3
**内径スプライン**シャフトと結合。オーバーピン寸法を管理
4. 4
**端面**歯切り・研削の基準面。振れを管理
5. 5
**浸炭硬化層**有効硬化層0.6〜1.0mm、表面HRC58〜62

## かみ合いを3Dで見る

図をドラッグすると向きを変えられます。歯の形と、ピッチ円（点線）どうしがすべらずに転がる様子を、好きな角度から確かめてください。

## 12の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## 変速機ギヤの工程と設備

### OP10 鍛造（鍛造）

棒鋼を加熱し、ギヤブランクに鍛造する。小径品は冷間・温間鍛造も使う。

- **設備**：[誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)、[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：欠肉、重量ばらつき、スケール

### OP20 等温焼鈍（熱処理）

被削性を上げ、後の浸炭焼入れでのひずみばらつきを減らすために組織を整える。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さ・組織の均一性

### OP30 旋削（ブランク加工）（切削）

内径・端面・外径を旋削し、歯切りの基準をつくる。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)
- **管理ポイント**：端面振れ（歯切りの基準）、内径

### OP40 歯切り（ホブ切り）（歯車）

ホブを回転させて歯を創成する。段付きギヤや内歯はシェーパやスカイビングで加工する。

- **設備**：[ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)、[ギヤシェーパ（歯車形削り盤）](https://ygms3208.github.io/equipment/gear-shaping-machine/)、[ギヤスカイビング盤](https://ygms3208.github.io/equipment/gear-skiving-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：歯形・歯すじ誤差、ピッチ誤差、工具寿命

### OP50 面取り・バリ取り（歯車）

歯端のエッジを面取りし、バリを除く。浸炭時の角の過剰浸炭や打痕を防ぐ。

- **設備**：[歯車面取り・バリ取り機](https://ygms3208.github.io/equipment/gear-chamfering-machine/)
- **検査**：—
- **管理ポイント**：面取り量、2次バリ

### OP60 シェービング（歯車）

熱処理前に歯面を削って仕上げ、クラウニングを付ける。熱処理ひずみを見込んだ形状にする。

- **設備**：[シェービング盤](https://ygms3208.github.io/equipment/gear-shaving-machine/)
- **検査**：[歯車かみあい試験機](https://ygms3208.github.io/equipment/gear-rolling-tester/)
- **管理ポイント**：歯形・クラウニング、熱処理ひずみの見込み

### OP70 スプライン加工（切削）

内径スプラインをブローチで加工する。

- **設備**：[ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)
- **検査**：—
- **管理ポイント**：オーバーピン寸法、ねじれ

### OP80 浸炭焼入れ・焼戻し（熱処理）

930℃前後で表面に炭素を拡散させて焼入れし、焼戻しで靱性を戻す。低ひずみが必要な部品は真空浸炭やプレスクエンチを使う。

- **設備**：[浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)、[真空浸炭炉](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)、[金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)
- **管理ポイント**：有効硬化層深さ（0.6〜1.0mm前後）、表面硬さ（HRC58〜62）、熱処理ひずみ

### OP90 ショットピーニング（表面処理）

歯元に硬い投射材を打ち付けて圧縮残留応力を与え、曲げ疲労強度を上げる。

- **設備**：[ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)
- **検査**：[X線残留応力測定装置](https://ygms3208.github.io/equipment/x-ray-residual-stress-analyzer/)
- **管理ポイント**：圧縮残留応力、カバレージ、アークハイト

### OP100 内径・端面研削（研削）

歯面を基準（ピッチ円チャック）にして内径と端面を研削する。

- **設備**：[内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)
- **検査**：[インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)
- **管理ポイント**：内径と歯面の同軸度、端面振れ

### OP110 歯面仕上げ（歯車研削・ギヤホーニング）（歯車）

焼入れ後の歯面をねじ状砥石で連続創成研削するか、内歯砥石でホーニングする。修整（クラウニング・歯形修整）で騒音を抑える。

- **設備**：[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)、[ギヤホーニング盤](https://ygms3208.github.io/equipment/gear-honing-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：歯形・歯すじ誤差（JIS N4〜5級）、歯面のうねり（騒音次数）、研削焼け

### OP120 洗浄・最終検査（検査）

洗浄後、かみあい試験で騒音・打痕を全数確認する。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[歯車かみあい試験機](https://ygms3208.github.io/equipment/gear-rolling-tester/)、[渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)
- **管理ポイント**：打痕、かみあい誤差、研削焼け

## この部品で使う設備

加工・生産設備

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)

- [ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)

- [ギヤシェーパ（歯車形削り盤）](https://ygms3208.github.io/equipment/gear-shaping-machine/)

- [ギヤスカイビング盤](https://ygms3208.github.io/equipment/gear-skiving-machine/)

- [歯車面取り・バリ取り機](https://ygms3208.github.io/equipment/gear-chamfering-machine/)

- [シェービング盤](https://ygms3208.github.io/equipment/gear-shaving-machine/)

- [歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)

- [ギヤホーニング盤](https://ygms3208.github.io/equipment/gear-honing-machine/)

- [ブローチ盤](https://ygms3208.github.io/equipment/broaching-machine/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)

- [浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)

- [真空浸炭炉](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)

検査・測定・試験機

- [歯車測定機 ×2](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [歯車かみあい試験機 ×2](https://ygms3208.github.io/equipment/gear-rolling-tester/)

- [硬さ試験機 ×2](https://ygms3208.github.io/equipment/hardness-tester/)

- [自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)

- [渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)

- [金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)

- [X線残留応力測定装置](https://ygms3208.github.io/equipment/x-ray-residual-stress-analyzer/)

## 変速機ギヤの加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[ホブ盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)[ギヤスカイビング盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-skiving-machine/)[内面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/internal-grinder/)[歯車研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)

---
出典：製造工程図鑑「変速機ギヤの製造工程」https://ygms3208.github.io/parts/transmission-gear/（更新 2026-11-25、CC BY-NC 4.0）
