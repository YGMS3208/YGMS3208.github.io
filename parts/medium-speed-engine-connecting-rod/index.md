---
title: "中速機関コンロッド（斜め割り・マリン形）の製造工程｜鍛造から切削まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/medium-speed-engine-connecting-rod/
description: "中速機関コンロッド（斜め割り・マリン形）は鍛造→熱処理→切削の流れでつくられる。全9工程の内容と、使う工作機械・検査機、鍛流線などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用4ストローク中速機関](https://ygms3208.github.io/systems/marine-medium-speed-engine/)

# 中速機関コンロッド（斜め割り・マリン形）の製造工程

中速機関コンロッド（斜め割り・マリン形）

Cr-Mo鋼・Ni-Cr-Mo鋼（鍛造・調質）

（図：中速機関コンロッド（斜め割り・マリン形）のイメージ（模式図））

- 工程：9
- 加工・生産設備：9
- 検査・測定：6
- 業界 舶用エンジン

ピストンとクランク軸をつなぐ長さ1〜2m級の棒。大端をピストンごとライナの中を通して抜けるよう斜めに割り、合わせ面のセレーション（細かいのこ歯）でかみ合わせる「斜め割り」と、軸部と大端部を別体にしてボルトで結合する「マリン形」がある。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 中速機関コンロッド（斜め割り・マリン形）の工程と設備

### OP10 鍛造（鍛造）

加熱した鋼材を大型の型鍛造または自由鍛造で棒状にし、大端・小端部をふくらませた形に打つ。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)、[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)
- **検査**：—
- **管理ポイント**：鍛流線、欠肉、鍛造割れ

### OP20 調質・材料検査（熱処理）

焼入れ焼戻しで強さとねばさを出し、試験片で強度を、超音波で内部欠陥がないことを確かめる。

- **設備**：[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)、[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：硬さ、引張強さ・衝撃値、内部欠陥

### OP30 荒加工（切削）

外形と両側面、大端・小端の穴を荒削りする。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：削り代の配分、加工ひずみ、大端・小端穴の位置

### OP40 油穴の深穴加工（切削）

大端から小端へピストン冷却用の油を送る機種では、軸部の中心に長い油穴をガンドリルで通す。

- **設備**：[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)
- **検査**：—
- **管理ポイント**：穴の曲がり（壁へのはみ出し）、貫通位置、内面の清浄度

### OP50 大端の分割（切削）

大端部を斜めに（マリン形では軸部との結合面と大端の水平面で）切り離す。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：—
- **管理ポイント**：切断位置と角度、切断面の削り代、切断によるひずみ

### OP60 セレーション・合わせ面の加工（切削）

斜めの合わせ面に横ずれを防ぐのこ歯（セレーション）を総形のフライスで削り、精度の要るものは総形砥石で研削して、両側がぴったりかみ合うよう仕上げる。マリン形では結合面を平らに仕上げる。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：歯形とピッチの精度、かみ合いの当たり、研削焼け

### OP70 大端・小端穴の仕上げ（切削）

大端のボルトを油圧で本締めした状態で大端穴を仕上げ中ぐりし、小端ブッシュを冷やしばめしてから小端穴を仕上げる。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)、[油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)、[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：大端・小端穴の径と真円度、中心距離、両穴の平行度とねじれ、ボルトの伸び

### OP80 重量合わせ（検査）

気筒ごとの往復する質量をそろえるため、大端側・小端側の重量を測り、決められた部位を削って合わせる。

- **設備**：—
- **検査**：[重量測定・選別機](https://ygms3208.github.io/equipment/weight-sorting-machine/)
- **管理ポイント**：大端側・小端側の重量差、機関1台分のばらつき、削ってよい部位と量

### OP90 最終検査（検査）

磁粉探傷で表面の割れ、とくにセレーションの谷やボルト穴まわりを確かめ、寸法を記録する。

- **設備**：—
- **検査**：[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：表面割れ、ねじ部・セレーション谷の欠陥、寸法記録

## この部品で使う設備

加工・生産設備

- [横形マシニングセンタ ×3](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [横中ぐりフライス盤 ×2](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [平面研削盤](https://ygms3208.github.io/equipment/surface-grinder/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)

- [自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)

- [油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [重量測定・選別機](https://ygms3208.github.io/equipment/weight-sorting-machine/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)

## 中速機関コンロッド（斜め割り・マリン形）の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[平面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/surface-grinder/)

---
出典：製造工程図鑑「中速機関コンロッド（斜め割り・マリン形）の製造工程」https://ygms3208.github.io/parts/medium-speed-engine-connecting-rod/（更新 2026-10-19、CC BY-NC 4.0）
