---
title: "ターボチャージャーの製造工程｜鋳造から切削まで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/turbocharger/
description: "ターボチャージャーは鋳造→接合→切削の流れでつくられる。全7工程の内容と、使う工作機械・検査機、翼の湯回りなどの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[エンジン](https://ygms3208.github.io/systems/engine/)

# ターボチャージャーの製造工程

ターボチャージャー

タービン：Ni基超合金（713C相当の鋳造合金）／コンプレッサ：アルミ合金／ハウジング：耐熱鋳鋼・高Si-Mo鋳鉄

（図：ターボチャージャーのイメージ（模式図））

- 工程：7
- 加工・生産設備：8
- 検査・測定：5
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

排気でタービンを回し、同軸のコンプレッサで吸気を過給する。毎分20万回転前後で回るため、バランス精度と耐熱性が鍵。

## 部位と断面

1. 1
**コンプレッサホイール**アルミ。吸気を圧縮する翼（5軸削り出し）
2. 2
**タービンホイール**Ni基超合金の精密鋳造。900℃級の排気で回る
3. 3
**センタハウジング**軸受と潤滑油路。軸受穴の同軸度
4. 4
**タービンハウジング**耐熱鋳鋼。排気の渦巻き流路
5. 5
**ウェイストゲート**過給圧を逃がす弁

## 7の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## ターボチャージャーの工程と設備

### OP10 タービンホイール精密鋳造（鋳造）

ワックス模型をセラミックで覆って鋳型をつくり、真空中でNi基超合金を鋳込む（ロストワックス）。

- **設備**：[精密鋳造設備（ロストワックス）](https://ygms3208.github.io/equipment/investment-casting-equipment/)
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)、[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)
- **管理ポイント**：翼の湯回り、内部欠陥、結晶粒

### OP20 タービン軸接合（接合）

タービンホイールと鋼製シャフトを摩擦圧接または電子ビーム溶接で接合する。

- **設備**：[摩擦圧接機](https://ygms3208.github.io/equipment/friction-welding-machine/)、[電子ビーム溶接機](https://ygms3208.github.io/equipment/electron-beam-welding-machine/)
- **検査**：—
- **管理ポイント**：接合強度、振れ

### OP30 コンプレッサホイール加工（切削）

アルミ鍛造ビレットから5軸加工で翼を削り出す（ミルドホイール）。量産では鋳造品もある。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：翼厚・翼形状、表面粗さ

### OP40 ハウジング鋳造・加工（鋳造）

タービンハウジングを砂型鋳造し、横形MCでフランジ・スクロール部を加工する。

- **設備**：[生型造型機（砂型造型ライン）](https://ygms3208.github.io/equipment/green-sand-molding-line/)、[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：—
- **管理ポイント**：鋳造欠陥、耐熱割れ

### OP50 センタハウジング加工（切削）

軸受穴と油路を加工する。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)
- **検査**：—
- **管理ポイント**：軸受穴の真円度・同軸度

### OP60 CHRA組立・高速バランス（検査）

回転体を組み立て、実回転域まで回してバランスを修正する（VSR）。

- **設備**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **検査**：—
- **管理ポイント**：高速域の振動、残留アンバランス

### OP70 最終組立・性能確認（検査）

ハウジングを組み付け、ウェイストゲートを調整する。

- **設備**：—
- **検査**：[ターボ性能試験装置](https://ygms3208.github.io/equipment/turbocharger-test-bench/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：ウェイストゲート作動、漏れ

## この部品で使う設備

加工・生産設備

- [横形マシニングセンタ ×2](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)

- [生型造型機（砂型造型ライン）](https://ygms3208.github.io/equipment/green-sand-molding-line/)

- [精密鋳造設備（ロストワックス）](https://ygms3208.github.io/equipment/investment-casting-equipment/)

- [電子ビーム溶接機](https://ygms3208.github.io/equipment/electron-beam-welding-machine/)

- [摩擦圧接機](https://ygms3208.github.io/equipment/friction-welding-machine/)

- [バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [ターボ性能試験装置](https://ygms3208.github.io/equipment/turbocharger-test-bench/)

## ターボチャージャーの加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)

---
出典：製造工程図鑑「ターボチャージャーの製造工程」https://ygms3208.github.io/parts/turbocharger/（更新 2026-10-19、CC BY-NC 4.0）
