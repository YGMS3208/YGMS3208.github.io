---
title: "中速機関ピストン（組立式）の製造工程｜鍛造から切削まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/medium-speed-engine-piston/
description: "中速機関ピストン（組立式）は鍛造→熱処理→鋳造→切削→…の流れでつくられる。全9工程の内容と、使う工作機械・検査機、鍛流線などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用4ストローク中速機関](https://ygms3208.github.io/systems/marine-medium-speed-engine/)

# 中速機関ピストン（組立式）の製造工程

中速機関ピストン（組立式）

クラウン：鍛鋼（Cr-Mo鋼）／スカート：ダクタイル鋳鉄・鍛造アルミ合金

（図：中速機関ピストン（組立式）のイメージ（模式図））

- 工程：9
- 加工・生産設備：11
- 検査・測定：4
- 業界 舶用エンジン

燃焼圧を受けて往復する直径200〜600mm級のピストン。高温・高圧を受ける頂部（クラウン）を鍛鋼でつくり、ピストンピンを受けるスカートとボルトで結合する組立式が多い（鋼の一体形もある）。クラウンの内側には冷却油の通路があり、油が揺れながらクラウンを冷やす。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 中速機関ピストン（組立式）の工程と設備

### OP10 クラウンの鍛造（鍛造）

鋼材を加熱して型鍛造し、クラウンの素形をつくる。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：鍛流線、欠肉、鍛造割れ

### OP20 調質・探傷（熱処理）

焼入れ焼戻しで強さとねばさを出し、超音波で内部欠陥がないことを確かめる。

- **設備**：[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：硬さ、内部欠陥、焼入れひずみ

### OP30 スカートの鋳造（鋳造）

スカートはダクタイル鋳鉄を砂型で鋳造する（アルミ合金の鍛造品を使う機種もある）。

- **設備**：[生型造型機（砂型造型ライン）](https://ygms3208.github.io/equipment/green-sand-molding-line/)、[溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)
- **検査**：—
- **管理ポイント**：球状化率、引け巣、ピンボス部の健全性

### OP40 クラウンの旋削・冷却通路の加工（切削）

頂部の形状と外周を旋削し、下側から環状の冷却通路と冷却油の穴を加工する。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)、[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：冷却通路の形と肉厚、頂部の形状、油穴の位置

### OP50 リング溝の加工（切削）

ピストンリングがはまる溝を精密に旋削する。溝の側面の平行度と粗さがリングの密着を左右する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：溝幅、溝側面の平行度と粗さ、溝底径

### OP60 リング溝の硬化（表面処理）

摩耗を防ぐため、上側のリング溝の側面を高周波焼入れしたり、硬質クロムめっきをしたりする。

- **設備**：[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)、[めっき設備](https://ygms3208.github.io/equipment/plating-line/)
- **検査**：—
- **管理ポイント**：硬化層深さ、めっき厚さ、溝寸法の変化

### OP70 スカートのピン穴・外周の加工（切削）

ピンボスの穴を精密に中ぐりし、外周を熱膨張を見込んだ樽形（必要に応じてだ円）に仕上げ旋削する。

- **設備**：[ファインボーリング機](https://ygms3208.github.io/equipment/fine-boring-machine/)、[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：ピン穴の径と真円度、ピン穴と外周の直角度、外周プロファイル

### OP80 組立・締結（組立）

クラウンとスカートを合わせ、ボルトを角度法や油圧で締めて結合する。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)、[油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)
- **検査**：—
- **管理ポイント**：ボルト軸力（伸び）、合わせ面の当たり、冷却油の通路のつながり

### OP90 検査・重量合わせ（検査）

寸法と重量を測り、クラウンの表面割れを確かめ、機関1台分の重量をそろえる。

- **設備**：—
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[重量測定・選別機](https://ygms3208.github.io/equipment/weight-sorting-machine/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：寸法記録、重量差、表面割れ

## この部品で使う設備

加工・生産設備

- [NC旋盤 ×3](https://ygms3208.github.io/equipment/cnc-lathe/)

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [ファインボーリング機](https://ygms3208.github.io/equipment/fine-boring-machine/)

- [溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)

- [生型造型機（砂型造型ライン）](https://ygms3208.github.io/equipment/green-sand-molding-line/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [重量測定・選別機](https://ygms3208.github.io/equipment/weight-sorting-machine/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

## 中速機関ピストン（組立式）の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[鋳造とは](https://ygms3208.github.io/methods/casting/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)

---
出典：製造工程図鑑「中速機関ピストン（組立式）の製造工程」https://ygms3208.github.io/parts/medium-speed-engine-piston/（更新 2026-10-19、CC BY-NC 4.0）
