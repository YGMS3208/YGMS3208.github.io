---
title: "データセンター用気中遮断器（ACB）の製造工程｜成形から実装まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/air-circuit-breaker/
description: "データセンター用気中遮断器（ACB）は成形→接合→実装の流れでつくられる。全9工程の内容と、使う工作機械・検査機、寸法などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け電気・制御系](https://ygms3208.github.io/systems/data-center-power-distribution/)

# データセンター用気中遮断器（ACB）の製造工程

データセンター用気中遮断器（ACB）

銅（導体）・銀系の複合接点・ガラス繊維入り熱硬化性樹脂（BMC・SMC）・鋼板

（図：データセンター用気中遮断器（ACB）のイメージ（模式図））

- 工程：9
- 加工・生産設備：9
- 検査・測定：4
- 業界 データセンター向け非常用発電

低圧配電盤の主幹や発電機回路に使う、定格電流が数千A級で、短絡時の大電流を大気中で切る遮断器。消弧室（アークシュート）でアークを引き伸ばして細かく分け、冷やして消す。電子式の引外し装置で過電流・短絡・地絡を検出して自動で開く。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## データセンター用気中遮断器（ACB）の工程と設備

### OP10 ケース・絶縁部品の成形（成形）

本体の絶縁ケースや消弧室の枠を、ガラス繊維入りの熱硬化性樹脂で圧縮成形や射出成形する。

- **設備**：[熱成形プレス](https://ygms3208.github.io/equipment/compression-molding-press/)、[射出成形機](https://ygms3208.github.io/equipment/injection-molding-machine/)
- **検査**：—
- **管理ポイント**：寸法、ふくれ・割れ、アークに対する耐性

### OP20 導体・接点の製作（接合）

銅の導体を加工し、銀系の接点を抵抗加熱や炉でろう付けする。アークを受ける接点と電流を流す主接点を分ける構造が多い。

- **設備**：[立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)、[抵抗溶接機（プロジェクション・シーム）](https://ygms3208.github.io/equipment/resistance-welding-machine/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：ろう付けの接合率、接点の厚さ・位置、導体の平面度

### OP30 消弧室の製作（組立）

鋼板を打ち抜いたV字の消弧板（グリッド）を、絶縁板の間に一定の間隔で並べてかしめる。アークはグリッドに吸い込まれて細かく分かれ、冷やされて消える。

- **設備**：[順送プレス](https://ygms3208.github.io/equipment/progressive-die-press/)、[かしめ機](https://ygms3208.github.io/equipment/staking-machine/)
- **検査**：—
- **管理ポイント**：グリッドの間隔、かしめ強度、防錆めっき

### OP40 操作機構の組立（組立）

蓄勢ばね、ラッチ、投入・引外しコイル、ばねを電動で巻き上げる蓄勢装置を組み立てる。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：ばね荷重、ラッチのかかり代、引外しに要る力

### OP50 引外し装置の製作（電子）

電流を測る変流器と電子回路で、長限時・短限時・瞬時・地絡の引外し特性を持つ電子式の引外し装置をつくる。

- **設備**：[チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)
- **検査**：[インサーキットテスタ](https://ygms3208.github.io/equipment/in-circuit-tester/)
- **管理ポイント**：実装品質、引外し特性、電流検出の精度

### OP60 本体組立・接触調整（組立）

導体・接点・消弧室・操作機構・引外し装置をケースに組み込み、主接点とアーク接点の当たりと押込み量（ワイプ）をそろえる。引出し用の枠（クレードル）と組み合わせる。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)、[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：接点の当たり、ワイプ量、締付けトルク

### OP70 開閉・引外し特性試験（検査）

投入・開極の時間を測り、引外し装置に模擬の電流を流して、引外しまでの時間が特性曲線どおりかを確かめる。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：開閉時間、電流と引外し時間の関係、ばねの蓄勢時間

### OP80 耐電圧・主回路抵抗試験（検査）

主回路と制御回路の耐電圧を確かめ、主回路の抵抗を測る。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)、[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：耐電圧、主回路抵抗、絶縁抵抗

### OP90 短絡遮断・温度上昇試験（形式試験）（検査）

新しい形式では、大電力試験所で短絡電流の遮断と短時間の通電に耐えることを、また定格電流を流し続けたときの温度上昇を確かめる。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：遮断電流、短時間耐電流、各部の温度上昇

## この部品で使う設備

加工・生産設備

- [専用組立機 ×2](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)

- [順送プレス](https://ygms3208.github.io/equipment/progressive-die-press/)

- [抵抗溶接機（プロジェクション・シーム）](https://ygms3208.github.io/equipment/resistance-welding-machine/)

- [射出成形機](https://ygms3208.github.io/equipment/injection-molding-machine/)

- [熱成形プレス](https://ygms3208.github.io/equipment/compression-molding-press/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [かしめ機](https://ygms3208.github.io/equipment/staking-machine/)

- [チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)

検査・測定・試験機

- [機能試験装置 ×3](https://ygms3208.github.io/equipment/functional-tester/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

- [インサーキットテスタ](https://ygms3208.github.io/equipment/in-circuit-tester/)

## データセンター用気中遮断器（ACB）の加工法と工作機械を詳しく

[樹脂成形・成形加工とは](https://ygms3208.github.io/methods/molding/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[立形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-machining-center/)

---
出典：製造工程図鑑「データセンター用気中遮断器（ACB）の製造工程」https://ygms3208.github.io/parts/air-circuit-breaker/（更新 2026-10-19、CC BY-NC 4.0）
