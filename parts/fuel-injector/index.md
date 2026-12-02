---
title: "燃料噴射インジェクタ（直噴）の製造工程｜切削から研削まで6工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/fuel-injector/
description: "燃料噴射インジェクタ（直噴）は切削→熱処理→研削の流れでつくられる。全6工程の内容と、使う工作機械・検査機、同軸度などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[エンジン](https://ygms3208.github.io/systems/engine/)

# 燃料噴射インジェクタ（直噴）の製造工程

燃料噴射インジェクタ（直噴）

高合金鋼・マルテンサイト系ステンレス

（図：燃料噴射インジェクタ（直噴）のイメージ（模式図））

- 工程：6
- 加工・生産設備：9
- 検査・測定：3
- 搭載するパワートレイン ガソリン ×4 ディーゼル ×4 ハイブリッド ×4 軽 ×3 EV

最大35MPa級（ガソリン直噴）の燃料を0.1mm前後の噴孔から噴く超精密部品。ニードルとシートのすき間は数μm。

## 部位と断面

1. 1
**ノズルボディ**スイス型自動旋盤で加工
2. 2
**噴孔**φ0.1mm前後を複数。放電・レーザで加工
3. 3
**シート**ニードルが着座する円すい面。数μmのすき間
4. 4
**ニードル**ソレノイド／ピエゾで駆動
5. 5
**燃料通路**中心の細長い穴

## 6の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## 燃料噴射インジェクタ（直噴）の工程と設備

### OP10 ボディ・ノズル加工（切削）

小径の長物を主軸移動形自動旋盤で加工する。

- **設備**：[自動旋盤（主軸移動形）](https://ygms3208.github.io/equipment/swiss-type-lathe/)
- **検査**：—
- **管理ポイント**：同軸度、寸法

### OP20 噴孔加工（切削）

直径0.1mm前後の噴孔を複数あける。

- **設備**：[放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)、[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)
- **検査**：[流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)
- **管理ポイント**：噴孔径・角度、入口のR形状

### OP30 熱処理（熱処理）

真空焼入れ・浸炭で耐摩耗性を持たせる。

- **設備**：[真空浸炭炉](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)
- **検査**：—
- **管理ポイント**：硬さ、ひずみ

### OP40 シート・ニードル精密研削（研削）

シート部を内面研削し、ニードルを外径研削・ラッピングする。

- **設備**：[内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)、[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)、[ラップ盤](https://ygms3208.github.io/equipment/lapping-machine/)
- **検査**：[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)
- **管理ポイント**：すき間（数μm）、真円度、表面粗さ

### OP50 駆動部組付け・溶接（組立）

ソレノイドまたはピエゾ素子を組み付け、レーザ溶接で封止する。

- **設備**：[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)、[レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)
- **検査**：—
- **管理ポイント**：リフト量、溶接の気密

### OP60 流量・噴霧試験（検査）

静的・動的流量と噴霧形状、漏れを全数確認する。

- **設備**：—
- **検査**：[流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：流量ばらつき、応答性、漏れ

## この部品で使う設備

加工・生産設備

- [自動旋盤（主軸移動形）](https://ygms3208.github.io/equipment/swiss-type-lathe/)

- [放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)

- [ラップ盤](https://ygms3208.github.io/equipment/lapping-machine/)

- [真空浸炭炉](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)

- [レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)

- [圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)

検査・測定・試験機

- [流量試験装置 ×2](https://ygms3208.github.io/equipment/flow-test-bench/)

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

## 燃料噴射インジェクタ（直噴）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[主軸移動形自動旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/swiss-type-lathe/)[放電加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/edm/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)[内面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/internal-grinder/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「燃料噴射インジェクタ（直噴）の製造工程」https://ygms3208.github.io/parts/fuel-injector/（更新 2026-10-19、CC BY-NC 4.0）
