---
title: "中速機関シリンダヘッドの製造工程｜鋳造から切削まで11工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/medium-speed-engine-cylinder-head/
description: "中速機関シリンダヘッドは鋳造→切削の流れでつくられる。全11工程の内容と、使う工作機械・検査機、中子の位置ずれ（肉厚の偏り）などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用4ストローク中速機関](https://ygms3208.github.io/systems/marine-medium-speed-engine/)

# 中速機関シリンダヘッドの製造工程

中速機関シリンダヘッド

ねずみ鋳鉄・ダクタイル鋳鉄・CV黒鉛鋳鉄（バーミキュラ鋳鉄）

（図：中速機関シリンダヘッドのイメージ（模式図））

- 工程：11
- 加工・生産設備：10
- 検査・測定：9
- 業界 舶用エンジン

1気筒に1個ずつ載る燃焼室のふたで、吸気2・排気2の弁と中央の燃料弁を収め、4〜6本の太いスタッドで油圧締付けされる。燃焼面のすぐ裏を冷やす複雑な水路を持ち、重さは数百kg〜1t超。

## 11の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 中速機関シリンダヘッドの工程と設備

### OP10 中子造型・造型（鋳造）

吸排気ポート、冷却水路、燃料弁穴まわりを形づくる多数の中子を組み合わせ、自硬性砂などの砂型に組み込む。

- **設備**：[中子造型機](https://ygms3208.github.io/equipment/core-shooter/)、[自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)
- **検査**：—
- **管理ポイント**：中子の位置ずれ（肉厚の偏り）、中子からのガス、砂の強度

### OP20 溶解・注湯（鋳造）

合金を加えた鋳鉄を誘導炉で溶かし、接種や球状化（CV化）処理をして注湯する。燃焼面は高温と圧力を繰り返し受けるため、黒鉛の形と強度の管理が重要。

- **設備**：[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)、[溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)
- **検査**：[溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)
- **管理ポイント**：成分、注湯温度、燃焼面の組織（黒鉛形状）

### OP30 砂落とし・ショット（鋳造）

細い水路に詰まった中子砂を振動とショットで落とし、内視鏡で残砂がないか確かめる。

- **設備**：[砂落とし・湯口切断機](https://ygms3208.github.io/equipment/shakeout-degating-machine/)、[ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：残砂、鋳肌、鋳造欠陥

### OP40 鋳物検査（検査）

試験片で強度を、硬さ試験機で硬さを確かめ、燃焼面や弁座まわりの表面欠陥を磁粉探傷で調べる。

- **設備**：—
- **検査**：[材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)、[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：引張強さ、硬さ、表面の割れ・巣

### OP50 基準面・燃焼面の加工（切削）

燃焼面（火炎面）と上面・側面の基準を加工し、スタッド穴と吸排気管の取付面を加工する。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：—
- **管理ポイント**：燃焼面の平面度と粗さ、スタッド穴の位置、取付面の直角度

### OP60 弁座・弁ガイド穴・燃料弁穴の加工（切削）

弁座リングと弁ガイドがはまる穴、燃料弁の穴を同じ段取りで精密に中ぐりし、互いの同軸度をそろえる。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：弁座穴とガイド穴の同軸度（0.02mm前後）、はめあい寸法、燃料弁穴の位置

### OP70 冷却穴の深穴加工（切削）

燃焼面のすぐ裏を冷やすため、外側から斜めに多数の冷却穴をあける機種がある。

- **設備**：[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)
- **検査**：—
- **管理ポイント**：穴の位置と角度、燃焼面までの残り肉厚、穴の貫通と交差、切粉の残り

### OP80 水圧試験（検査）

冷却水の通路に圧力をかけ、燃焼室側や吸排気ポートへのにじみがないかを確かめる。

- **設備**：—
- **検査**：[水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)
- **管理ポイント**：試験圧力と保持時間、漏れ・にじみの有無、試験後の水抜きと防錆

### OP90 弁座リング・弁ガイドの組付け（組立）

耐熱鋼に硬い合金を盛った弁座リングを液体窒素で冷やして縮め、締めしろをもって穴にはめ込む（冷やしばめ）。弁ガイドも圧入する。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)、[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)
- **検査**：—
- **管理ポイント**：締めしろ、冷却温度、座の浮き

### OP100 弁座の仕上げ（切削）

組み付けた弁座の当たり面を、ガイド穴を基準に仕上げ削り・研削して角度と振れをそろえる。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：弁座の角度と振れ、当たり幅、表面粗さ

### OP110 弁・動弁部品の組付けと気密確認（組立）

吸排気弁、ばね、弁回転装置などを組み付け、弁と座の当たりを負圧をかけて確かめる。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：弁の当たり（気密）、組付け漏れ、部品の向き

## この部品で使う設備

加工・生産設備

- [横形マシニングセンタ ×3](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [専用組立機 ×2](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)

- [中子造型機](https://ygms3208.github.io/equipment/core-shooter/)

- [砂落とし・湯口切断機](https://ygms3208.github.io/equipment/shakeout-degating-machine/)

- [ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)

- [圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)

- [自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)

検査・測定・試験機

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)

- [材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)

- [水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)

## 中速機関シリンダヘッドの加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)

---
出典：製造工程図鑑「中速機関シリンダヘッドの製造工程」https://ygms3208.github.io/parts/medium-speed-engine-cylinder-head/（更新 2026-10-19、CC BY-NC 4.0）
