---
title: "発電機セット共通台床（ベースフレーム）の製造工程｜接合から切削まで10工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/genset-base-frame/
description: "発電機セット共通台床（ベースフレーム）は接合→熱処理→表面処理→切削→…の流れでつくられる。全10工程の内容と、使う工作機械・検査機、切断寸法などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け発電機セット](https://ygms3208.github.io/systems/data-center-generator-set/)

# 発電機セット共通台床（ベースフレーム）の製造工程

発電機セット共通台床（ベースフレーム）

一般構造用・溶接構造用圧延鋼材（SS400・SM490級）の厚板・形鋼

（図：発電機セット共通台床（ベースフレーム）のイメージ（模式図））

- 工程：10
- 加工・生産設備：12
- 検査・測定：6
- 業界 データセンター向け非常用発電

機関と発電機を1つの土台に載せ、両者の芯を保つ長さ5〜8m前後の溶接構造物。内部に燃料タンクを抱く形（サブベースタンク）もある。取付座面の高さと平面度が、セットの芯出しのしやすさと振動を左右する。

## 10の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 発電機セット共通台床（ベースフレーム）の工程と設備

### OP10 鋼材受入・切断（素材）

厚板をNC熱切断機で切り出し、溶接する縁には開先（斜めの面）を付ける。形鋼は帯のこで定寸に切る。

- **設備**：[プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)、[ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)
- **検査**：[材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)
- **管理ポイント**：切断寸法、開先角度・ルート面、ミルシートとの照合

### OP20 組立・仮付け（接合）

定盤の上で、縦通材（主桁）と横桁、機関・発電機の取付座を治具に合わせて組み、寸法を確かめながら仮付け溶接する。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：対角寸法、直角度、ルートギャップ

### OP30 本溶接（接合）

主桁と横桁、取付座を溶接する。長い直線の継手はサブマージアーク溶接や溶接ロボット、入り組んだ部分は半自動溶接で行う。

- **設備**：[サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)、[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)
- **検査**：—
- **管理ポイント**：溶接順序（ひずみの抑え込み）、予熱・パス間温度、脚長と溶込み

### OP40 溶接部検査（検査）

外観と脚長を確かめ、荷重のかかる主要継手は磁粉探傷や超音波探傷で割れや溶込み不良を調べる。

- **設備**：—
- **検査**：[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)、[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：割れ、溶込み不良、アンダーカット

### OP50 応力除去（熱処理）

溶接で残った応力が、後の機械加工や運転中にひずみとして出ないよう、大型のものや精度の厳しいものは炉で600℃前後に加熱して応力を抜く。振動を加えて応力をならす方法をとる工場もある。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：—
- **管理ポイント**：加熱温度・保持時間、昇温・冷却の速さ、炉内の温度分布

### OP60 ひずみ取り・ブラスト（表面処理）

溶接ひずみをガス加熱やプレスで直し、ショットブラストでスケールとスパッタを落として塗装の下地をつくる。

- **設備**：[ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)
- **検査**：—
- **管理ポイント**：平面度・ねじれ、除錆の程度、表面粗さ（塗料の食いつき）

### OP70 取付座面の加工（切削）

機関・発電機・防振装置の取付座を同じ段取りで削って高さと平面度をそろえ、取付ボルト穴をあける。座面がそろうほど、芯出しのライナ調整が少なくて済む。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：座面の平面度・相対高さ（0.1mm級）、穴位置、ねじの品質

### OP80 タンク内蔵形の漏れ試験（検査）

燃料タンクを内蔵する形は、空気圧や水張りで溶接線から漏れがないか確かめる。

- **設備**：—
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：試験圧・保持時間、溶接線の漏れ、仕切り板の漏れ

### OP90 寸法検査（検査）

座面の相対高さと平面度、穴の位置、全長・対角を測って記録する。

- **設備**：—
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：座面の相対高さ、穴ピッチ、全長・対角

### OP100 塗装（塗装）

防錆の下塗り・中塗り・上塗りを重ね、屋外に置くものは厚膜の重防食塗装にする。機械加工した座面はマスキングして防錆油を塗る。

- **設備**：[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)、[乾燥・焼付炉](https://ygms3208.github.io/equipment/paint-curing-oven/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：総膜厚（仕様により百数十〜300μm前後）、塗り重ね間隔、温湿度

## この部品で使う設備

加工・生産設備

- [アーク溶接機（半自動・TIG） ×2](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

- [門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)

- [ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)

- [乾燥・焼付炉](https://ygms3208.github.io/equipment/paint-curing-oven/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)

- [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)

- [プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)

検査・測定・試験機

- [レーザトラッカ ×2](https://ygms3208.github.io/equipment/laser-tracker/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)

## 発電機セット共通台床（ベースフレーム）の加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[自動車の塗装とは](https://ygms3208.github.io/methods/painting/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

---
出典：製造工程図鑑「発電機セット共通台床（ベースフレーム）の製造工程」https://ygms3208.github.io/parts/genset-base-frame/（更新 2026-10-19、CC BY-NC 4.0）
