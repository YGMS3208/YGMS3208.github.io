---
title: "アルミホイールの製造工程｜鋳造から切削まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/aluminum-wheel/
description: "アルミホイールは鋳造→熱処理→切削→塗装の流れでつくられる。全9工程の内容と、使う工作機械・検査機、水素量などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[タイヤ・ホイール](https://ygms3208.github.io/systems/tires-wheels/)

# アルミホイールの製造工程

アルミホイール

アルミ合金（AC4CH）

（図：アルミホイールのイメージ（模式図））

- 工程：9
- 加工・生産設備：9
- 検査・測定：6
- 搭載するパワートレイン ガソリン ×4 ディーゼル ×4 ハイブリッド ×4 軽 ×4 EV ×4

意匠部品であり、重要保安部品でもある。低圧鋳造→熱処理→旋削→塗装が一般的で、リムを圧延で薄くするフローフォーミングもある。

## 部位と断面

1. 1
**リム**タイヤがはまる部分。振れ・エア漏れ
2. 2
**スポーク（意匠面）**塗装＋ダイヤモンドカット
3. 3
**ハブ穴・PCD**ハブへの取付穴とボルト穴の配置
4. 4
**フランジ・ビードシート**タイヤのビードが当たる部分

## 9の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## アルミホイールの工程と設備

### OP10 溶解・溶湯処理（鋳造）

アルミを溶かし、脱ガスする。

- **設備**：[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)、[溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)
- **検査**：—
- **管理ポイント**：水素量、介在物

### OP20 低圧鋳造（鋳造）

下から溶湯を押し上げて金型に充填する。

- **設備**：[低圧鋳造機](https://ygms3208.github.io/equipment/low-pressure-casting-machine/)
- **検査**：—
- **管理ポイント**：引け巣（スポーク根元）、金型温度

### OP30 X線検査（検査）

全数を自動X線で検査する。

- **設備**：—
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)
- **管理ポイント**：引け巣、ガス欠陥

### OP40 熱処理（T6）（熱処理）

溶体化・時効で強度を出す。

- **設備**：[溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さ、ひずみ

### OP50 旋削（切削）

表・裏の2工程で旋削する。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：リム形状、振れ

### OP60 穴加工（切削）

ハブ穴、ボルト穴（PCD）、バルブ穴を加工する。

- **設備**：[立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)
- **検査**：—
- **管理ポイント**：PCD、穴位置

### OP70 リークテスト（検査）

リムの空気漏れを確認する。

- **設備**：—
- **検査**：[ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)
- **管理ポイント**：リーク量

### OP80 塗装・切削光輝（塗装）

粉体・液体塗装し、意匠面をダイヤモンドバイトで削り出して光らせる。

- **設備**：[粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)、[塗装ロボット](https://ygms3208.github.io/equipment/painting-robot/)、[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：塗膜、切削面の光沢

### OP90 最終検査（検査）

振れ・外観を確認し、抜取で強度試験を行う。

- **設備**：—
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)、[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)、[疲労・耐久試験機](https://ygms3208.github.io/equipment/fatigue-testing-machine/)
- **管理ポイント**：振れ、外観、強度

## この部品で使う設備

加工・生産設備

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)

- [低圧鋳造機](https://ygms3208.github.io/equipment/low-pressure-casting-machine/)

- [溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)

- [塗装ロボット](https://ygms3208.github.io/equipment/painting-robot/)

- [粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)

検査・測定・試験機

- [自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [疲労・耐久試験機](https://ygms3208.github.io/equipment/fatigue-testing-machine/)

## アルミホイールの加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[自動車の塗装とは](https://ygms3208.github.io/methods/painting/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[立形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-machining-center/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)

---
出典：製造工程図鑑「アルミホイールの製造工程」https://ygms3208.github.io/parts/aluminum-wheel/（更新 2026-10-19、CC BY-NC 4.0）
