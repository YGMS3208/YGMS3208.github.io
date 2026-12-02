---
title: "ブリスクの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/blisk/
description: "ジェットエンジンの圧縮機やファンで、ディスクと翼を一体にした回転部品。翼を差し込む構造より軽く、空気の漏れも少ない。チタン合金などの鍛造品から、5軸加工で厚さ1mm前後の翼を削り出し、全数の回転試験と非破壊検査で確かめる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[航空エンジン部品](https://ygms3208.github.io/systems/aero-engine-parts/)

# ブリスクの製造工程

ブリスク（一体翼車）

チタン合金（Ti-6Al-4V など）・ニッケル基合金

（図：ブリスク（一体翼車）のイメージ（模式図））

- 工程：7
- 加工・生産設備：6
- 検査・測定：7
- 業界 航空機・宇宙

ジェットエンジンの圧縮機やファンで、ディスクと翼を一体にした回転部品。翼を差し込む構造より軽く、空気の漏れも少ない。チタン合金などの鍛造品から、5軸加工で厚さ1mm前後の翼を削り出し、全数の回転試験と非破壊検査で確かめる。

## つくり方の勘どころ

- 翼の間の荒加工が時間を決める: 翼と翼の狭いすき間の材料を、5軸のプランジ（突き込み）やトロコイドで取り除く。全体の加工時間の半分以上になることがある。
- 薄い翼の仕上げ: 厚さ1mm前後、前縁・後縁の丸みは0.1mm単位。工具の側面で削る（フランク加工）か、ボールエンドミルで細かく削る。
- チタンは熱と工具: チタンは熱がこもりやすく、工具が摩耗しやすい。切削速度を抑え、高圧のクーラントで刃先を冷やす。
- 翼を後から付ける方法もある: 翼を別につくり、ディスクに線形摩擦接合（LFW）でつける方法も使われる。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## ブリスク（一体翼車）の工程と設備

### OP10 鍛造・熱処理（鍛造）

チタン合金の素材を型鍛造し、熱処理で組織と強さを整える。鍛造品は全数の超音波探傷で内部の欠陥を確かめる。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)、[真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：組織、内部欠陥

### OP20 ディスクの旋削（切削）

内径・端面・外周を旋削し、翼の加工の基準をつくる。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：基準面の振れ

### OP30 翼間の荒加工（切削）

翼と翼の間の材料を、5軸のプランジ加工やトロコイド加工で取り除く。工具の突出しが長くなるため、たわみとびびりを避ける経路にする。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：—
- **管理ポイント**：工具寿命、残し代の均一さ

### OP40 翼の仕上げ（切削）

翼面・前縁・後縁を仕上げる。薄い翼が振動しないよう、削る順番と支え（充填材）を工夫する。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：翼厚、前縁・後縁の形、面粗さ

### OP50 表面の仕上げ・ピーニング（表面処理）

加工の跡を研磨で整え、ショットピーニングで翼の付け根などに圧縮の残留応力をつくる。

- **設備**：[バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)、[ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：面粗さ、アルメン強度

### OP60 非破壊検査・計測（検査）

蛍光浸透探傷で表面の割れを全数確かめ、翼形を測って記録する。

- **設備**：—
- **検査**：[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)、[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)
- **管理ポイント**：割れの有無、翼形の公差

### OP70 バランス・回転試験（検査）

釣合いを取り、運転より高い回転数で回して、変形や割れが出ないことを確かめる。

- **設備**：—
- **検査**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)、[スピン試験装置](https://ygms3208.github.io/equipment/spin-test-rig/)
- **管理ポイント**：残留アンバランス、回転後の寸法

## この部品で使う設備

加工・生産設備

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [5軸マシニングセンタ ×2](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)

- [ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)

検査・測定・試験機

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [三次元測定機 ×2](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)

- [バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)

- [スピン試験装置](https://ygms3208.github.io/equipment/spin-test-rig/)

## ブリスク（一体翼車）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

---
出典：製造工程図鑑「ブリスクの製造工程」https://ygms3208.github.io/parts/blisk/（更新 2026-12-01、CC BY-NC 4.0）
