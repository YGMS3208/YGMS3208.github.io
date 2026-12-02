---
title: "主機台板（溶接構造）の製造工程｜鋳造から切削まで10工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/low-speed-engine-bedplate/
description: "主機台板（溶接構造）は鋳造→接合→熱処理→切削の流れでつくられる。全10工程の内容と、使う工作機械・検査機、船級承認材との照合などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用2ストローク低速主機](https://ygms3208.github.io/systems/marine-two-stroke-engine/)

# 主機台板（溶接構造）の製造工程

主機台板（溶接構造）

圧延鋼板（厚板）＋鋳鋼製の主軸受台

（図：主機台板（溶接構造）のイメージ（模式図））

- 工程：10
- 加工・生産設備：10
- 検査・測定：5
- 業界 舶用エンジン

機関の最下部でクランク軸の主軸受を支え、船体の機関台に据え付ける土台。厚板を溶接した長い箱形構造に鋳鋼の軸受台を組み込んだもので、全長10〜20m超・重さ数十〜数百t。輸送や設備の都合で分割して製作することもある。

## 10の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 主機台板（溶接構造）の工程と設備

### OP10 鋼板の受入・切断・開先加工（素材）

厚さ数十〜百数十mmの鋼板を受け入れ、NC切断機で部材の形に切り出して溶接用の開先を付ける。

- **設備**：[プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)
- **検査**：[材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)
- **管理ポイント**：船級承認材との照合、切断面の硬化・ノッチ、開先角度・ルート面、部材番号の転記（トレーサビリティ）

### OP20 軸受台の鋳造・荒加工（鋳造）

主軸受を受ける軸受台（ベアリングサポート）を鋳鋼でつくり、溶接前に開先と基準面を荒加工して内部を探傷する。

- **設備**：[自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：鋳造欠陥（巣・割れ）、溶接性（炭素当量）、開先寸法、取り代

### OP30 組立・本溶接（接合）

縦通桁（ロンジガーダ）と横桁、軸受台を定盤上で組み、予熱しながら多層盛りで溶接する。長い直線継手はサブマージアーク溶接、入り組んだ部分は炭酸ガス・MAG溶接で行う。

- **設備**：[サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)、[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)、[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：予熱・パス間温度、溶接順序（ひずみ）、溶込み不良・割れ、溶接施工法と溶接士の承認

### OP40 溶接部の非破壊検査（検査）

主要な突合せ溶接やすみ肉溶接の内部と表面の欠陥を、超音波・磁粉などで調べる。

- **設備**：—
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)、[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)
- **管理ポイント**：欠陥の判定基準（船級規則・設計元の基準）、検査範囲、補修溶接後の再検査

### OP50 応力除去焼鈍（熱処理）

溶接で残った応力を除き、後の加工で形が狂わないよう、大型の台車炉で全体を600℃前後に加熱して徐冷することが多い。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：—
- **管理ポイント**：加熱・保持温度と時間、昇温・冷却速度、炉内の温度むら、焼鈍後の変形量

### OP60 墨出し・取り代の確認（検査）

加工の前に全体の形と取り代を測り、主軸受穴の中心線や加工の基準面を決める。

- **設備**：—
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：取り代の配分、溶接ひずみ・焼鈍後の変形、基準面の設定

### OP70 上下面・合わせ面の加工（切削）

船体の機関台に据える下面、架構を載せる上面、分割部の合わせ面を、長尺のまま門形の大型機でフライス加工する。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：上面の平面度、上下面の平行度、合わせ面の直角度、段取り替えの回数

### OP80 主軸受穴のラインボーリング（切削）

軸受台に軸受キャップを締めた状態で、全気筒の主軸受穴を一直線に中ぐりする。長い中ぐり棒を途中の軸受で支えて通しで削る方法と、床上形横中ぐりで1穴ずつ移動して削る方法がある。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：主軸受穴中心の一直線度（全長で数十μm〜0.1mm級）、穴径・真円度、キャップ合わせ面のすき間、加工中の温度変化

### OP90 スラスト受け・タイボルト座の加工（切削）

後端のスラスト軸受（プロペラの推力を船体へ伝える）の受け面と、上の構造と締め付けるタイボルトのねじ穴・座面を加工する。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：スラスト受け面と主軸受穴の直角度、タイボルト穴の位置、ねじ精度

### OP100 最終検査・清掃・防錆（検査）

主要寸法を測って記録し、油が流れる内部の切粉や砂を除いて防錆する。主要な検査には船級協会の検査員が立ち会う。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：寸法記録（検査成績書）、内部の清浄度、防錆、船級検査記録

## この部品で使う設備

加工・生産設備

- [横中ぐりフライス盤 ×4](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)

- [サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)

- [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)

- [プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)

- [アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

検査・測定・試験機

- [レーザトラッカ ×3](https://ygms3208.github.io/equipment/laser-tracker/)

- [超音波探傷装置 ×2](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)

## 主機台板（溶接構造）の加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[鋳造とは](https://ygms3208.github.io/methods/casting/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

---
出典：製造工程図鑑「主機台板（溶接構造）の製造工程」https://ygms3208.github.io/parts/low-speed-engine-bedplate/（更新 2026-10-19、CC BY-NC 4.0）
