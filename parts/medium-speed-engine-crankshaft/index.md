---
title: "中速機関クランク軸（一体鍛造）の製造工程｜鍛造から研削まで13工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/medium-speed-engine-crankshaft/
description: "中速機関クランク軸（一体鍛造）は鍛造→切削→熱処理→研削の流れでつくられる。全13工程の内容と、使う工作機械・検査機、水素量などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用4ストローク中速機関](https://ygms3208.github.io/systems/marine-medium-speed-engine/)

# 中速機関クランク軸（一体鍛造）の製造工程

中速機関クランク軸（一体鍛造）

Cr-Mo鋼・Ni-Cr-Mo鋼（調質）

（図：中速機関クランク軸（一体鍛造）のイメージ（模式図））

- 工程：13
- 加工・生産設備：17
- 検査・測定：7
- 業界 舶用エンジン

ピストンの力を回転に変える主軸で、長さ3〜10m級、重さ数t〜数十t。1本の鋼塊から鍛えた一体形が多く、ピン・ジャーナルの直径は数百mm級、真円度は0.01〜0.02mm前後が求められる。

## 13の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 中速機関クランク軸（一体鍛造）の工程と設備

### OP10 製鋼・鋼塊（素材）

電気炉で溶かした鋼を取鍋精錬と真空脱ガスで清浄にし、数十tの鋼塊（インゴット）に鋳込む。水素や介在物を減らすことが、後の超音波探傷に合格する前提になる。

- **設備**：[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)、[溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)
- **検査**：[溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)
- **管理ポイント**：水素量、非金属介在物、成分（C・Cr・Ni・Mo）、偏析

### OP20 自由鍛造（据え込み・伸ばし）（鍛造）

鋼塊を1,200℃前後に加熱し、大型プレスで据え込みと伸ばしを繰り返して内部の空隙を圧着させ、軸状の素材にする。

- **設備**：[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)
- **検査**：—
- **管理ポイント**：鍛錬成形比、加熱温度、内部欠陥の圧着、寸法の削り代

### OP30 スローの成形（鍛造）

比較的小さいものは型鍛造で、大きいものは専用の型装置を付けたプレスでピン部を1スローずつ据え込み・曲げて、鍛流線（ファイバ）がクランクの形に沿って途切れない素材にする。ブロック状に鍛えた素材からスローを削り出す方法もある。

- **設備**：[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)、[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：鍛流線の連続性、スローの位相、欠肉・かぶり

### OP40 予備熱処理・荒削り（切削）

焼ならしと水素を抜く徐冷で組織を整え、焼入れの効果を中心まで届かせるため、調質の前に大型旋盤で外形を荒削りしておく。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)、[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)
- **検査**：—
- **管理ポイント**：削り代の残し方、曲がり、組織の均一さ

### OP50 焼入れ焼戻し（調質）（熱処理）

竪型炉に吊り下げて加熱し、焼入れ槽に沈めて焼き入れ、焼戻しで必要な強さとねばさを出す。吊り下げるのは自重による曲がりを防ぐため。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：—
- **管理ポイント**：焼入れの冷却速度、焼戻し温度、硬さのばらつき、曲がり

### OP60 材料試験・超音波探傷（検査）

軸端に残した試験部を切り出して引張・衝撃試験を行い、全体を超音波で探傷して内部欠陥を調べる。船級協会の検査員が立ち会うことが多い。

- **設備**：—
- **検査**：[材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)、[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)、[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：引張強さ・耐力・衝撃値、内部欠陥の大きさと位置、硬さ

### OP70 ジャーナル・フランジの旋削（切削）

大型旋盤でジャーナル、フランジ、軸端を中仕上げ・仕上げ旋削する。複数の振れ止めで支え、自重によるたわみを抑える。

- **設備**：[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)
- **検査**：—
- **管理ポイント**：ジャーナルの同軸度（振れ）、自重たわみ、仕上げ削り代

### OP80 ピンの加工（切削）

ピンはジャーナルと中心がずれているため、ピン中心で回るよう偏心させて取り付けて旋削するか、工作物をゆっくり回しながら工具を追従させる旋回フライス（ホワーリング）で削る。

- **設備**：[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)、[クランクシャフトミラー](https://ygms3208.github.io/equipment/crankshaft-milling-machine/)
- **検査**：—
- **管理ポイント**：ピンの行程（ストローク）と位相角、ピンとジャーナルの平行度、フィレット（すみ肉）の形状

### OP90 油穴・取付け穴の加工（切削）

ジャーナルからピンへ潤滑油を送る斜めの油穴を深穴加工し、出口の角を丸めて応力集中を避ける。釣合い重り（カウンタウェイト）の取付けねじ穴もあける。

- **設備**：[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)、[バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)
- **検査**：—
- **管理ポイント**：穴の位置と角度、出口の丸み（R）、交差部のバリ

### OP100 表面硬化（機種による）（熱処理）

負荷の高い機関では、ピン・ジャーナルを高周波焼入れしたり、全体を窒化したりして摩耗と疲労に強くする。調質のままで使う機種も多い。

- **設備**：[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)、[窒化・軟窒化炉](https://ygms3208.github.io/equipment/nitriding-furnace/)
- **検査**：[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：硬化層深さ、焼割れ、焼入れによる曲がり

### OP110 ピン・ジャーナルの研削・研磨（研削）

大型のクランクシャフト研削盤でジャーナルとピンを研削し、ベルトや砥石で研磨して油膜が安定するなめらかな面にする（表面硬化しないものは、仕上げ旋削の後に研磨だけで仕上げる工場もある）。

- **設備**：[クランクシャフト研削盤](https://ygms3208.github.io/equipment/crankshaft-grinder/)、[超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)
- **検査**：[インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)
- **管理ポイント**：径・真円度・円筒度（0.01mm前後）、表面粗さ（Ra0.2〜0.4μm前後）、研削焼け、ピンの位相

### OP120 釣合い重りの取付け・バランス（検査）

釣合い重りを別に取り付ける機種では、ボルトを油圧で伸ばして締め、必要に応じて大型のバランシングマシンで回転のつり合いを確かめて修正する。

- **設備**：[油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)、[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **検査**：—
- **管理ポイント**：ボルトの伸び（締付け力）、残留アンバランス、重りの取付け位置

### OP130 最終検査（検査）

磁粉探傷で表面の割れを確かめ、各部の寸法・振れ・ピンの位相を測って記録し、船級協会の検査を受ける。

- **設備**：—
- **検査**：[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)、[シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)
- **管理ポイント**：表面割れ、寸法と振れの記録、ピンの位相、検査記録の完備

## この部品で使う設備

加工・生産設備

- [大型旋盤（重切削） ×3](https://ygms3208.github.io/equipment/heavy-duty-lathe/)

- [焼鈍・焼ならし炉 ×2](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [自由鍛造プレス（大型） ×2](https://ygms3208.github.io/equipment/open-die-forging-press/)

- [クランクシャフトミラー](https://ygms3208.github.io/equipment/crankshaft-milling-machine/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [クランクシャフト研削盤](https://ygms3208.github.io/equipment/crankshaft-grinder/)

- [超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)

- [バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [窒化・軟窒化炉](https://ygms3208.github.io/equipment/nitriding-furnace/)

- [バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)

検査・測定・試験機

- [磁粉探傷装置 ×2](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)

- [シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)

- [材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)

## 中速機関クランク軸（一体鍛造）の加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[鍛造とは](https://ygms3208.github.io/methods/forging/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)

---
出典：製造工程図鑑「中速機関クランク軸（一体鍛造）の製造工程」https://ygms3208.github.io/parts/medium-speed-engine-crankshaft/（更新 2026-10-19、CC BY-NC 4.0）
