---
title: "舶用減速機（ケース・組立試験）の製造工程｜接合から切削まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/marine-gearbox-assembly/
description: "舶用減速機（ケース・組立試験）は接合→熱処理→切削→鋳造の流れでつくられる。全8工程の内容と、使う工作機械・検査機、溶接ひずみなどの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用推進系](https://ygms3208.github.io/systems/marine-propulsion/)

# 舶用減速機（ケース・組立試験）の製造工程

舶用減速機（ケース・組立試験）

ケース：鋼板溶接構造・鋳鉄／軸受：ホワイトメタルのすべり軸受

（図：舶用減速機（ケース・組立試験）のイメージ（模式図））

- 工程：8
- 加工・生産設備：10
- 検査・測定：4
- 業界 舶用エンジン

歯車、クラッチ、推力軸受、油ポンプを収める箱。溶接構造の上下2つ割りケースに軸受穴を精密に中ぐりし、歯当たりを確かめながら組み立てて運転試験する。プロペラの推力を船体へ伝える推力軸受を内蔵するものが多い。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 舶用減速機（ケース・組立試験）の工程と設備

### OP10 ケースの溶接（接合）

切断した厚板を組み、上下2つ割りのケースに溶接する。小・中型では鋳鉄のケースもある。

- **設備**：[サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)、[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)
- **検査**：—
- **管理ポイント**：溶接ひずみ、溶接欠陥、予熱、軸受ボス部の溶接品質

### OP20 応力除去焼鈍（熱処理）

溶接の残留応力を除き、軸受穴の加工後に形が変わらないようにする。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：—
- **管理ポイント**：温度と保持時間、冷却速度、変形量

### OP30 合わせ面・取付け面の加工（切削）

上下ケースの合わせ面と船体への取付け面を、門形機で平らに削る。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)
- **検査**：—
- **管理ポイント**：合わせ面の平面度（油漏れ）、取付け面の平行度

### OP40 軸受穴の中ぐり（切削）

上下ケースをボルトで締めた状態で、各軸の軸受穴を、軸間距離と平行度を守って中ぐりする。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：軸間距離、軸どうしの平行度（歯当たりに直結）、穴径・真円度

### OP50 軸受の製作（鋳造）

鋼の裏金にホワイトメタルを遠心鋳造で張り、内面を中ぐりする（市販の軸受を使うこともある）。

- **設備**：[遠心鋳造機](https://ygms3208.github.io/equipment/centrifugal-casting-machine/)、[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：接着（はく離なし）、メタル厚さ、軸受すき間

### OP60 クラッチ・推力軸受の組立（組立）

油圧で入り切りする多板クラッチ、傾斜パッド形の推力軸受、油ポンプなどを組み立てる。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：パッドの当たり、クラッチの作動圧と滑り、すき間

### OP70 歯車の組込み・歯当たり調整（組立）

歯車を組み込み、歯面に塗った当たり確認用の塗料の付き方を見て、歯幅全体で均一に当たるよう調整する。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：歯当たり（歯幅方向の均一）、バックラッシ、軸受すき間

### OP80 運転試験・開放点検（検査）

試験台で回して軸受温度、振動、騒音、クラッチの切替えを確かめ、運転後に開けて歯当たりと軸受を点検する。負荷をかけるため2台を背中合わせにつなぐ背面負荷試験を行うこともある。

- **設備**：[駆動系試験装置（NVH）](https://ygms3208.github.io/equipment/drivetrain-nvh-test-bench/)
- **検査**：[異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)
- **管理ポイント**：軸受温度、振動・騒音、運転後の歯当たり、油漏れ、船級立会

## この部品で使う設備

加工・生産設備

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [駆動系試験装置（NVH）](https://ygms3208.github.io/equipment/drivetrain-nvh-test-bench/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [遠心鋳造機](https://ygms3208.github.io/equipment/centrifugal-casting-machine/)

- [サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)

- [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

- [異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)

## 舶用減速機（ケース・組立試験）の加工法と工作機械を詳しく

[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[鋳造とは](https://ygms3208.github.io/methods/casting/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)

---
出典：製造工程図鑑「舶用減速機（ケース・組立試験）の製造工程」https://ygms3208.github.io/parts/marine-gearbox-assembly/（更新 2026-10-19、CC BY-NC 4.0）
