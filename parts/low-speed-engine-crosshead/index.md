---
title: "クロスヘッド（ピン・シュー）の製造工程｜鍛造から研削まで10工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/low-speed-engine-crosshead/
description: "クロスヘッド（ピン・シュー）は鍛造→切削→研削→鋳造の流れでつくられる。全10工程の内容と、使う工作機械・検査機、機械的性質などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用2ストローク低速主機](https://ygms3208.github.io/systems/marine-two-stroke-engine/)

# クロスヘッド（ピン・シュー）の製造工程

クロスヘッド（ピン・シュー）

クロスヘッドピン：鍛鋼／ガイドシュー：鋳鋼・鋼の本体にホワイトメタル

（図：クロスヘッド（ピン・シュー）のイメージ（模式図））

- 工程：10
- 加工・生産設備：13
- 検査・測定：5
- 業界 舶用エンジン

ピストン棒の下端と連接棒の上端をつなぎ、両側のガイドシューで架構のガイド面に沿って上下する部品。横向きの力をガイドが受けるため、ピストンは真っすぐ上下するだけになる。ピンは小さな角度で揺動するだけで油膜ができにくく、軸受面を高い精度と滑らかさで仕上げる。

## 10の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## クロスヘッド（ピン・シュー）の工程と設備

### OP10 ピンの鍛造・熱処理（鍛造）

鍛鋼の丸棒素材を鍛造し、熱処理で強度を出してから内部を探傷する。

- **設備**：[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：機械的性質、内部欠陥、硬さ

### OP20 ピンの旋削（切削）

大型旋盤で軸受面、ガイドシューとの取付け部、ピストン棒の取付け面を削る。

- **設備**：[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)
- **検査**：—
- **管理ポイント**：研削取り代、取付け面の位置、振れ

### OP30 油穴・取付け穴の加工（切削）

ピンの中に潤滑油と冷却油の通路をあけ、ピストン棒やシューの取付けボルト穴を加工する。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)、[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)
- **検査**：—
- **管理ポイント**：油穴の位置と交差、穴縁のバリ・面取り、ねじ精度

### OP40 軸受面の研削（研削）

大型の円筒研削盤で軸受面を研削し、真円度と円筒度を出す。

- **設備**：[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：[インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)
- **管理ポイント**：真円度・円筒度（μm単位）、径寸法、研削焼け

### OP50 超仕上げ（研削）

砥石やテープを当てて軸受面をさらに滑らかにし、薄い油膜でも金属同士が触れないようにする。

- **設備**：[超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：表面粗さ（Ra0.1μm前後）、うねり、傷

### OP60 ピンの検査（検査）

軸受面の形状を測り、表面の割れを探傷する。

- **設備**：—
- **検査**：[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：真円度・円筒度、表面欠陥、寸法記録

### OP70 ガイドシュー本体の製作（鋳造）

鋳鋼（または鋼）でシュー本体をつくり、ホワイトメタルを張る面を荒加工する。

- **設備**：[自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：鋳造欠陥、取り代、ホワイトメタルの保持形状（あり溝など）

### OP80 ホワイトメタルの鋳込み（鋳造）

シュー本体の摺動面に錫の下地をつけ（ティンニング）、溶かしたホワイトメタル（錫基の軸受合金）を鋳込んで密着させる。

- **設備**：[めっき設備](https://ygms3208.github.io/equipment/plating-line/)、[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：接着の状態、鋳込み温度、巣・割れ、メタル厚さ

### OP90 シューの仕上げ加工（切削）

ホワイトメタルの摺動面と油溝を仕上げ、ガイド面とのすき間を決める寸法にする。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)
- **検査**：—
- **管理ポイント**：摺動面の平面度・寸法、油溝の形、角の面取り

### OP100 組立・寸法確認（組立）

ピンとガイドシュー、連接棒上端の軸受を組み合わせ、すき間と寸法を確認する。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)、[油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)
- **検査**：—
- **管理ポイント**：軸受すき間、シューとガイドのすき間、ボルト締付け力

## この部品で使う設備

加工・生産設備

- [横中ぐりフライス盤 ×2](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)

- [自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)

- [自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)

- [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)

- [油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)

検査・測定・試験機

- [超音波探傷装置 ×2](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

## クロスヘッド（ピン・シュー）の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[鋳造とは](https://ygms3208.github.io/methods/casting/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

---
出典：製造工程図鑑「クロスヘッド（ピン・シュー）の製造工程」https://ygms3208.github.io/parts/low-speed-engine-crosshead/（更新 2026-10-19、CC BY-NC 4.0）
