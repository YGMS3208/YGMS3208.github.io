---
title: "CVTプーリの製造工程｜鍛造から研削まで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/cvt-pulley/
description: "CVTプーリは鍛造→切削→熱処理→研削の流れでつくられる。全7工程の内容と、使う工作機械・検査機、欠肉などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[駆動系](https://ygms3208.github.io/systems/drivetrain/)

# CVTプーリの製造工程

CVTプーリ

肌焼鋼（SCM420H等）

（図：CVTプーリのイメージ（模式図））

- 工程：7
- 加工・生産設備：7
- 検査・測定：3
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 ×2 EV

CVTで金属ベルトを挟む円すい面（シーブ）を持つ。シーブ面の形状と粗さがベルトの伝達効率と耐久性を決める。

## 部位と断面

1. 1
**シーブ面**ベルトを挟む円すい面。角度・粗さが伝達効率を決める
2. 2
**軸部**軸受部の径・振れ
3. 3
**ボールスプライン溝**可動シーブが軸方向に滑る溝

## 7の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## CVTプーリの工程と設備

### OP10 鍛造（鍛造）

軸と一体のシーブを熱間鍛造する。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：欠肉、メタルフロー

### OP20 旋削（切削）

シーブ面・軸部を旋削する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：取り代、振れ

### OP30 ボールスプライン溝加工（切削）

可動シーブが軸上を滑るためのボールスプライン溝を加工する。

- **設備**：[立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)
- **検査**：—
- **管理ポイント**：溝位置・形状

### OP40 浸炭焼入れ（熱処理）

表面を硬化させる。

- **設備**：[浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)
- **検査**：—
- **管理ポイント**：ひずみ、硬さ

### OP50 シーブ面・軸研削（研削）

シーブ面をアンギュラ研削し、軸部を仕上げる。

- **設備**：[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)
- **管理ポイント**：シーブ角度・振れ、研削焼け

### OP60 超仕上げ（研削）

ベルトとの接触面を仕上げ、表面粗さを制御する。

- **設備**：[超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：表面粗さ（摩擦係数に直結）

### OP70 組立・検査（検査）

固定シーブと可動シーブを組み、作動を確認する。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：作動抵抗

## この部品で使う設備

加工・生産設備

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

検査・測定・試験機

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

## CVTプーリの加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[立形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-machining-center/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「CVTプーリの製造工程」https://ygms3208.github.io/parts/cvt-pulley/（更新 2026-10-19、CC BY-NC 4.0）
