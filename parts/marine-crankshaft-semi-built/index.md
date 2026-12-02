---
title: "舶用クランク軸（組立式）の製造工程｜鍛造から研削まで11工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/marine-crankshaft-semi-built/
description: "舶用クランク軸（組立式）は鍛造→熱処理→切削→研削の流れでつくられる。全11工程の内容と、使う工作機械・検査機、水素量（白点の防止）などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用2ストローク低速主機](https://ygms3208.github.io/systems/marine-two-stroke-engine/)

# 舶用クランク軸（組立式）の製造工程

舶用クランク軸（組立式）

スロー：鍛鋼または鋳鋼（炭素鋼・低合金鋼）／主軸（ジャーナル）：鍛鋼

（図：舶用クランク軸（組立式）のイメージ（模式図））

- 工程：11
- 加工・生産設備：10
- 検査・測定：7
- 業界 舶用エンジン

ピン（クランクピン）と左右のウェブを一体にした「スロー」に、別につくった主軸を焼ばめでつなぐ組立式（セミビルト）が主流。全長10〜25m級・重さ数十〜300t級で、焼ばめ部はキーやピンを使わず、締め代の摩擦だけでトルクを伝える。

## 11の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 舶用クランク軸（組立式）の工程と設備

### OP10 鋼塊の製造（素材）

電気炉で溶かした鋼を取鍋精錬・真空脱ガスし、数十〜数百tの大型鋼塊に鋳込む。

- **設備**：[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)
- **検査**：[材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)
- **管理ポイント**：水素量（白点の防止）、非金属介在物、偏析

### OP20 スローの鍛造（鍛造）

加熱した鋼塊を大型の自由鍛造プレスで鍛える。厚板状に鍛えて外形を切り出す方法、鍛流線（ファイバ）がピンとウェブに沿うよう型の中で曲げ・据え込む方法、鋳鋼でつくる方法がある。

- **設備**：[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)、[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：鍛錬比、鍛流線の連続性、鍛造温度、内部欠陥

### OP30 熱処理（熱処理）

大型の台車炉で焼ならし・焼戻し（または焼入れ焼戻し）を行い、組織を整えて所定の強度と靱性を出す。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)、[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：引張強さ・衝撃値（船級立会の材料試験）、硬さの均一性、組織

### OP40 超音波探傷（検査）

荒加工した鍛鋼品の全体を超音波で調べ、内部の欠陥を確かめる。

- **設備**：—
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：欠陥の大きさ・位置、探傷範囲、判定基準（船級・設計元）

### OP50 スローの荒加工・ピン加工（切削）

スローの外形を荒削りした後、ピンの中心で回るよう偏心させてつかみ、釣合いおもりを付けて大型旋盤でピンを旋削する。工具側がピンの周りを回る専用機を使う工場もある。

- **設備**：[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)、[クランクシャフトミラー](https://ygms3208.github.io/equipment/crankshaft-milling-machine/)
- **検査**：—
- **管理ポイント**：ピン径・真円度、ピンとウェブ穴の平行度、フィレットの形状

### OP60 ウェブ穴（焼ばめ穴）の加工（切削）

主軸を差し込むウェブの穴を、締め代を見込んだ寸法に精密に中ぐりする。ピンとの距離（ストロークの半分）もここで決まる。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：穴径と締め代（軸径の1/600前後が目安）、穴の真円度・円筒度、ピンとの中心距離

### OP70 主軸の加工（切削）

鍛造した主軸を大型旋盤で荒・中仕上げし、焼ばめ部の外径をウェブ穴に合わせて仕上げる。後端の主軸はスラストカラーを一体で持つものが多い。

- **設備**：[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)
- **検査**：—
- **管理ポイント**：焼ばめ部の外径（締め代の確保）、表面粗さ、スラストカラーの振れ

### OP80 焼ばめ組立（組立）

ウェブを誘導加熱などで300℃台に温めて穴を広げ、主軸を差し込んで冷やし固める。各スローの位相（角度）を治具と測定で合わせながら順に組む。

- **設備**：[誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)、[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：加熱温度と温度むら、位相角、差込みの速さ（途中で固着させない）、ずれ確認用の合いマーク

### OP90 主軸の仕上げ旋削（切削）

組み上がった軸全体を大型旋盤で回し、主軸の外径を仕上げ削りして一直線にそろえる。

- **設備**：[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)
- **検査**：—
- **管理ポイント**：主軸の同軸度・振れ、径寸法、焼ばめ部への影響

### OP100 主軸・ピンの研磨（研削）

研磨ベルトや砥石を押し当てる装置で主軸とピンの表面を磨き、軸受の油膜に合った粗さにする。

- **設備**：[超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：表面粗さ（Ra0.4μm以下が目安）、形状の崩れ、傷

### OP110 最終検査（検査）

主軸の振れ、ピンの位相とストローク、各部の寸法を測って記録し、表面を探傷する。船級協会の立会検査を受ける。

- **設備**：—
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：主軸の振れ、ピンの位相角・ストローク、表面欠陥、船級立会の記録

## この部品で使う設備

加工・生産設備

- [大型旋盤（重切削） ×3](https://ygms3208.github.io/equipment/heavy-duty-lathe/)

- [天井クレーン（大型） ×2](https://ygms3208.github.io/equipment/overhead-crane/)

- [クランクシャフトミラー](https://ygms3208.github.io/equipment/crankshaft-milling-machine/)

- [超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)

検査・測定・試験機

- [レーザトラッカ ×2](https://ygms3208.github.io/equipment/laser-tracker/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)

- [材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)

## 舶用クランク軸（組立式）の加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)

---
出典：製造工程図鑑「舶用クランク軸（組立式）の製造工程」https://ygms3208.github.io/parts/marine-crankshaft-semi-built/（更新 2026-10-19、CC BY-NC 4.0）
