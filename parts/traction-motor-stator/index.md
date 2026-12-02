---
title: "駆動モータ ステータの製造工程｜プレスから表面処理まで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/traction-motor-stator/
description: "駆動モータステータはプレス→巻線→接合→表面処理の流れでつくられる。全7工程の内容と、使う工作機械・検査機、バリ高さ（鉄損に影響）などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[電動化ユニット](https://ygms3208.github.io/systems/electrified-powertrain/)

# 駆動モータ ステータの製造工程

駆動モータ ステータ

無方向性電磁鋼板（0.2〜0.3mm）・平角銅線（エナメル被覆）

（図：駆動モータ ステータのイメージ（模式図））

- 工程：7
- 加工・生産設備：8
- 検査・測定：2
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド ×2 軽 EV

電磁鋼板を積層したコアに銅線を巻いたもの。平角線をU字に曲げて挿入する「ヘアピン巻線」で銅の占積率を高めるのが主流。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 駆動モータ ステータの工程と設備

### OP10 電磁鋼板打抜き・積層（プレス）

高速プレスの順送金型で薄い電磁鋼板を打ち抜き、型内でかしめ積層または接着積層する。

- **設備**：[高速プレス](https://ygms3208.github.io/equipment/high-speed-press/)、[プレス金型](https://ygms3208.github.io/equipment/stamping-die/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：バリ高さ（鉄損に影響）、積厚、形状精度

### OP20 絶縁紙挿入（巻線）

スロットに絶縁紙を差し込む。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：挿入位置、破れ

### OP30 ヘアピン成形（巻線）

平角線を切断し、端部の被膜をレーザで剥いで、U字に成形する。

- **設備**：[ヘアピン巻線設備](https://ygms3208.github.io/equipment/hairpin-winding-line/)、[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)
- **検査**：—
- **管理ポイント**：被膜の傷、形状

### OP40 挿入・ツイスト（巻線）

ヘアピンをまとめてスロットに挿入し、端部をねじって隣の線と合わせる。丸線の場合は巻線機で巻く。

- **設備**：[ヘアピン巻線設備](https://ygms3208.github.io/equipment/hairpin-winding-line/)、[巻線機](https://ygms3208.github.io/equipment/coil-winding-machine/)
- **検査**：—
- **管理ポイント**：被膜の損傷、位置

### OP50 端末溶接（接合）

数百か所の線端をレーザで溶接する。

- **設備**：[レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：溶接部の形状・ブローホール、抵抗

### OP60 ワニス含浸・絶縁（表面処理）

樹脂を含浸・硬化させ、巻線を固定・絶縁する。

- **設備**：[含浸装置](https://ygms3208.github.io/equipment/vacuum-impregnation-system/)
- **検査**：—
- **管理ポイント**：含浸率、硬化

### OP70 電気検査（検査）

絶縁抵抗・耐電圧・部分放電・インパルス試験で巻線の不良を確認する。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：絶縁不良、相間抵抗のばらつき

## この部品で使う設備

加工・生産設備

- [ヘアピン巻線設備 ×2](https://ygms3208.github.io/equipment/hairpin-winding-line/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [高速プレス](https://ygms3208.github.io/equipment/high-speed-press/)

- [プレス金型](https://ygms3208.github.io/equipment/stamping-die/)

- [含浸装置](https://ygms3208.github.io/equipment/vacuum-impregnation-system/)

- [レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [巻線機](https://ygms3208.github.io/equipment/coil-winding-machine/)

検査・測定・試験機

- [画像検査装置 ×2](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

## 駆動モータ ステータの加工法と工作機械を詳しく

[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[モータの巻線（ヘアピン巻線）とは](https://ygms3208.github.io/methods/coil-winding/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)

---
出典：製造工程図鑑「駆動モータ ステータの製造工程」https://ygms3208.github.io/parts/traction-motor-stator/（更新 2026-10-19、CC BY-NC 4.0）
