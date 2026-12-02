---
title: "ガスエンジン発電設備 組立・試験の製造工程｜実装など7工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/
description: "ガスエンジン発電設備組立・試験は実装の流れでつくられる。全7工程の内容と、使う工作機械・検査機、ボルト軸力などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[ガスタービン・ガスエンジン発電](https://ygms3208.github.io/systems/gas-turbine-gas-engine-power/)

# ガスエンジン発電設備 組立・試験の製造工程

ガスエンジン発電設備 組立・試験

エンジン本体・副室・点火系・ガストレイン・同期発電機・共通台床

（図：ガスエンジン発電設備 組立・試験のイメージ（模式図））

- 工程：7
- 加工・生産設備：4
- 検査・測定：8
- 業界 データセンター向け非常用発電

発電用ガスエンジンを組み立て、燃料ガス系統（ガストレイン）、点火系、ノッキングの監視装置を組み込み、発電機と結合して試運転する。エンジン本体の部品はディーゼル機関と共通のものが多いが、点火プラグ・副室・ガス供給弁、圧縮比を下げたピストンなどが異なる。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## ガスエンジン発電設備 組立・試験の工程と設備

### OP10 エンジン本体の組立（組立）

ブロックにクランク軸・ピストン・シリンダヘッドを組む。工程はディーゼル機関とほぼ同じで、シリンダヘッドには点火プラグ用のスリーブを組み込む。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)、[油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)、[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：ボルト軸力、プラグ穴のシール、締付けの順序

### OP20 副室・ガス供給弁の取付け（組立）

副室をシリンダヘッドに、ガス供給弁を吸気管に取り付け、気筒ごとのガス配管をつなぐ。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：副室の当たり面（ガス漏れ）、締付けトルク、配管の漏れ

### OP30 点火系の組付け（電子）

各気筒に点火プラグと点火コイルを付け、点火時期を制御する点火制御装置と配線する。プラグは高温・高圧で電極が減るため、イリジウムや白金の電極を使う産業用を定期的に交換する。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：[導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)
- **管理ポイント**：プラグのすき間（ギャップ）、締付けトルク、配線の取り違え

### OP40 ノッキング・燃焼監視の組付け（電子）

気筒ごとにノッキングセンサ（加速度センサ）や燃焼圧センサを付ける。制御装置が気筒ごとに点火時期や燃料量を調整し、ノッキング（異常燃焼）と失火の間の範囲で運転できるようにする。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：センサの取付けトルク（感度に影響）、気筒番号の対応、配線

### OP50 ガストレインの組立（組立）

燃料ガスの遮断弁（二重）、調圧器、流量調整弁、フィルタ、漏れ検知の装置を配管にまとめる。配管の溶接部と全体の気密を確かめる。

- **設備**：[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：漏れ量、遮断弁の作動、配管内の清浄度

### OP60 発電機との結合・パッケージ（組立）

共通台床の上で同期発電機と結合して軸の芯を合わせ、冷却系、吸排気、制御盤、防音エンクロージャを組む。コージェネ用は排熱を回収する熱交換器や温水配管も付ける。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：[軸芯出し装置](https://ygms3208.github.io/equipment/shaft-alignment-system/)
- **管理ポイント**：軸の芯ずれ、配管の気密、振動の伝わり（防振）

### OP70 試運転・燃焼調整（検査）

燃料ガスで起動し、負荷を段階的に上げながら点火時期と空燃比を調整して、出力・効率・排ガス（NOx）とノッキングの余裕を確かめる。非常用では、負荷を一度に入れたときの回転数と電圧の落ち込みも確かめる。

- **設備**：—
- **検査**：[エンジン試験装置](https://ygms3208.github.io/equipment/engine-test-bench/)、[負荷試験装置（ロードバンク）](https://ygms3208.github.io/equipment/load-bank/)、[排出ガス分析計](https://ygms3208.github.io/equipment/exhaust-gas-analyzer/)
- **管理ポイント**：出力・効率、NOx、ノッキングの余裕、負荷投入時の周波数・電圧の変動

## この部品で使う設備

加工・生産設備

- [ナットランナー ×3](https://ygms3208.github.io/equipment/nutrunner/)

- [天井クレーン（大型） ×2](https://ygms3208.github.io/equipment/overhead-crane/)

- [アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

- [油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)

検査・測定・試験機

- [リークテスタ ×2](https://ygms3208.github.io/equipment/leak-tester/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

- [エンジン試験装置](https://ygms3208.github.io/equipment/engine-test-bench/)

- [導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)

- [排出ガス分析計](https://ygms3208.github.io/equipment/exhaust-gas-analyzer/)

- [負荷試験装置（ロードバンク）](https://ygms3208.github.io/equipment/load-bank/)

- [軸芯出し装置](https://ygms3208.github.io/equipment/shaft-alignment-system/)

## ガスエンジン発電設備 組立・試験の加工法と工作機械を詳しく

[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)

---
出典：製造工程図鑑「ガスエンジン発電設備 組立・試験の製造工程」https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/（更新 2026-10-19、CC BY-NC 4.0）
