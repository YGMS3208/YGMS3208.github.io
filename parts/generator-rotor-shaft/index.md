---
title: "同期発電機 回転子軸の製造工程｜鍛造から研削まで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/generator-rotor-shaft/
description: "同期発電機回転子軸は鍛造→熱処理→切削→研削の流れでつくられる。全7工程の内容と、使う工作機械・検査機、鍛造温度などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[同期発電機](https://ygms3208.github.io/systems/synchronous-generator/)

# 同期発電機 回転子軸の製造工程

同期発電機 回転子軸

機械構造用炭素鋼（S45C相当）・低合金鋼（SCM440相当など）の鍛鋼品

（図：同期発電機 回転子軸のイメージ（模式図））

- 工程：7
- 加工・生産設備：6
- 検査・測定：5
- 業界 データセンター向け非常用発電

回転子鉄心・励磁機・冷却ファン・カップリングを支える段付きの軸。数百kVA〜数MVA級で長さ2〜4m前後、太い部分の直径150〜400mm前後。エンジンに直結する単軸受形は、機関側のカップリング円板をエンジンのフライホイールにボルトで留め、反対側だけを軸受で支える。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 同期発電機 回転子軸の工程と設備

### OP10 自由鍛造（鍛造）

鋼片を加熱し、自由鍛造プレスで延ばして段付きの軸形状に近づける。小さめの軸は丸棒から削り出すこともある。

- **設備**：[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)
- **検査**：—
- **管理ポイント**：鍛造温度、鍛錬比（鍛えの量）、内部欠陥

### OP20 熱処理（熱処理）

焼ならし、または焼入れ焼戻し（調質）で組織を整え、強さと粘りを出す。軸端の余長部から試験片を取り、引張・衝撃試験を行うこともある。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)、[材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)
- **管理ポイント**：硬さ・引張強さ、組織、熱処理による曲がり

### OP30 荒旋削・超音波探傷（切削）

両センタと振れ止めで支えて黒皮を落とし、段付き形状に荒削りする。滑らかになった面から超音波を当て、内部の割れや介在物を調べる。

- **設備**：[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：取り代の残し方、曲がり、内部欠陥の大きさ・位置

### OP40 仕上げ旋削（切削）

鉄心の嵌合部、軸受部、カップリング取付部、励磁機の取付部を仕上げる。各部の同軸度をそろえるため、同じセンタ基準で続けて削る。

- **設備**：[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)
- **検査**：—
- **管理ポイント**：嵌合部の径（締め代）、各部の振れ・同軸度、表面粗さ

### OP50 軸受部の研削（研削）

転がり軸受がはまる部分やシール面を研削で仕上げる。旋削仕上げのままとすることも多い。

- **設備**：[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：—
- **管理ポイント**：軸受部の径・真円度、表面粗さ、振れ

### OP60 キー溝・穴加工（切削）

鉄心の回り止めのキー溝、カップリングハブ取付面のボルト穴、軸端のタップを加工する。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：キー溝の幅・位置・平行度、穴の位置

### OP70 最終検査（検査）

各部の径と振れを測り、磁粉探傷で表面の割れを確かめる。

- **設備**：—
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：径寸法、振れ、表面の割れ

## この部品で使う設備

加工・生産設備

- [大型旋盤（重切削） ×2](https://ygms3208.github.io/equipment/heavy-duty-lathe/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)

## 同期発電機 回転子軸の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「同期発電機 回転子軸の製造工程」https://ygms3208.github.io/parts/generator-rotor-shaft/（更新 2026-10-19、CC BY-NC 4.0）
