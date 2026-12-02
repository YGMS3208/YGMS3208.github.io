---
title: "組立工場の製造工程｜7工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/final-assembly/
description: "組立工場はドア取り外し・ドアサブ組立→トリムライン→ガラス装着の流れでつくられる。全7工程の内容と、使う工作機械・検査機、同一車体への戻し（塗装色の一致）などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[完成車工場](https://ygms3208.github.io/systems/vehicle-assembly/)

# 組立工場の製造工程

組立工場

塗装ボデー＋ユニット・モジュール部品（約3,000点）

（図：組立工場のイメージ（模式図））

- 工程：7
- 加工・生産設備：6
- 検査・測定：3
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

1台約3万点といわれる部品を、サプライヤーでユニット・モジュールにまとめた約3,000点の形で組み付ける。トリム、シャシー、ファイナルの3ラインで全長1km前後。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 組立工場の工程と設備

### OP10 ドア取り外し・ドアサブ組立（組立）

作業性のために塗装後すぐドアを外し、別ラインでウインドウレギュレータ・スピーカ・トリムを組み付ける。最後に同じ車体へ戻す。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)、[組立コンベヤ](https://ygms3208.github.io/equipment/assembly-conveyor/)
- **検査**：—
- **管理ポイント**：同一車体への戻し（塗装色の一致）、ドアの傷

### OP20 トリムライン（組立）

ワイヤハーネス配索、防音材、ヘッドライニング、コックピットモジュール、ガラスなど車内側の部品を組む。

- **設備**：[組立コンベヤ](https://ygms3208.github.io/equipment/assembly-conveyor/)、[ハンドリングロボット](https://ygms3208.github.io/equipment/material-handling-robot/)、[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：コネクタ半嵌合、締付けトルク、部品の誤組付け、内装の傷

### OP30 ガラス装着（組立）

フロント・リアガラスにウレタン接着剤を塗り、ロボットで車体に直接接着する（ダイレクトグレージング）。

- **設備**：[シーラー・接着剤塗布装置](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)、[ハンドリングロボット](https://ygms3208.github.io/equipment/material-handling-robot/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：ビード形状・切れ、位置ずれ、水漏れ

### OP40 シャシーライン：ドッキング（組立）

エンジン（またはe-Axle・電池パック）、サスペンション、燃料タンクを台車に載せて車体の下から一度に搭載し、多軸で締結する。

- **設備**：[AGV・搬送装置](https://ygms3208.github.io/equipment/agv-material-handling/)、[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：締付けトルク・角度のトレーサビリティ、搭載位置、干渉

### OP50 配管・排気・タイヤ取付（組立）

ブレーキ配管、排気系、プロペラシャフト、タイヤを取り付ける。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)、[ハンドリングロボット](https://ygms3208.github.io/equipment/material-handling-robot/)
- **検査**：—
- **管理ポイント**：ハブナットのトルク、配管の接続・干渉

### OP60 ファイナルライン：シート・液類充填（組立）

シート、バンパーを付け、冷却水・ブレーキ液・冷媒・ウォッシャー液・燃料を真空引きのうえ充填する。

- **設備**：[液体充填装置](https://ygms3208.github.io/equipment/fluid-filling-machine/)、[ハンドリングロボット](https://ygms3208.github.io/equipment/material-handling-robot/)
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：充填量、エア混入、配管の漏れ

### OP70 ドア再装着・最終組付け（組立）

外していたドアを戻し、建付けを調整して内外装の最終部品を付ける。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：[隙間・段差計測装置](https://ygms3208.github.io/equipment/gap-flush-measuring-system/)
- **管理ポイント**：建付け、ドア開閉力、ウェザーストリップの密着

## この部品で使う設備

加工・生産設備

- [ナットランナー ×5](https://ygms3208.github.io/equipment/nutrunner/)

- [ハンドリングロボット ×4](https://ygms3208.github.io/equipment/material-handling-robot/)

- [組立コンベヤ ×2](https://ygms3208.github.io/equipment/assembly-conveyor/)

- [シーラー・接着剤塗布装置](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)

- [AGV・搬送装置](https://ygms3208.github.io/equipment/agv-material-handling/)

- [液体充填装置](https://ygms3208.github.io/equipment/fluid-filling-machine/)

検査・測定・試験機

- [画像検査装置 ×2](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [隙間・段差計測装置](https://ygms3208.github.io/equipment/gap-flush-measuring-system/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

## 組立工場の加工法と工作機械を詳しく

[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[ロボットによるワーク着脱の構造と仕組み](https://ygms3208.github.io/machine-tools/automation/robot-loading/)

---
出典：製造工程図鑑「組立工場の製造工程」https://ygms3208.github.io/parts/final-assembly/（更新 2026-10-19、CC BY-NC 4.0）
