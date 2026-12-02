---
title: "中速機関燃料噴射ポンプ（プランジャ・バレル）の製造工程｜切削から研削まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/
description: "中速機関燃料噴射ポンプ（プランジャ・バレル）は切削→熱処理→研削の流れでつくられる。全9工程の内容と、使う工作機械・検査機、削り代などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[大型過給機・燃料噴射・排ガス処理](https://ygms3208.github.io/systems/large-engine-turbo-injection-aftertreatment/)

# 中速機関燃料噴射ポンプ（プランジャ・バレル）の製造工程

中速機関燃料噴射ポンプ（プランジャ・バレル）

プランジャ・バレル：工具鋼・軸受鋼など（焼入れ）／本体：鍛鋼

（図：中速機関燃料噴射ポンプ（プランジャ・バレル）のイメージ（模式図））

- 工程：9
- 加工・生産設備：11
- 検査・測定：4
- 業界 舶用エンジン

カムに押されたプランジャがバレル（筒）の中を往復し、燃料を100〜200MPa級に圧縮して燃料弁へ送るポンプ（ジャーク式）。気筒ごとに1台ずつ付き、プランジャとバレルはすき間数μmで組み合わせる一対の部品として、研削・ラップと選択組合せでつくる。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 中速機関燃料噴射ポンプ（プランジャ・バレル）の工程と設備

### OP10 素材の旋削（切削）

棒材からプランジャとバレルの外形・内径を旋削し、バレルには燃料が出入りする小穴（スピルポート）をあける。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：—
- **管理ポイント**：削り代、小穴の位置、内径の真直度

### OP20 リードの加工（切削）

プランジャを回すと噴射量が変わるよう、外周に斜めの切欠き（リード）を加工する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：リードの角度と位置（噴射量の基準）、プランジャ上端からの距離、縁のバリ

### OP30 焼入れ・サブゼロ・焼戻し（熱処理）

真空炉で焼き入れ、寸法が時間とともに変わらないよう低温処理（サブゼロ）をしてから焼き戻す。

- **設備**：[真空浸炭炉](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：—
- **管理ポイント**：硬さ（HRC60前後）、残留オーステナイト、ひずみ

### OP40 精密研削（研削）

プランジャの外径をセンタレス研削や円筒研削で、バレルの穴を内面研削で仕上げる。

- **設備**：[センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)、[内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)
- **管理ポイント**：径（μm単位）、真円度と円筒度、研削焼け

### OP50 ラップ仕上げ（研削）

バレルの穴とプランジャの外径を細かい砥粒でラップし、真円度・円筒度を1μm前後以下にそろえる。

- **設備**：[ラップ盤](https://ygms3208.github.io/equipment/lapping-machine/)、[ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)
- **検査**：[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)
- **管理ポイント**：真円度と円筒度（1μm前後以下）、表面粗さ、ラップ剤の残り（洗浄）

### OP60 選択組合せ（ペアリング）（組立）

プランジャとバレルの径を測り、すき間が数μmになる相手を選んで組み合わせ、すり合わせて一対として刻印する。一対は以後ばらさずに扱う。

- **設備**：[ラップ盤](https://ygms3208.github.io/equipment/lapping-machine/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)
- **管理ポイント**：すき間（数μm）、すべりの具合（自重で落ちる時間）、一対の刻印

### OP70 ポンプ本体の加工（切削）

鍛鋼の本体に、バレルがはまる穴、燃料の吸入・吐出の通路、取付面を加工し、交差穴の角のバリを取る。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)
- **検査**：—
- **管理ポイント**：穴の位置と同軸度、交差部のバリ、耐圧

### OP80 組立（組立）

本体にバレル・プランジャ、吐出弁、ローラ付きのタペット、噴射量を変えるラックと歯車を組み付ける。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)、[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：締付けトルク、ラックの動きの軽さ、清浄度

### OP90 噴射量の調整試験（検査）

試験台でカムを回して噴射させ、ラックの位置ごとの噴射量と噴射の時期を測り、気筒間でそろうよう調整する。

- **設備**：—
- **検査**：[流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：ラック位置と噴射量、噴射開始の時期、漏れ

## この部品で使う設備

加工・生産設備

- [NC旋盤 ×2](https://ygms3208.github.io/equipment/cnc-lathe/)

- [横形マシニングセンタ ×2](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [ラップ盤 ×2](https://ygms3208.github.io/equipment/lapping-machine/)

- [内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)

- [センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)

- [ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)

- [バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)

- [真空浸炭炉](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

検査・測定・試験機

- [自動計測機（エア・電気マイクロ） ×2](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)

## 中速機関燃料噴射ポンプ（プランジャ・バレル）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[センタレス研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/centerless-grinder/)[内面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/internal-grinder/)

---
出典：製造工程図鑑「中速機関燃料噴射ポンプ（プランジャ・バレル）の製造工程」https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/（更新 2026-10-19、CC BY-NC 4.0）
