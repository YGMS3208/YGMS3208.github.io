---
title: "モータシャフト（中空）・レゾルバの製造工程｜鍛造から研削まで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/motor-shaft-resolver/
description: "モータシャフト（中空）・レゾルバは鍛造→切削→歯切り→熱処理→…の流れでつくられる。全7工程の内容と、使う工作機械・検査機、肉厚の偏りなどの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[電動化ユニット](https://ygms3208.github.io/systems/electrified-powertrain/)

# モータシャフト（中空）・レゾルバの製造工程

モータシャフト（中空）・レゾルバ

機械構造用鋼（SCM440）・肌焼鋼、電磁鋼板（レゾルバ）

（図：モータシャフト（中空）・レゾルバのイメージ（模式図））

- 工程：7
- 加工・生産設備：7
- 検査・測定：7
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド ×2 軽 EV

ロータを支え、毎分1.5〜2万回転で回る軸。軽量化と冷却油路のため中空にし、スプライン、軸受部、ロータの圧入部、回転角を検出するレゾルバの取付部を精密に仕上げる。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## モータシャフト（中空）・レゾルバの工程と設備

### OP10 中空素材の成形（鍛造）

鋼管を冷間鍛造で絞るか、中実材を鍛造してからガンドリルで貫通穴をあける。

- **設備**：[冷間鍛造プレス](https://ygms3208.github.io/equipment/cold-forging-press/)、[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)
- **検査**：—
- **管理ポイント**：肉厚の偏り、穴の曲がり

### OP20 旋削（切削）

外径・段付き部・溝を旋削し、両端にセンタ穴をあける。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)
- **管理ポイント**：同軸度、段差寸法

### OP30 スプライン転造（歯車）

減速機とつながる外スプラインを転造する。

- **設備**：[転造盤](https://ygms3208.github.io/equipment/form-rolling-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：オーバーピン寸法、歯すじ

### OP40 高周波焼入れ（熱処理）

軸受部とスプラインを高周波で焼き入れる。

- **設備**：[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬化層深さ、曲がり

### OP50 軸受部・圧入部の研削（研削）

軸受部・ロータ圧入部・レゾルバ取付部を研削し、数μmの径と振れに仕上げる。

- **設備**：[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：[インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)、[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)
- **管理ポイント**：軸受部の径（数μm）、振れ、研削焼け

### OP60 ロータコア・レゾルバ圧入（組立）

ロータコアを圧入（または焼ばめ）し、回転角を検出するレゾルバのロータを圧入する。荷重と変位の波形を全数監視し、圧入不良を流出させない。

- **設備**：[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：圧入荷重の波形、圧入位置、レゾルバの位相ずれ

### OP70 バランス修正（検査）

ロータと一体でアンバランスを測り、修正する。

- **設備**：—
- **検査**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **管理ポイント**：残留アンバランス

## この部品で使う設備

加工・生産設備

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [転造盤](https://ygms3208.github.io/equipment/form-rolling-machine/)

- [冷間鍛造プレス](https://ygms3208.github.io/equipment/cold-forging-press/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)

検査・測定・試験機

- [自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

- [歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)

## モータシャフト（中空）・レゾルバの加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「モータシャフト（中空）・レゾルバの製造工程」https://ygms3208.github.io/parts/motor-shaft-resolver/（更新 2026-10-19、CC BY-NC 4.0）
