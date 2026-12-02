---
title: "走行減速機の製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/final-drive/
description: "ショベルの履帯を回す減速機。油圧モータの回転を2段の遊星歯車で数十分の1に落とし、大きなトルクで履帯を動かす。歯車は歯切り・浸炭焼入れ・歯車研削、ハウジングは鋳物を横形マシニングセンタで削ってつくる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[油圧・旋回・走行](https://ygms3208.github.io/systems/construction-hydraulics-drive/)

# 走行減速機の製造工程

走行減速機（遊星歯車式）

歯車：肌焼鋼（SCM420H など）／ハウジング：ダクタイル鋳鉄

（図：走行減速機（遊星歯車式）のイメージ（模式図））

- 工程：7
- 加工・生産設備：11
- 検査・測定：6
- 業界 建設機械・農業機械

ショベルの履帯を回す減速機。油圧モータの回転を2段の遊星歯車で数十分の1に落とし、大きなトルクで履帯を動かす。歯車は歯切り・浸炭焼入れ・歯車研削、ハウジングは鋳物を横形マシニングセンタで削ってつくる。

## つくり方の勘どころ

- 遊星歯車で大きなトルク: 太陽歯車のまわりを3〜4個の遊星歯車が回り、力を分け合う。小さな体積で大きな減速比とトルクが得られる。
- 均等にかみ合わせる: 遊星歯車の歯形やキャリアの穴位置がずれると、1つの遊星歯車に力が集まる。穴位置の精度と歯車の精度がそろっていることが大切。
- 内歯車の加工: 大きな内歯車は、歯車形削り盤・ブローチ盤・ギヤスカイビング盤で歯を切り、窒化などで硬くする。
- 漏れと騒音の試験: 完成品は油漏れ・騒音・温度上昇を確かめる。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 走行減速機（遊星歯車式）の工程と設備

### OP10 ハウジングの鋳造（素材）

ダクタイル鋳鉄でハウジングとキャリアを鋳造する。

- **設備**：[生型造型機（砂型造型ライン）](https://ygms3208.github.io/equipment/green-sand-molding-line/)
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)
- **管理ポイント**：鋳巣、黒鉛球状化率

### OP20 ハウジング・キャリアの加工（切削）

軸受の穴・遊星軸の穴・取付け面を削る。遊星軸の穴の位置が、歯車の当たりの均等さを決める。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：遊星軸穴の位置、同軸度

### OP30 歯車素材の鍛造・旋削（切削）

鍛造したブランクを旋削し、歯切りの基準をつくる。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)、[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：内径と端面の直角度

### OP40 歯切り（歯車）

太陽歯車・遊星歯車はホブ盤で、内歯車は歯車形削り盤やギヤスカイビング盤で歯を切る。

- **設備**：[ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)、[ギヤシェーパ（歯車形削り盤）](https://ygms3208.github.io/equipment/gear-shaping-machine/)、[ギヤスカイビング盤](https://ygms3208.github.io/equipment/gear-skiving-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：歯形、歯すじ

### OP50 熱処理（熱処理）

外歯の歯車は浸炭焼入れ、内歯車は変形の小さい窒化で硬くする。

- **設備**：[浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)、[窒化・軟窒化炉](https://ygms3208.github.io/equipment/nitriding-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬化層深さ、熱処理ひずみ

### OP60 歯車研削（研削）

焼入れ後の歯面を研削し、歯形・歯すじを整えて静かで長持ちする歯車にする。

- **設備**：[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：歯車精度の等級、研削焼け

### OP70 組立・試験（組立）

遊星歯車・軸受・ブレーキ・油圧モータを組み立て、漏れ・騒音・温度上昇を確かめる。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)、[駆動系試験装置（NVH）](https://ygms3208.github.io/equipment/drivetrain-nvh-test-bench/)
- **管理ポイント**：漏れ、騒音、温度上昇

## この部品で使う設備

加工・生産設備

- [生型造型機（砂型造型ライン）](https://ygms3208.github.io/equipment/green-sand-molding-line/)

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)

- [ギヤシェーパ（歯車形削り盤）](https://ygms3208.github.io/equipment/gear-shaping-machine/)

- [ギヤスカイビング盤](https://ygms3208.github.io/equipment/gear-skiving-machine/)

- [浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)

- [窒化・軟窒化炉](https://ygms3208.github.io/equipment/nitriding-furnace/)

- [歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

検査・測定・試験機

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [歯車測定機 ×2](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [駆動系試験装置（NVH）](https://ygms3208.github.io/equipment/drivetrain-nvh-test-bench/)

## 走行減速機（遊星歯車式）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[ホブ盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)[ギヤスカイビング盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-skiving-machine/)[歯車研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)

---
出典：製造工程図鑑「走行減速機の製造工程」https://ygms3208.github.io/parts/final-drive/（更新 2026-12-01、CC BY-NC 4.0）
