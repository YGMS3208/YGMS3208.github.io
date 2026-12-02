---
title: "エンジンケースの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/engine-case/
description: "ジェットエンジンの燃焼器やタービンを包む、直径1m前後の薄い円筒。両端のフランジでほかのケースとボルトで結合し、外側のボス（取付け座）に配管や計測器がつく。リングローリングした耐熱合金を立形旋盤で薄く削り、ボスと穴を5軸で加工する。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[航空エンジン部品](https://ygms3208.github.io/systems/aero-engine-parts/)

# エンジンケースの製造工程

エンジンケース（燃焼器・タービンケース）

ニッケル基耐熱合金（Inconel 718 など）

（図：エンジンケース（燃焼器・タービンケース）のイメージ（模式図））

- 工程：6
- 加工・生産設備：7
- 検査・測定：4
- 業界 航空機・宇宙

ジェットエンジンの燃焼器やタービンを包む、直径1m前後の薄い円筒。両端のフランジでほかのケースとボルトで結合し、外側のボス（取付け座）に配管や計測器がつく。リングローリングした耐熱合金を立形旋盤で薄く削り、ボスと穴を5軸で加工する。

## つくり方の勘どころ

- 削りにくい耐熱合金: Inconel 718 は加工硬化しやすく熱がこもる。切削速度は鋼の1/4〜1/5（30〜60m/min が目安）で、セラミック工具やCBNも使い分ける。
- 薄肉の真円度: 壁厚2〜4mmで直径1m前後。チャックの力と削った後の応力解放でだ円になるため、多点で軽く支え、荒と仕上げの間にクランプをゆるめる。
- フランジの穴位置: 数十本のボルト穴の位置と、相手のケースとのはめあい（いんろう）の同軸度が、エンジンの芯を決める。
- 全数の非破壊検査: 溶接したボスと薄い壁の割れを、浸透探傷とX線で確かめる。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## エンジンケース（燃焼器・タービンケース）の工程と設備

### OP10 リングローリング・熱処理（鍛造）

耐熱合金のリング素材を圧延して直径を広げ、溶体化・時効で強さを出す。断面を目標の形に近づけるほど、削り取る量と時間が減る。

- **設備**：[リングローリングミル](https://ygms3208.github.io/equipment/ring-rolling-mill/)、[溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：組織・粒度、内部欠陥

### OP20 荒旋削（切削）

立形旋盤で内外径と端面を、仕上げ代を残して削る。削るほど応力が解放されて形が変わるため、表裏を交互に削って均等に材料を取る。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：仕上げ代の均一さ、工具摩耗

### OP30 応力除去・仕上げ旋削（切削）

クランプをゆるめて形を落ち着かせ、フランジのいんろうと壁厚を仕上げる。多点の軽い支えで、チャックの力によるだ円を抑える。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：真円度、壁厚、フランジの平面度

### OP40 ボス・穴の5軸加工（切削）

外周のボス（取付け座）、フランジのボルト穴、計測口を5軸で加工する。回転テーブルで割り出し、穴位置を円周上にそろえる。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)、[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：ボルト穴の位置、ボス面の向き

### OP50 溶接・放電加工（切削）

別につくったボスや冷却空気の通路を溶接し、小さな冷却穴は放電加工であける。溶接のひずみは、順番と治具で抑える。

- **設備**：[電子ビーム溶接機](https://ygms3208.github.io/equipment/electron-beam-welding-machine/)、[放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)
- **管理ポイント**：溶接部の欠陥、ひずみ

### OP60 非破壊検査・寸法検査（検査）

蛍光浸透探傷で全面の割れを確かめ、いんろう・フランジ・穴位置を測って記録する。初品は全寸法を測る（初品検査）。

- **設備**：—
- **検査**：[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)、[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：割れの有無、記録の保存

## この部品で使う設備

加工・生産設備

- [リングローリングミル](https://ygms3208.github.io/equipment/ring-rolling-mill/)

- [溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)

- [立形旋盤 ×2](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [電子ビーム溶接機](https://ygms3208.github.io/equipment/electron-beam-welding-machine/)

- [放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)

検査・測定・試験機

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [三次元測定機 ×3](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

## エンジンケース（燃焼器・タービンケース）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[放電加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/edm/)

---
出典：製造工程図鑑「エンジンケースの製造工程」https://ygms3208.github.io/parts/engine-case/（更新 2026-12-01、CC BY-NC 4.0）
