---
title: "変速機シャフトの製造工程｜鍛造から研削まで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/transmission-shaft/
description: "変速機シャフトは鍛造→切削→歯切り→熱処理→…の流れでつくられる。全7工程の内容と、使う工作機械・検査機、寸法などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[駆動系](https://ygms3208.github.io/systems/drivetrain/)

# 変速機シャフトの製造工程

変速機シャフト

肌焼鋼・機械構造用鋼（SCM420H・S45C）

（図：変速機シャフトのイメージ（模式図））

- 工程：7
- 加工・生産設備：9
- 検査・測定：4
- 搭載するパワートレイン ガソリン ×3 ディーゼル ×3 ハイブリッド ×2 軽 ×2 EV

インプット・アウトプット・カウンタシャフトなど。スプラインを転造でつくり、ギヤを一体で持つ場合は歯切りも行う。

## 部位と断面

1. 1
**スプライン**転造で成形。ギヤ・クラッチと結合
2. 2
**一体ギヤ**軸と一体の歯車。ホブ切り→研削
3. 3
**軸受部**玉軸受・針状ころが付く。径公差数μm
4. 4
**段付き端面**ギヤ・軸受の位置決め面
5. 5
**油穴**軸心からギヤへの潤滑油路

## 7の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## 変速機シャフトの工程と設備

### OP10 冷間鍛造（押出し）（鍛造）

段付き形状を冷間鍛造で押し出し、取り代を減らす。

- **設備**：[冷間鍛造プレス](https://ygms3208.github.io/equipment/cold-forging-press/)
- **検査**：—
- **管理ポイント**：寸法、割れ、潤滑皮膜

### OP20 旋削・センタ穴（切削）

外径・端面・溝を旋削し、センタ穴を加工する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：同軸度、振れ

### OP30 スプライン転造（鍛造）

ラックまたは丸ダイスでスプラインを転造する。切削より強度が高い。

- **設備**：[転造盤](https://ygms3208.github.io/equipment/form-rolling-machine/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)
- **管理ポイント**：オーバーピン寸法、歯すじ

### OP40 歯切り（一体ギヤ部）（歯車）

一体ギヤをホブ切りする。

- **設備**：[ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)
- **検査**：—
- **管理ポイント**：歯形・歯すじ

### OP50 熱処理（熱処理）

浸炭焼入れまたは高周波焼入れで表面を硬化させる。

- **設備**：[浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)、[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬化層深さ、曲がり

### OP60 研削（研削）

軸受部・端面をアンギュラ研削し、歯面を研削する。

- **設備**：[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)、[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)
- **検査**：[インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)
- **管理ポイント**：軸受部径（数μm）、振れ

### OP70 油穴・最終検査（検査）

潤滑用の油穴をあけ、洗浄後に形状を測定する。

- **設備**：[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)
- **検査**：[シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)
- **管理ポイント**：振れ、清浄度

## この部品で使う設備

加工・生産設備

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)

- [歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)

- [転造盤](https://ygms3208.github.io/equipment/form-rolling-machine/)

- [冷間鍛造プレス](https://ygms3208.github.io/equipment/cold-forging-press/)

- [浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

検査・測定・試験機

- [自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)

- [シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

## 変速機シャフトの加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[ホブ盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)[歯車研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)

---
出典：製造工程図鑑「変速機シャフトの製造工程」https://ygms3208.github.io/parts/transmission-shaft/（更新 2026-10-19、CC BY-NC 4.0）
