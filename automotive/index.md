---
title: "自動車部品の製造工程｜エンジン・駆動系・EVなど81部品｜製造工程図鑑"
url: https://ygms3208.github.io/automotive/
description: "1台に数万点の部品を使い、同じ部品を毎日数千〜数万個つくり続ける量産の産業。専用ラインと自動化、全数検査で、速さとばらつきの小ささを両立させる。収録系統：完成車工場、ボディ部品、エンジン、駆動系、シャシー、電動化ユニット、電装・電子、内装・安全部品…"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 自動車部品の製造工程

自動車

1台に数万点の部品を使い、同じ部品を毎日数千〜数万個つくり続ける量産の産業。専用ラインと自動化、全数検査で、速さとばらつきの小ささを両立させる。

[パワートレインを比べる](https://ygms3208.github.io/powertrain/)[工程マップを見る](https://ygms3208.github.io/map/)

- 系統：12
- 部品：81
- 工程：548
- 設備・検査機の種類：253

## 自動車の系統

- [01 完成車工場 車両組立の5工場 5 PARTS 36 OPS](https://ygms3208.github.io/systems/vehicle-assembly/)

- [02 ボディ部品 骨格・外板・一体鋳造 5 PARTS 22 OPS](https://ygms3208.github.io/systems/body/)

- [03 エンジン 鋳造・鍛造・精密機械加工の集合体 12 PARTS 105 OPS](https://ygms3208.github.io/systems/engine/)

- [04 駆動系 トランスミッション・デフ・ドライブシャフト 11 PARTS 77 OPS](https://ygms3208.github.io/systems/drivetrain/)

- [05 シャシー サスペンション・ブレーキ・ステアリング 14 PARTS 87 OPS](https://ygms3208.github.io/systems/chassis/)

- [06 電動化ユニット 電池・モータ・インバータ・e-Axle 12 PARTS 82 OPS](https://ygms3208.github.io/systems/electrified-powertrain/)

- [07 電装・電子 ハーネス・ECU・ランプ・センサ 5 PARTS 32 OPS](https://ygms3208.github.io/systems/electrical-electronics/)

- [08 内装・安全部品 シート・インパネ・トリム・エアバッグ 5 PARTS 34 OPS](https://ygms3208.github.io/systems/interior-safety/)

- [09 外装・ガラス バンパー・ガラス・シール 5 PARTS 27 OPS](https://ygms3208.github.io/systems/exterior/)

- [10 タイヤ・ホイール ゴムの成形加硫とアルミ鋳造 2 PARTS 16 OPS](https://ygms3208.github.io/systems/tires-wheels/)

- [11 熱マネジメント ラジエータ・空調・熱交換器 2 PARTS 11 OPS](https://ygms3208.github.io/systems/thermal-management/)

- [12 締結・共通部品 ボルト・焼結・軸受 3 PARTS 19 OPS](https://ygms3208.github.io/systems/fasteners-components/)

## 業界の構造

自動車は、完成車メーカーが車両の企画・設計と最終組立を担い、多くの部品を部品メーカー（サプライヤ）から調達してつくる。完成車メーカーに直接納める一次サプライヤが、ブレーキ・変速機・[シート](https://ygms3208.github.io/parts/seat/)などのまとまった機能部品（モジュール）を受け持ち、その下の二次・三次サプライヤが、鋳物・鍛造品・プレス部品・樹脂部品・ねじなどの単品をつくる。エンジン・変速機・車体のプレスと溶接・塗装・最終組立のように、車の性格を決める工程は完成車メーカーが自社の工場で行うことが多い。

## つくり方の特徴

- 量産と専用ライン: 1つの部品を年に数万〜数百万個つくるため、工程ごとに機械を並べた専用ラインを組み、部品を自動で搬送する。完成車の組立ラインでは、1台あたり1分前後で次の車が流れてくる例が多い。
- 自動化: 機械への部品の出し入れはガントリーローダやロボットが行い、刃具の交換時期や寸法の補正も機械が管理する。人は段取り替えと監視、保全に回る。
- 品質保証: 寸法・漏れ・音・電気特性などを、ラインの中で全数検査することが多い。抜取り検査の結果は統計的工程管理（SPC）で見張り、ばらつきが大きくなる前に手を打つ。
- 機種の切替え: 1本のラインで複数の車種・仕様を流す「混流生産」が多く、段取り替えの短さや治具の共用が設備選びの条件になる。

## 電動化で変わること

電気自動車では、エンジン、変速機の多くの歯車、燃料系、排気系がなくなる一方で、駆動モータ、インバータ、減速機、電池パックが加わる。機械加工の量は減り、巻線、電池の電極づくり、電子部品の実装、レーザ溶接、大型のアルミ鋳造（ギガキャスト）が増える。どの部品と設備がどれだけ増減するかは、パワートレイン比較のページで詳しく比べている。

## 3つの業界の比べ方

|  | 自動車 | 舶用エンジン | DC向け非常用発電 |
|---|---|---|---|
| 生産の形 | 見込み量産。専用ラインで同じ部品を流し続ける | 受注生産。船ごとの仕様で1台ずつつくる | 受注生産。形式品の組合せと個別設計 |
| 部品の大きさ | 手に持てる大きさ〜1m級が中心 | 数m〜十数m、数十〜数百tの部品もある | 機関・発電機は数t〜数十t、盤や台床は数m級 |
| 主な工作機械 | [トランスファーマシン・専用機](https://ygms3208.github.io/equipment/transfer-machine/)、[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/) | [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)（大型）、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)、[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)、[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/) | 横形マシニングセンタ、板金機械、溶接設備 |
| 品質の確かめ方 | ライン内の全数検査と統計的工程管理 | 船級協会の立会い検査と陸上運転 | 発注者立会いの工場試験と現地試験 |

## 必要とされる工作機械・設備

- エンジン・変速機: 横形マシニングセンタ、トランスファーマシン・専用機、[クランクシャフトミラー](https://ygms3208.github.io/equipment/crankshaft-milling-machine/)、[クランクシャフト研削盤](https://ygms3208.github.io/equipment/crankshaft-grinder/)、[ホーニング盤](https://ygms3208.github.io/equipment/honing-machine/)、[ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)、[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)。
- 車体: [タンデムプレスライン](https://ygms3208.github.io/equipment/tandem-press-line/)、[スポット溶接ロボット](https://ygms3208.github.io/equipment/spot-welding-robot/)、[ボデー総組治具（フレーミングシステム）](https://ygms3208.github.io/equipment/body-framing-system/)、[電着塗装設備](https://ygms3208.github.io/equipment/electrocoating-line/)、[塗装ロボット](https://ygms3208.github.io/equipment/painting-robot/)。
- 電動化ユニット: [ヘアピン巻線設備](https://ygms3208.github.io/equipment/hairpin-winding-line/)、[レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)、[電極塗工・乾燥機](https://ygms3208.github.io/equipment/electrode-coater/)、[チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)、[リフロー炉](https://ygms3208.github.io/equipment/reflow-oven/)、[ダイカストマシン](https://ygms3208.github.io/equipment/die-casting-machine/)。
- 検査: [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)、[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)、[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)、[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)。

## 用語

- 一次サプライヤ（Tier1）: 完成車メーカーに部品を直接納める会社。
- タクトタイム: 1個（1台）をつくるのに許される時間。生産量と稼働時間から決まる。
- 混流生産: 1本のラインで複数の車種・仕様を順に流すこと。
- 統計的工程管理（SPC）: 測定値の平均とばらつきを管理図で見張り、異常の兆しを早くつかむ方法。

## 参考

- 経済産業省・自動車産業に関する公開資料
- 日本自動車工業会の公開資料（日本の自動車工業）
- JIS Z 9020 シリーズ（管理図）

## 自動車でよく使う設備

この図鑑に収録した81部品の工程で、使われる回数が多い順に並べています。

加工・生産設備

- [専用組立機 28 工程](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [NC旋盤 25 工程](https://ygms3208.github.io/equipment/cnc-lathe/)

- [横形マシニングセンタ 23 工程](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [ナットランナー 16 工程](https://ygms3208.github.io/equipment/nutrunner/)

- [熱間鍛造プレス 14 工程](https://ygms3208.github.io/equipment/hot-forging-press/)

- [洗浄機 14 工程](https://ygms3208.github.io/equipment/parts-washer/)

- [レーザ溶接機 12 工程](https://ygms3208.github.io/equipment/laser-welding-machine/)

- [シーラー・接着剤塗布装置 12 工程](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)

- [円筒研削盤 10 工程](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [高周波焼入れ装置 10 工程](https://ygms3208.github.io/equipment/induction-hardening-machine/)

検査・測定・試験機

- [画像検査装置 47 工程](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [リークテスタ 23 工程](https://ygms3208.github.io/equipment/leak-tester/)

- [自動計測機（エア・電気マイクロ） 22 工程](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [三次元測定機 21 工程](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [硬さ試験機 15 工程](https://ygms3208.github.io/equipment/hardness-tester/)

- [機能試験装置 14 工程](https://ygms3208.github.io/equipment/functional-tester/)

- [X線透過検査装置 13 工程](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [非接触3D測定機 8 工程](https://ygms3208.github.io/equipment/optical-3d-scanner/)

- [歯車測定機 8 工程](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [ヘリウムリークディテクタ 8 工程](https://ygms3208.github.io/equipment/helium-leak-detector/)

## ほかの業界

- [舶用エンジン 数百tの機関を、1台ずつつくる。 4 SYSTEMS 34 PARTS 320 OPS](https://ygms3208.github.io/marine/)

- [データセンター向け非常用発電 停電の数秒後に、電気を届ける。 4 SYSTEMS 32 PARTS 306 OPS](https://ygms3208.github.io/datacenter-power/)

---
出典：製造工程図鑑「自動車部品の製造工程」https://ygms3208.github.io/automotive/（更新 2026-10-19、CC BY-NC 4.0）
