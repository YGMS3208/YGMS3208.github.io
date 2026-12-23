---
title: "エンジンシャフトの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/engine-shaft/
description: "ファンと低圧タービンを結ぶ、長さ2〜3mの細長い中空軸。端にスプラインとフランジがあり、エンジンの全出力のトルクを伝える。鍛造した素材をガンドリルで中空にし、長い軸を振れなく削り、スプラインを仕上げる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[航空エンジン部品](https://ygms3208.github.io/systems/aero-engine-parts/)

# エンジンシャフトの製造工程

エンジンシャフト（低圧タービン軸）

超高強度鋼・ニッケル基合金（Inconel 718 など）

（図：エンジンシャフト（低圧タービン軸）のイメージ（模式図））

- 工程：6
- 加工・生産設備：8
- 検査・測定：7
- 業界 航空機・宇宙

ファンと低圧タービンを結ぶ、長さ2〜3mの細長い中空軸。端にスプラインとフランジがあり、エンジンの全出力のトルクを伝える。鍛造した素材をガンドリルで中空にし、長い軸を振れなく削り、スプラインを仕上げる。

## つくり方の勘どころ

- 細長い中空軸: 長さと直径の比が20を超える。中心の穴は深穴加工で、穴の曲がりが肉厚の偏りになり、回転のアンバランスに直結する。
- 振れ止めの使い方: 長い軸を削るときは、振れ止めを順に移しながら、たわみとびびりを抑える。
- スプラインの精度: トルクを伝えるスプラインは、歯の位置と軸の芯のずれが小さいほど、荷重が均等にかかる。
- 回転部品の記録: 寿命を回転数と時間で管理する部品（寿命管理部品）として、1本ごとに材料から検査までの記録を残す。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## エンジンシャフト（低圧タービン軸）の工程と設備

### OP10 型鍛造・熱処理（鍛造）

素材を鍛造して軸の形に近づけ、熱処理で強さを出す。鍛造品は全数の超音波探傷を行う。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)、[真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：組織、内部欠陥

### OP20 深穴加工（切削）

ガンドリルとBTA工具で中心に深い穴をあけ、中ぐりで内径を広げる。穴の曲がりを測り、外径の加工で肉厚をそろえる基準にする。

- **設備**：[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：穴の曲がり、肉厚の偏り

### OP30 外径の旋削（切削）

センタと振れ止めで支え、外径と段を削る。肉厚の偏りを外径側で補正する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：[シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)
- **管理ポイント**：振れ、肉厚

### OP40 スプライン・フランジの加工（歯車）

端のスプラインを歯切りし、フランジのボルト穴をあける。

- **設備**：[ギヤシェーパ（歯車形削り盤）](https://ygms3208.github.io/equipment/gear-shaping-machine/)、[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：スプラインの精度、穴位置

### OP50 研削・ショットピーニング（研削）

軸受のはまる外径を研削し、応力の集まる段の丸みにショットピーニングをかける。

- **設備**：[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)、[ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)
- **検査**：[金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)
- **管理ポイント**：研削焼け、アルメン強度

### OP60 非破壊検査・バランス（検査）

磁粉探傷や渦流探傷で割れを確かめ、釣合いを取って振れを測る。

- **設備**：—
- **検査**：[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)、[渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)、[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **管理ポイント**：割れの有無、残留アンバランス

## この部品で使う設備

加工・生産設備

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [ギヤシェーパ（歯車形削り盤）](https://ygms3208.github.io/equipment/gear-shaping-machine/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)

検査・測定・試験機

- [超音波探傷装置 ×2](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)

- [歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)

- [バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)

## エンジンシャフト（低圧タービン軸）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「エンジンシャフトの製造工程」https://ygms3208.github.io/parts/engine-shaft/（更新 2026-12-01、CC BY-NC 4.0）
