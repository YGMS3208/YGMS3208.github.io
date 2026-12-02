---
title: "低速機関排気弁（油圧駆動）の製造工程｜鍛造から研削まで10工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/
description: "低速機関排気弁（油圧駆動）は鍛造→熱処理→表面処理→切削→…の流れでつくられる。全10工程の内容と、使う工作機械・検査機、鍛造温度の範囲（Ni基合金は狭い）などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用2ストローク低速主機](https://ygms3208.github.io/systems/marine-two-stroke-engine/)

# 低速機関排気弁（油圧駆動）の製造工程

低速機関排気弁（油圧駆動）

弁棒（スピンドル）：Ni基耐熱合金・耐熱鋼／弁座（ボトムピース）：鋼＋硬化肉盛り／弁箱：鋳鉄・鋳鋼

（図：低速機関排気弁（油圧駆動）のイメージ（模式図））

- 工程：10
- 加工・生産設備：13
- 検査・測定：5
- 業界 舶用エンジン

シリンダカバーの中央に1本だけ付く大きな排気弁。油圧で押し下げて開け、空気ばねで閉じる。傘の直径は数百mmで、高温の燃焼ガスと腐食性の燃焼生成物にさらされるため、耐熱合金と弁座の肉盛りが要になる。

## 10の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 低速機関排気弁（油圧駆動）の工程と設備

### OP10 スピンドルの鍛造（鍛造）

Ni基耐熱合金または耐熱鋼の棒材を加熱し、傘部を据込み鍛造する。電気アプセットで端部をふくらませてから型で鍛造する方法もある。

- **設備**：[アプセッタ（電気アプセット）](https://ygms3208.github.io/equipment/electric-upsetter/)、[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：鍛造温度の範囲（Ni基合金は狭い）、結晶粒の大きさ、割れ

### OP20 溶体化・時効処理（熱処理）

Ni基合金は溶体化処理の後に時効処理を行い、高温での強度を出す。

- **設備**：[溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：温度と保持時間、結晶粒度、硬さ

### OP30 弁座部の肉盛り・クラッド（表面処理）

耐熱鋼のスピンドルでは、弁座面にNi基・Co基の合金を溶接肉盛りするか、合金粉末をHIPで一体に接合して、耐食性と耐摩耗性を上げる（方式は設計による）。

- **設備**：[PTA肉盛り溶接機](https://ygms3208.github.io/equipment/pta-hardfacing-machine/)、[熱間等方圧加圧装置（HIP）](https://ygms3208.github.io/equipment/hot-isostatic-press/)
- **検査**：[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)
- **管理ポイント**：肉盛り層の厚さと希釈、割れ・ピンホール、硬さ

### OP40 スピンドルの旋削（切削）

長さ1〜2m級の大型NC旋盤で、傘部、弁棒、回転用の羽根（設計による）を削る。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：傘部の形、弁棒の径と真直度、研削取り代

### OP50 弁棒の表面処理（表面処理）

弁棒がガイドと滑る部分に、溶射やめっきなどで硬い皮膜を付ける（方法は設計による）。

- **設備**：[溶射装置](https://ygms3208.github.io/equipment/thermal-spray-system/)、[めっき設備](https://ygms3208.github.io/equipment/plating-line/)
- **検査**：—
- **管理ポイント**：皮膜の厚さ・密着、硬さ、気孔

### OP60 弁座面・弁棒の研削（研削）

傘の弁座面を決められた角度で研削し、弁棒の外径を円筒研削で仕上げる。

- **設備**：[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)
- **管理ポイント**：弁座角度、弁棒と弁座の振れ、表面粗さ

### OP70 ボトムピース（弁座）の製作（切削）

冷却水路を持つ鋼の弁座リングを立形旋盤で加工し、弁座面を肉盛りや焼入れで硬くしてから研削する。

- **設備**：[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)、[PTA肉盛り溶接機](https://ygms3208.github.io/equipment/pta-hardfacing-machine/)
- **検査**：—
- **管理ポイント**：弁座の硬さ・肉盛り品質、冷却水路の水圧試験、合わせ面の平面度

### OP80 弁箱の加工（切削）

排気の通路と冷却水路を持つ鋳物の弁箱を加工し、弁棒ガイドの穴を仕上げる。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)、[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：ガイド穴と弁座はめあい部の同軸度、冷却水路の水圧試験、鋳造欠陥

### OP90 油圧駆動部・空気ばねの加工（切削）

弁を押し開ける油圧シリンダとピストン、弁を閉じる空気ばねのシリンダを加工し、内面を仕上げる。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)
- **検査**：—
- **管理ポイント**：内径の精度と粗さ（漏れ）、ピストンとのすき間、シール溝の寸法

### OP100 組立・作動試験（組立）

組み立てた排気弁に油圧と空気を送って開閉させ、リフト量、閉じる速さ、漏れを確かめる。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：弁座の当たり（気密）、開閉時間とリフト、油・空気の漏れ

## この部品で使う設備

加工・生産設備

- [NC旋盤 ×2](https://ygms3208.github.io/equipment/cnc-lathe/)

- [立形旋盤 ×2](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [PTA肉盛り溶接機 ×2](https://ygms3208.github.io/equipment/pta-hardfacing-machine/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [アプセッタ（電気アプセット）](https://ygms3208.github.io/equipment/electric-upsetter/)

- [溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [溶射装置](https://ygms3208.github.io/equipment/thermal-spray-system/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [熱間等方圧加圧装置（HIP）](https://ygms3208.github.io/equipment/hot-isostatic-press/)

検査・測定・試験機

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

## 低速機関排気弁（油圧駆動）の加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)

---
出典：製造工程図鑑「低速機関排気弁（油圧駆動）の製造工程」https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/（更新 2026-10-19、CC BY-NC 4.0）
