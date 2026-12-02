---
title: "電池モジュール・パックの製造工程｜接合など8工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/battery-pack/
description: "電池モジュール・パックは接合の流れでつくられる。全8工程の内容と、使う工作機械・検査機、電圧ばらつきなどの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[電動化ユニット](https://ygms3208.github.io/systems/electrified-powertrain/)

# 電池モジュール・パックの製造工程

電池モジュール・パック

セル・アルミ押出材またはダイカスト・鋼板

（図：電池モジュール・パックのイメージ（模式図））

- 工程：8
- 加工・生産設備：8
- 検査・測定：5
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

セルを数十〜数百個つなぎ、冷却・監視・保護の機能を持たせて車体床下に積む。高電圧の安全と気密が最優先。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 電池モジュール・パックの工程と設備

### OP10 セル受入検査（検査）

セルの外観と電圧を確認する。

- **設備**：—
- **検査**：[電池特性測定器](https://ygms3208.github.io/equipment/battery-cell-tester/)、[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：電圧ばらつき

### OP20 セル積層・拘束（組立）

セルを並べて接着し、エンドプレートで拘束する（モジュール）。セルを直接パックに入れるCTP構造もある。

- **設備**：[ハンドリングロボット](https://ygms3208.github.io/equipment/material-handling-robot/)、[シーラー・接着剤塗布装置](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)、[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：拘束荷重、位置

### OP30 バスバー溶接（接合）

セルの端子をバスバーでつなぐ。レーザ溶接が主流。

- **設備**：[レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)、[電池特性測定器](https://ygms3208.github.io/equipment/battery-cell-tester/)
- **管理ポイント**：溶込み、接続抵抗

### OP40 電圧監視基板・配線（組立）

電圧・温度を監視する基板と配線をつなぐ。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：誤配線

### OP50 パックケース製作（接合）

アルミ押出材を摩擦攪拌接合で組むか、大型ダイカストや鋼板プレスでつくる。

- **設備**：[摩擦攪拌接合機（FSW）](https://ygms3208.github.io/equipment/friction-stir-welding-machine/)、[ダイカストマシン](https://ygms3208.github.io/equipment/die-casting-machine/)
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：平面度、気密

### OP60 冷却プレート（接合）

冷却水路を持つプレートをろう付けでつくる。

- **設備**：[ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)
- **検査**：—
- **管理ポイント**：水路の漏れ

### OP70 パック組立（組立）

モジュール、冷却プレート、ジャンクションボックス、BMSを組み、蓋を締める。

- **設備**：[シーラー・接着剤塗布装置](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)、[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：締付けトルク、放熱材の塗布量

### OP80 気密・EOL試験（検査）

気密、絶縁・耐圧、BMSの機能を全数確認する。

- **設備**：—
- **検査**：[ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)、[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)、[電池特性測定器](https://ygms3208.github.io/equipment/battery-cell-tester/)
- **管理ポイント**：気密、絶縁、機能

## この部品で使う設備

加工・生産設備

- [シーラー・接着剤塗布装置 ×2](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)

- [専用組立機 ×2](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [ダイカストマシン](https://ygms3208.github.io/equipment/die-casting-machine/)

- [ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)

- [レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)

- [摩擦攪拌接合機（FSW）](https://ygms3208.github.io/equipment/friction-stir-welding-machine/)

- [ハンドリングロボット](https://ygms3208.github.io/equipment/material-handling-robot/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

検査・測定・試験機

- [電池特性測定器 ×3](https://ygms3208.github.io/equipment/battery-cell-tester/)

- [画像検査装置 ×2](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

## 電池モジュール・パックの加工法と工作機械を詳しく

[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[ロボットによるワーク着脱の構造と仕組み](https://ygms3208.github.io/machine-tools/automation/robot-loading/)

---
出典：製造工程図鑑「電池モジュール・パックの製造工程」https://ygms3208.github.io/parts/battery-pack/（更新 2026-10-19、CC BY-NC 4.0）
