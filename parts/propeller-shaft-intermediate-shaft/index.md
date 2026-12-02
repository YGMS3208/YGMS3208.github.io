---
title: "プロペラ軸・中間軸の製造工程｜鍛造から切削まで10工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/propeller-shaft-intermediate-shaft/
description: "プロペラ軸・中間軸は鍛造→熱処理→切削→表面処理の流れでつくられる。全10工程の内容と、使う工作機械・検査機、鍛錬比などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用推進系](https://ygms3208.github.io/systems/marine-propulsion/)

# プロペラ軸・中間軸の製造工程

プロペラ軸・中間軸

炭素鋼・低合金鋼（鍛鋼）

（図：プロペラ軸・中間軸のイメージ（模式図））

- 工程：10
- 加工・生産設備：8
- 検査・測定：6
- 業界 舶用エンジン

機関からプロペラまで動力を伝える長い軸。直径300mm前後〜1m級・長さ5〜15m級・重さ数t〜数十tで、両端のフランジやプロペラをはめるテーパ部を高い精度で仕上げる。可変ピッチプロペラ用は中心に油を通す穴をあける。

## 10の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## プロペラ軸・中間軸の工程と設備

### OP10 鋼塊・自由鍛造（鍛造）

大型鋼塊を加熱し、自由鍛造プレスで延ばしてフランジ付きの長い軸にする。

- **設備**：[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)、[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：鍛錬比、フランジ部の成形、内部欠陥

### OP20 熱処理（熱処理）

焼ならし・焼戻しで組織を整える。長い軸は曲がりを防ぐため立てて処理することがある。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：[材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)、[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：引張強さ・衝撃値（船級立会）、曲がり、組織

### OP30 超音波探傷（検査）

荒削りした軸の全長を超音波で調べる。

- **設備**：—
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：欠陥の大きさ・位置、判定基準

### OP40 荒旋削（切削）

大型旋盤で全長を荒削りし、曲がりと取り代を確かめる。

- **設備**：[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)
- **検査**：—
- **管理ポイント**：取り代、曲がり、旋削中の熱変形

### OP50 中心穴の深穴加工（切削）

可変ピッチプロペラ用の軸は、油管を通す中心の深穴をBTA方式で全長にわたってあける。

- **設備**：[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)
- **検査**：—
- **管理ポイント**：穴の曲がり・偏心、表面粗さ、切りくずの排出

### OP60 仕上げ旋削（切削）

軸受部、フランジ、プロペラをはめるテーパ部を仕上げ削りする。

- **設備**：[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)
- **検査**：—
- **管理ポイント**：軸受部の径・真円度、フランジ面の振れ、テーパ角度

### OP70 テーパ部の測定・当たり確認（検査）

テーパ部の角度と径を測り、プロペラのボス穴や基準ゲージと合わせて当たりを確かめる。

- **設備**：—
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：当たり面積（規定の割合以上）、テーパ角度、表面粗さ

### OP80 フランジのボルト穴加工（切削）

軸どうしを結合するフランジのボルト穴を、相手のフランジと合わせた状態で中ぐり・リーマ仕上げする。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：穴の位置とはめあい、フランジ面の振れ、合いマーク

### OP90 シールライナ・防食（表面処理）

シール部に耐食性のライナ（スリーブ）を焼ばめやボルト締めで取り付け、海水に触れる部分を防食被覆する（方式は軸受の潤滑方式や設計による）。

- **設備**：[誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)、[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)
- **検査**：—
- **管理ポイント**：ライナのはめあい・振れ、被覆の健全性、ライナ表面の粗さ

### OP100 最終検査（検査）

振れと寸法を測り、表面を磁粉探傷する。船級協会が立ち会う。

- **設備**：—
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：振れ、寸法記録、表面欠陥、船級立会の記録

## この部品で使う設備

加工・生産設備

- [大型旋盤（重切削） ×2](https://ygms3208.github.io/equipment/heavy-duty-lathe/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)

- [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)

- [材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)

## プロペラ軸・中間軸の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)

---
出典：製造工程図鑑「プロペラ軸・中間軸の製造工程」https://ygms3208.github.io/parts/propeller-shaft-intermediate-shaft/（更新 2026-10-19、CC BY-NC 4.0）
