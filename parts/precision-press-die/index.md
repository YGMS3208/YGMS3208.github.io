---
title: "精密プレス金型（順送金型）の製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/precision-press-die/
description: "帯状の板を送りながら、何段階もの打ち抜き・曲げを1台の金型で順に行い、コネクタ端子やモータコア、精密板金部品を毎分数百回の速さでつくる順送金型。パンチとダイのすき間（クリアランス）は板厚の数%で、数μmの精度で仕上げる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-06
updated: 2026-11-08
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[治具・金型・成形ロール](https://ygms3208.github.io/systems/jigs-dies/)

# 精密プレス金型（順送金型）の製造工程

精密プレス金型（順送金型）

冷間工具鋼（SKD11）・粉末ハイス・超硬合金

（図：精密プレス金型（順送金型）のイメージ（模式図））

- 工程：9
- 加工・生産設備：9
- 検査・測定：3
- 業界 機械要素・金型

帯状の板を送りながら、何段階もの打ち抜き・曲げを1台の金型で順に行い、コネクタ端子やモータコア、精密板金部品を毎分数百回の速さでつくる順送金型。パンチとダイのすき間（クリアランス）は板厚の数%で、数μmの精度で仕上げる。

## つくり方の勘どころ

- 設計が8割: 帯板の上にどの順番で打ち抜き・曲げを並べるか（ストリップレイアウト）で、材料の歩留まり、金型の寿命、製品の精度が決まる。
- クリアランスが品質を決める: パンチとダイのすき間は、打ち抜いた面の形とバリの大きさを決める。一般に板厚の数%〜10%前後で、材質と求める切り口で決める。
- 焼入れ後に仕上げる: パンチとダイは焼入れした工具鋼や超硬で、ワイヤ放電・成形研削・ジグ研削で最終の形にする。
- トライで仕上げる: 完成した金型はプレスで試し打ちし、製品を測って修正を繰り返し、量産に渡す。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 精密プレス金型（順送金型）の工程と設備

### OP10 金型設計（ストリップレイアウト）（組立）

製品図から、帯板の上に打ち抜き・曲げの工程を並べ、各工程のパンチ・ダイ・ガイドの形を設計する。曲げの戻り（スプリングバック）を解析で見込む。

- **設備**：—
- **検査**：—
- **管理ポイント**：材料の歩留まり、工程の数と順番、スプリングバックの見込み

### OP20 材料切断・荒加工（切削）

プレート類とパンチ・ダイの素材を切断し、マシニングセンタで外形と穴を荒く削る。

- **設備**：[立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)
- **検査**：—
- **管理ポイント**：取り代の見込み

### OP30 真空焼入れ・焼戻し（サブゼロ処理）（熱処理）

パンチ・ダイ・プレートを真空炉で焼入れ・焼戻しする。寸法が後で変わらないよう、零下に冷やすサブゼロ処理で残留オーステナイトを減らす。

- **設備**：[真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さ、寸法の経時変化

### OP40 平面研削（研削）

プレートの上下面と側面を研削し、厚さ・平行・直角を出す。金型の積み重ねの精度がここで決まる。

- **設備**：[平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)
- **検査**：—
- **管理ポイント**：平行度、厚さの合わせ

### OP50 ワイヤ放電加工（切削）

ダイの穴、パンチの外形、ストリッパの穴を、焼入れした状態でワイヤ放電で切り抜く。仕上げの回数を重ねて、寸法と面を整える。

- **設備**：[放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)
- **検査**：—
- **管理ポイント**：ダイ穴とパンチのクリアランス、変質層

### OP60 成形研削（パンチ）（研削）

パンチの先端の輪郭を、形にドレスした砥石で研削する。放電加工より面がよく、切れ刃の寿命が延びる。

- **設備**：[成形研削盤](https://ygms3208.github.io/equipment/profile-grinder/)
- **検査**：—
- **管理ポイント**：輪郭の精度、切れ刃のエッジ

### OP70 ジグ研削（ガイド穴・ダイ穴）（研削）

ガイドポスト・ガイドピンの穴や、精度の厳しいダイ穴を、位置ともどもジグ研削で仕上げる。

- **設備**：[ジグ研削盤](https://ygms3208.github.io/equipment/jig-grinder/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：穴位置、上型と下型の位置合わせ

### OP80 形彫放電・成形部の仕上げ（切削）

曲げや絞りの成形部、刻印などの形を、形彫放電や高速のマシニングで仕上げ、必要に応じて磨く。

- **設備**：[放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)、[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：—
- **管理ポイント**：成形面の粗さ、電極の消耗

### OP90 組立・トライ（試し打ち）（組立）

金型を組み立て、トライ用プレスで試し打ちする。製品を測り、パンチの高さ・曲げの角度・クリアランスを修正して量産に渡す。

- **設備**：[トライプレス（スポッティングプレス）](https://ygms3208.github.io/equipment/die-spotting-press/)、[順送プレス](https://ygms3208.github.io/equipment/progressive-die-press/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)
- **管理ポイント**：製品寸法、バリの高さ、連続打ちでの安定性

## この部品で使う設備

加工・生産設備

- [立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)

- [真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)

- [平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)

- [放電加工機 ×2](https://ygms3208.github.io/equipment/electrical-discharge-machine/)

- [成形研削盤](https://ygms3208.github.io/equipment/profile-grinder/)

- [ジグ研削盤](https://ygms3208.github.io/equipment/jig-grinder/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [トライプレス（スポッティングプレス）](https://ygms3208.github.io/equipment/die-spotting-press/)

- [順送プレス](https://ygms3208.github.io/equipment/progressive-die-press/)

検査・測定・試験機

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [三次元測定機 ×2](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)

## 精密プレス金型（順送金型）の加工法と工作機械を詳しく

[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[平面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/surface-grinder/)[放電加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/edm/)[立形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-machining-center/)

---
出典：製造工程図鑑「精密プレス金型（順送金型）の製造工程」https://ygms3208.github.io/parts/precision-press-die/（更新 2026-11-08、CC BY-NC 4.0）
