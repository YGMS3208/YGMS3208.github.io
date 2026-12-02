---
title: "溶接・接合とは｜種類・工程と部品の例を図解｜製造工程図鑑"
url: https://ygms3208.github.io/methods/joining/
description: "溶接・接合とは、溶接・ろう付け・接着・機械的接合などによって、2つ以上の部品を1つにつなぐ加工の総称である。自動車では、つなぐ材料の組合せと、必要な強度・気密・生産速度に応じて方法を使い分ける。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 溶接・接合

溶接・接合とは、溶接・ろう付け・接着・機械的接合などによって、2つ以上の部品を1つにつなぐ加工の総称である。自動車では、つなぐ材料の組合せと、必要な強度・気密・生産速度に応じて方法を使い分ける。

- 工程：70
- 部品：47
- 設備：43

## 仕組み

部品をつなぐ原理は大きく4つある。溶接は、接合部を溶かすか、溶かさずに圧力や摩擦を加えて、金属同士を原子のレベルで結合させる。ろう付けは、母材（つなぐ部品の材料）より融点の低いろう材だけを溶かしてすき間に流し込み、多数の接合部を一度につなげる。接着は接着剤の硬化で面をつなぎ、機械的接合はリベット、ねじ、板の縁を折り返すヘミングなど、形のかみ合いで固定する。

溶接は、アーク（電極と母材の間の放電）やレーザの熱で母材を溶かす融接と、圧力を加えてつなぐ圧接に分けられる。圧接には、抵抗溶接（電流を流し、接触部の抵抗発熱で溶かして加圧する）、摩擦圧接、摩擦攪拌接合（FSW：回転ツールで材料を軟らかくしてかき混ぜる）、超音波溶接（振動で酸化膜を壊し、溶かさずに接合する）がある。鋼板の車体はスポット溶接が中心だが、アルミは電気と熱を通しやすく酸化膜も強いため、機械的接合や接着を組み合わせることが多い。鋼とアルミを溶かしてつなぐと、もろい金属間化合物ができやすい。

## 主な種類と違い

| 種類 | 原理 | 向いている部品 | 特徴 |
|---|---|---|---|
| 抵抗溶接（スポット・プロジェクション） | 電極で挟んで通電し、抵抗発熱で点状に溶かす | [車体溶接工場（ボデー）](https://ygms3208.github.io/parts/body-shop/)、[超ハイテン骨格部品（冷間プレス）](https://ygms3208.github.io/parts/cold-stamped-uhss-parts/) | 短時間で多数打点できる。溶加材が要らない |
| アーク溶接 | アークの熱で母材と溶加材（ワイヤ）を溶かす | [ロアアーム（鋼板プレス）](https://ygms3208.github.io/parts/stamped-lower-control-arm/)、[サスペンションメンバ（サブフレーム）](https://ygms3208.github.io/parts/subframe/) | 線状の継手に向く。熱ひずみの管理が要る |
| レーザ・電子ビーム溶接 | 細く絞ったエネルギーで狭く深く溶かす | [リチウムイオン電池セル（角形）](https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/)、[駆動モータ ステータ](https://ygms3208.github.io/parts/traction-motor-stator/)、[トルクコンバータ](https://ygms3208.github.io/parts/torque-converter/) | ひずみが小さい。すき間と位置の精度が要る |
| 摩擦圧接・摩擦攪拌接合 | 摩擦熱で軟らかくした材料を押し付ける、またはかき混ぜる | [吸排気バルブ](https://ygms3208.github.io/parts/engine-valve/)、[ターボチャージャー](https://ygms3208.github.io/parts/turbocharger/)、[バッテリケース（電池パック筐体）](https://ygms3208.github.io/parts/battery-case/) | 溶かさないため、溶融による欠陥が出にくい |
| 超音波溶接 | 加圧しながら振動を与え、溶かさずに接合する | リチウムイオン電池セル（角形）、[ワイヤハーネス](https://ygms3208.github.io/parts/wire-harness/) | 薄い箔や細い電線の束を接合できる |
| ろう付け | ろう材を溶かしてすき間に流す | [ラジエータ・熱交換器](https://ygms3208.github.io/parts/radiator-heat-exchanger/)、トルクコンバータ | 炉の中で多数の接合部を一括でつなぐ |
| 機械的接合・接着 | リベット、ねじ、縁の折り返し、接着剤の硬化でつなぐ | [アルミ外板（フード・ドア）](https://ygms3208.github.io/parts/aluminum-closure-panels/)、[一体鋳造アンダーボディ（ギガキャスト）](https://ygms3208.github.io/parts/gigacast-underbody/) | 熱を使わず、異種材料にも使える |

## 自動車部品での使われ方

車体溶接工場（ボデー）では、小物から順にサブアッセンブリをつくり、左右ボディサイド、ルーフ、アンダーボディを総組治具で一度に拘束して仮付け溶接する。車体精度の大半はここで決まり、治具から外した後に残りの打点を増打ちする。アンダーボディには構造用接着剤を併用し、ドアやフードはヘミングで一体化する。

- シャシー：ロアアーム（鋼板プレス）やサスペンションメンバ（サブフレーム）を、複数のロボットでアーク溶接する。
- エンジン・駆動系：吸排気バルブは傘部の耐熱鋼と軸部の鋼を摩擦圧接し、トルクコンバータはブレードを炉中ろう付けで固定する。
- 熱交換器：ラジエータ・熱交換器は窒素雰囲気の連続炉で600℃前後に加熱し、一括でろう付けする。
- 樹脂：[樹脂燃料タンク](https://ygms3208.github.io/parts/plastic-fuel-tank/)のバルブやパイプは熱板溶着で付ける。

## 管理ポイントと典型的な不良

- ナゲット径の不足：ナゲット（スポット溶接でできる碁石状の溶融部）は、電極先端が摩耗すると小さくなる。電極を定期的に整形し、たがね・剥離の破壊検査や超音波探傷で確認する。
- 散り：溶けた金属が飛び散る現象で、加圧不足や電流の過多で起こる。
- ブローホール・溶込み不足：アーク溶接でできる内部の気孔や溶け不足は、ワイヤの狙い位置、電流・電圧・速度、シールドガスの管理で防ぐ。
- すき間・位置ずれ：レーザ溶接はビームが細いため、わずかなずれが溶融不良になる。治具の押さえと画像検査で確認する。
- 熱ひずみ：溶接の熱で部品が反る。溶接の順序と拘束治具で抑える。
- ろう付けの未接合：酸化膜、フラックス（酸化膜を除く薬剤）、炉の温度と雰囲気を管理し、リークテストで気密を確かめる。

## EV・電動化で変わること

電動化で大きく変わるのは、電気を流すための接合が大量に必要になることである。リチウムイオン電池セル（角形）では電極箔の束を超音波溶接でまとめ、缶と蓋を全周レーザ溶接で封じる。[電池モジュール・パック](https://ygms3208.github.io/parts/battery-pack/)ではセルの端子とバスバーを、駆動モータ ステータでは数百か所の線端をレーザで溶接する。相手の銅やアルミは光を反射しやすく熱を逃がしやすいうえ、1か所の不良が電気抵抗の増加や発熱につながるため、溶接中の監視と全数の記録が重視される。

バッテリケース（電池パック筐体）では、アルミ押出形材の摩擦攪拌接合、セルフピアスリベット（下穴なしで打ち込むリベット）、構造用接着を組み合わせる。

## 参考

- JIS Z 3001-1 溶接用語—第1部：一般
- JIS Z 3001-2 溶接用語—第2部：溶接方法
- JIS Z 3001-3 溶接用語—第3部：ろう接

## 溶接・接合で使う設備

[アーク溶接ロボット20](https://ygms3208.github.io/equipment/arc-welding-robot/)[アーク溶接機（半自動・TIG）18](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)[レーザ溶接機9](https://ygms3208.github.io/equipment/laser-welding-machine/)[抵抗溶接機（プロジェクション・シーム）8](https://ygms3208.github.io/equipment/resistance-welding-machine/)[ろう付け炉7](https://ygms3208.github.io/equipment/brazing-furnace/)[画像検査装置7](https://ygms3208.github.io/equipment/vision-inspection-system/)[サブマージアーク溶接機7](https://ygms3208.github.io/equipment/submerged-arc-welding/)[超音波探傷装置6](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)[スポット溶接ロボット5](https://ygms3208.github.io/equipment/spot-welding-robot/)[電子ビーム溶接機4](https://ygms3208.github.io/equipment/electron-beam-welding-machine/)[摩擦圧接機4](https://ygms3208.github.io/equipment/friction-welding-machine/)[プレスブレーキ（曲げ加工機）4](https://ygms3208.github.io/equipment/press-brake/)[天井クレーン（大型）4](https://ygms3208.github.io/equipment/overhead-crane/)[摩擦攪拌接合機（FSW）3](https://ygms3208.github.io/equipment/friction-stir-welding-machine/)[超音波溶接機3](https://ygms3208.github.io/equipment/ultrasonic-welding-machine/)[シーラー・接着剤塗布装置3](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)[樹脂溶着機3](https://ygms3208.github.io/equipment/plastic-welding-machine/)[レーザ加工機2](https://ygms3208.github.io/equipment/laser-processing-machine/)[誘導加熱装置2](https://ygms3208.github.io/equipment/induction-heater/)[ヘミング装置2](https://ygms3208.github.io/equipment/hemming-machine/)[機械的接合装置（SPR・FDS）2](https://ygms3208.github.io/equipment/mechanical-joining-system/)[X線透過検査装置2](https://ygms3208.github.io/equipment/x-ray-inspection-system/)[ヘリウムリークディテクタ2](https://ygms3208.github.io/equipment/helium-leak-detector/)[破壊検査（たがね・剥離）2](https://ygms3208.github.io/equipment/destructive-weld-testing/)[レーザトラッカ2](https://ygms3208.github.io/equipment/laser-tracker/)[立形マシニングセンタ1](https://ygms3208.github.io/equipment/vertical-machining-center/)[ダイカストマシン1](https://ygms3208.github.io/equipment/die-casting-machine/)[パイプベンダー1](https://ygms3208.github.io/equipment/tube-bender/)[焼鈍・焼ならし炉1](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)[焼結炉1](https://ygms3208.github.io/equipment/sintering-furnace/)[PTA肉盛り溶接機1](https://ygms3208.github.io/equipment/pta-hardfacing-machine/)[破断分割装置1](https://ygms3208.github.io/equipment/fracture-splitting-machine/)[ボデー総組治具（フレーミングシステム）1](https://ygms3208.github.io/equipment/body-framing-system/)[オートクレーブ1](https://ygms3208.github.io/equipment/autoclave/)[ナットランナー1](https://ygms3208.github.io/equipment/nutrunner/)[隙間・段差計測装置1](https://ygms3208.github.io/equipment/gap-flush-measuring-system/)[渦流探傷装置1](https://ygms3208.github.io/equipment/eddy-current-tester/)[浸透探傷設備1](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)[リークテスタ1](https://ygms3208.github.io/equipment/leak-tester/)[電池特性測定器1](https://ygms3208.github.io/equipment/battery-cell-tester/)[ブスバー加工機1](https://ygms3208.github.io/equipment/busbar-processing-machine/)[ベンディングロール（板曲げロール）1](https://ygms3208.github.io/equipment/plate-bending-roll/)[タレットパンチプレス1](https://ygms3208.github.io/equipment/turret-punch-press/)

## この図鑑での溶接・接合の工程

### 完成車工場5

[**車体溶接工場（ボデー）**OP10サブアッセンブリピラー、ダッシュ、フロア、サイドメンバなどを小物から順に組み上げる。ナット・ボルトはプロジェクション溶接で付ける。スポット溶接ロボット、抵抗溶接機（プロジェクション・シーム）、アーク溶接ロボット](https://ygms3208.github.io/parts/body-shop/#op10)[**車体溶接工場（ボデー）**OP20アンダーボディ組立フロント・センター・リアのフロアを結合して車体の土台をつくる。構造用接着剤を併用して剛性を上げる。スポット溶接ロボット、シーラー・接着剤塗布装置](https://ygms3208.github.io/parts/body-shop/#op20)[**車体溶接工場（ボデー）**OP30メインボデー組立（フレーミング）左右ボディサイド、ルーフ、アンダーボディを総組治具で一度に拘束し、仮付け溶接する。車体精度の大半がここで決まる。ボデー総組治具（フレーミングシステム）、スポット溶接ロボット、レーザ溶接機](https://ygms3208.github.io/parts/body-shop/#op30)[**車体溶接工場（ボデー）**OP40増打ち（リスポット）総組では最小限の打点で形を決め、治具から外した後に残りの打点を増打ちして強度を確保する。スポット溶接ロボット](https://ygms3208.github.io/parts/body-shop/#op40)[**車体溶接工場（ボデー）**OP50蓋物組付け（ドア・フード・トランク）ドア・フードはアウターパネルの縁をインナーに折り返すヘミングで一体化し、ボデーにヒンジで取り付ける。アルミ材は機械的接合を使う。ヘミング装置、機械的接合装置（SPR・FDS）、ナットランナー](https://ygms3208.github.io/parts/body-shop/#op50)

### ボディ部品3

[**超ハイテン骨格部品（冷間プレス）**OP30ナット・ブラケット溶接ナットやブラケットを抵抗溶接で付け、サブアッセンブリにする。抵抗溶接機（プロジェクション・シーム）、スポット溶接ロボット](https://ygms3208.github.io/parts/cold-stamped-uhss-parts/#op30)[**アルミ外板（フード・ドア）**OP30ヘミング・接着インナーに接着剤を塗り、アウターの縁を折り返して挟み込む。シーラー・接着剤塗布装置、ヘミング装置](https://ygms3208.github.io/parts/aluminum-closure-panels/#op30)[**樹脂燃料タンク**OP20部品溶着バルブ、ポンプフランジ、パイプを熱板溶着で付ける。樹脂溶着機](https://ygms3208.github.io/parts/plastic-fuel-tank/#op20)

### エンジン5

[**コネクティングロッド**OP50破断分割（クラッキング）大端部の内側にレーザでノッチを入れ、くさびで引張って破断させ、キャップと本体に分ける。破断面の凹凸で位置が決まる。レーザ加工機、破断分割装置](https://ygms3208.github.io/parts/connecting-rod/#op50)[**吸排気バルブ**OP10摩擦圧接傘部用の耐熱鋼と軸部用の鋼を回転させて押し付け、摩擦熱で接合する。摩擦圧接機](https://ygms3208.github.io/parts/engine-valve/#op10)[**吸排気バルブ**OP40フェース肉盛り排気バルブのシート面にステライトなどの耐摩耗合金をプラズマ粉体肉盛りする。PTA肉盛り溶接機](https://ygms3208.github.io/parts/engine-valve/#op40)[**ターボチャージャー**OP20タービン軸接合タービンホイールと鋼製シャフトを摩擦圧接または電子ビーム溶接で接合する。摩擦圧接機、電子ビーム溶接機](https://ygms3208.github.io/parts/turbocharger/#op20)[**排気系・触媒コンバータ**OP50パイプ曲げ・溶接パイプを曲げ、フランジ・触媒・マフラをアーク溶接でつなぐ。パイプベンダー、アーク溶接ロボット](https://ygms3208.github.io/parts/catalytic-converter/#op50)

### 駆動系2

[**トルクコンバータ**OP20ブレード組付け・ろう付けブレードをシェルに組み付け、炉中ろう付けで固定する。ろう付け炉](https://ygms3208.github.io/parts/torque-converter/#op20)[**トルクコンバータ**OP30シェル溶接シェルとハブをレーザや電子ビームで溶接する。レーザ溶接機、電子ビーム溶接機](https://ygms3208.github.io/parts/torque-converter/#op30)

### シャシー4

[**ロアアーム（鋼板プレス）**OP20アーク溶接アッパーとロアを重ね、ロボットで全周近くをアーク溶接する。アーク溶接ロボット](https://ygms3208.github.io/parts/stamped-lower-control-arm/#op20)[**ショックアブソーバ**OP40シェル溶接ブラケットやスプリングシートを溶接する。アーク溶接ロボット、抵抗溶接機（プロジェクション・シーム）](https://ygms3208.github.io/parts/shock-absorber/#op40)[**サスペンションメンバ（サブフレーム）**OP20アーク溶接治具に部品を固定し、複数のロボットで溶接する。アーク溶接ロボット](https://ygms3208.github.io/parts/subframe/#op20)[**サスペンションメンバ（サブフレーム）**OP30ブラケット・カラー溶接取付ブラケットとカラーを溶接する。アーク溶接ロボット](https://ygms3208.github.io/parts/subframe/#op30)

### 電動化ユニット10

[**リチウムイオン電池セル（角形）**OP70タブ溶接・缶挿入多層の電極箔の束を超音波溶接でまとめ、端子に溶接して缶に入れる。超音波溶接機、レーザ溶接機](https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/#op70)[**リチウムイオン電池セル（角形）**OP80封口溶接缶と蓋を全周レーザ溶接で封じる。レーザ溶接機](https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/#op80)[**電池モジュール・パック**OP30バスバー溶接セルの端子をバスバーでつなぐ。レーザ溶接が主流。レーザ溶接機](https://ygms3208.github.io/parts/battery-pack/#op30)[**電池モジュール・パック**OP50パックケース製作アルミ押出材を摩擦攪拌接合で組むか、大型ダイカストや鋼板プレスでつくる。摩擦攪拌接合機（FSW）、ダイカストマシン](https://ygms3208.github.io/parts/battery-pack/#op50)[**電池モジュール・パック**OP60冷却プレート冷却水路を持つプレートをろう付けでつくる。ろう付け炉](https://ygms3208.github.io/parts/battery-pack/#op60)[**駆動モータ ステータ**OP50端末溶接数百か所の線端をレーザで溶接する。レーザ溶接機](https://ygms3208.github.io/parts/traction-motor-stator/#op50)[**パワーモジュール（SiC・IGBT）**OP50冷却器接合冷却器（ピンフィン）に接合する。ろう付け炉](https://ygms3208.github.io/parts/power-module/#op50)[**バッテリケース（電池パック筐体）**OP30底板・フレームの摩擦攪拌接合押出形材を突き合わせ、回転ツールで溶かさずに接合して底板と枠をつくる。ひずみが小さく、水路の気密を取りやすい。摩擦攪拌接合機（FSW）](https://ygms3208.github.io/parts/battery-case/#op30)[**バッテリケース（電池パック筐体）**OP40枠・クロスメンバの接合側枠とクロスメンバをアーク溶接、セルフピアスリベット、構造用接着で組み付ける。アーク溶接ロボット、機械的接合装置（SPR・FDS）](https://ygms3208.github.io/parts/battery-case/#op40)[**バッテリケース（電池パック筐体）**OP50冷却プレート接合冷却水路をもつプレートをろう付けまたはFSWでつくり、底板と一体化する。ろう付け炉、摩擦攪拌接合機（FSW）](https://ygms3208.github.io/parts/battery-case/#op50)

### 電装・電子2

[**ワイヤハーネス**OP20ジョイント（中間接続）複数の電線を超音波溶接でまとめる。超音波溶接機、抵抗溶接機（プロジェクション・シーム）](https://ygms3208.github.io/parts/wire-harness/#op20)[**ADASカメラ（前方センシング）**OP40筐体組付け・溶着筐体に組み、溶着やねじで封じる。樹脂溶着機](https://ygms3208.github.io/parts/adas-camera/#op40)

### 内装・安全部品3

[**シート**OP30フレーム溶接ロボットでアーク溶接・レーザ溶接して組む。アーク溶接ロボット、レーザ溶接機](https://ygms3208.github.io/parts/seat/#op30)[**ドアトリム**OP40部品溶着部品を熱かしめや超音波溶着で固定する。超音波溶接機、樹脂溶着機](https://ygms3208.github.io/parts/door-trim/#op40)[**エアバッグ**OP50インフレータ製造高圧容器を溶接で封じ、ガス発生剤を充填する。摩擦圧接機、レーザ溶接機](https://ygms3208.github.io/parts/airbag/#op50)

### 外装・ガラス1

[**フロントウインドシールド（合わせガラス）**OP60予備圧着・オートクレーブロールや真空バッグで脱気し、オートクレーブで加熱・加圧して一体化する。オートクレーブ](https://ygms3208.github.io/parts/windshield/#op60)

### 熱マネジメント1

[**ラジエータ・熱交換器**OP40ろう付け窒素雰囲気の連続炉で600℃前後に加熱し、ろう材を溶かして一括接合する（ノコロックろう付け）。ろう付け炉](https://ygms3208.github.io/parts/radiator-heat-exchanger/#op40)

### 舶用2ストローク低速主機3

[**主機台板（溶接構造）**OP30組立・本溶接縦通桁（ロンジガーダ）と横桁、軸受台を定盤上で組み、予熱しながら多層盛りで溶接する。長い直線継手はサブマージアーク溶接、入り組んだ部分は炭酸ガス・MAG溶接で行う。サブマージアーク溶接機、アーク溶接機（半自動・TIG）、アーク溶接ロボット、天井クレーン（大型）](https://ygms3208.github.io/parts/low-speed-engine-bedplate/#op30)[**架構（フレームボックス）**OP20小組溶接隔壁やガイド面を受ける部材など、小さなブロックを先に溶接して検査する。アーク溶接ロボット](https://ygms3208.github.io/parts/low-speed-engine-frame-box/#op20)[**架構（フレームボックス）**OP30大組溶接小組ブロックと側板を箱形に組み上げ、長い継手をサブマージアーク溶接、残りを炭酸ガス・MAG溶接で仕上げる。サブマージアーク溶接機、アーク溶接機（半自動・TIG）、天井クレーン（大型）](https://ygms3208.github.io/parts/low-speed-engine-frame-box/#op30)

### 舶用4ストローク中速機関1

[**中速機関主軸受メタル**OP20軸受合金の接合アルミ-すず合金は圧延で鋼板に圧着してから焼鈍で接合を強め、銅-鉛系合金は鋼板の上に粉末を散布して焼結・圧延するか、溶かして鋳込んで接合する。焼結炉、焼鈍・焼ならし炉](https://ygms3208.github.io/parts/medium-speed-engine-main-bearing/#op20)

### 大型過給機・燃料噴射・排ガス処理5

[**舶用過給機タービン翼車・ロータ**OP80軸との接合耐熱鋼の軸と翼車を摩擦圧接や電子ビーム溶接でつなぎ、熱処理で接合部の残留応力を除く（ボルトなどで結合する方式もある）。摩擦圧接機、電子ビーム溶接機](https://ygms3208.github.io/parts/marine-turbocharger-turbine-rotor/#op80)[**舶用SCR脱硝装置（反応器・触媒）**OP50反応器の溶接組立外板と補強材、出入口のダクトやフランジを溶接して箱をつくる。高温の排ガスで伸び縮みするため、溶接の品質とひずみの管理が重要。アーク溶接機（半自動・TIG）、アーク溶接ロボット](https://ygms3208.github.io/parts/marine-scr-denox-system/#op50)[**舶用SCR脱硝装置（反応器・触媒）**OP60尿素噴射・混合管の製作排気管の途中に、尿素水を霧にして吹き込むノズルと、排ガスと均一に混ぜる混合器（ミキサ）を組み込んだ管をつくる。ベンディングロール（板曲げロール）、アーク溶接機（半自動・TIG）](https://ygms3208.github.io/parts/marine-scr-denox-system/#op60)[**舶用排ガススクラバ（SOx洗浄塔）**OP30胴の溶接曲げた板を縦・周方向に溶接して塔の胴をつくる。溶接の熱で耐食性が落ちないよう入熱を管理し、裏側をガスで覆って酸化を防ぐ。アーク溶接機（半自動・TIG）、サブマージアーク溶接機](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/#op30)[**舶用排ガススクラバ（SOx洗浄塔）**OP40内部品の製作・取付け洗浄水を霧にするノズルの配管、水を受ける棚や充てん材（機種による）、霧を除くデミスタ（液滴除去器）、排ガス入口部の耐熱・耐食部品を取り付ける。アーク溶接機（半自動・TIG）、プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/#op40)

### 舶用推進系1

[**舶用減速機（ケース・組立試験）**OP10ケースの溶接切断した厚板を組み、上下2つ割りのケースに溶接する。小・中型では鋳鉄のケースもある。サブマージアーク溶接機、アーク溶接ロボット](https://ygms3208.github.io/parts/marine-gearbox-assembly/#op10)

### データセンター向け発電機セット12

[**発電機セット共通台床（ベースフレーム）**OP20組立・仮付け定盤の上で、縦通材（主桁）と横桁、機関・発電機の取付座を治具に合わせて組み、寸法を確かめながら仮付け溶接する。天井クレーン（大型）、アーク溶接機（半自動・TIG）](https://ygms3208.github.io/parts/genset-base-frame/#op20)[**発電機セット共通台床（ベースフレーム）**OP30本溶接主桁と横桁、取付座を溶接する。長い直線の継手はサブマージアーク溶接や溶接ロボット、入り組んだ部分は半自動溶接で行う。サブマージアーク溶接機、アーク溶接ロボット、アーク溶接機（半自動・TIG）](https://ygms3208.github.io/parts/genset-base-frame/#op30)[**発電機セット用大型ラジエータ**OP40コア接合（ろう付け・はんだ付け）アルミのコアは窒素雰囲気の炉でろう付けし、銅・黄銅のコアははんだ付けして、チューブと管板・フィンを一度に接合する。ろう付け炉](https://ygms3208.github.io/parts/genset-radiator/#op40)[**発電機セット用大型ラジエータ**OP60ヘッダタンク製作上下（または左右）のタンクを鋼板の曲げと溶接でつくり、入口・出口ノズル、注水口、ドレン口を付ける。プレスブレーキ（曲げ加工機）、アーク溶接機（半自動・TIG）](https://ygms3208.github.io/parts/genset-radiator/#op60)[**発電機セット用大型ラジエータ**OP90枠・ファンシュラウド製作コアを支える鋼製の枠と、ファンの周りを囲むシュラウド（風洞）を板金・溶接でつくる。レーザ加工機、プレスブレーキ（曲げ加工機）、アーク溶接ロボット](https://ygms3208.github.io/parts/genset-radiator/#op90)[**発電機セット防音パッケージ（エンクロージャ）**OP30骨組み溶接形鋼で底枠・柱・梁を組んで溶接し、つり上げ金具を付ける。コンテナ形は四隅に角金具（コーナーキャスティング）を溶接する。アーク溶接ロボット、アーク溶接機（半自動・TIG）](https://ygms3208.github.io/parts/genset-acoustic-enclosure/#op30)[**発電機セット防音パッケージ（エンクロージャ）**OP40パネル組立・シール屋根・側板を骨組みに溶接またはボルトで留め、継ぎ目を防水シールする。屋根には水が溜まらないよう勾配を付ける。シーラー・接着剤塗布装置](https://ygms3208.github.io/parts/genset-acoustic-enclosure/#op40)[**発電機セット防音パッケージ（エンクロージャ）**OP80吸排気消音器の製作冷却風の入口と出口に、吸音材を詰めた仕切り板（スプリッタ）を並べた消音器をつくる。プレスブレーキ（曲げ加工機）、アーク溶接機（半自動・TIG）](https://ygms3208.github.io/parts/genset-acoustic-enclosure/#op80)[**発電機セット燃料デイタンク（小出槽）**OP30溶接組立胴・鏡板・仕切り板（バッフル）を溶接し、給油口・送油口・戻り油口・ドレン・通気管のノズルを付ける。アーク溶接機（半自動・TIG）、アーク溶接ロボット](https://ygms3208.github.io/parts/genset-fuel-day-tank/#op30)[**発電機セット排気系（サイレンサ・伸縮継手）**OP30長手継手の溶接巻いた円筒の継ぎ目を溶接する。アーク溶接ロボット、サブマージアーク溶接機](https://ygms3208.github.io/parts/genset-exhaust-silencer/#op30)[**発電機セット排気系（サイレンサ・伸縮継手）**OP40内部構造の製作多孔管（パンチング管）、仕切り板（バッフル）、共鳴室をつくって胴に組み込む。吸音形は多孔管の周りに吸音材を詰める。タレットパンチプレス、アーク溶接機（半自動・TIG）](https://ygms3208.github.io/parts/genset-exhaust-silencer/#op40)[**発電機セット排気系（サイレンサ・伸縮継手）**OP50鏡板・フランジの溶接両端の鏡板と、入口・出口のフランジを周継手で溶接する。アーク溶接ロボット](https://ygms3208.github.io/parts/genset-exhaust-silencer/#op50)

### 同期発電機4

[**同期発電機 固定子フレーム**OP30組立・溶接定盤の上の治具で端板・リブ・外板・脚を組んで仮付けし、ポジショナで向きを変えながら本溶接する。溶接の順番を決めてひずみを抑える。アーク溶接ロボット、アーク溶接機（半自動・TIG）、天井クレーン（大型）](https://ygms3208.github.io/parts/generator-stator-frame/#op30)[**同期発電機 固定子鉄心**OP60外周溶接（コアパック化）加圧したまま外周の溝にバー（キーバー）を当てて溶接するか外周を直接溶接し、締付け板と一体の鉄心（コアパック）にする。鉄心をフレームの中で直接積み、フレームのリブに溶接する方式もある。アーク溶接ロボット](https://ygms3208.github.io/parts/generator-stator-core/#op60)[**同期発電機 固定子巻線・真空加圧含浸**OP40結線・ろう付けコイルどうしを相ごとにつなぎ、口出し線を付ける。接続部はろう付けや圧着で接合し、絶縁スリーブやテープで覆う。誘導加熱装置](https://ygms3208.github.io/parts/generator-stator-winding-vpi/#op40)[**同期発電機 突極形回転子**OP30ダンパ巻線の取付け磁極先端の穴に銅または銅合金のバーを通し、両端を短絡板にろう付けする。負荷の急変や並列運転のときの回転の揺れ（乱調）を抑え、不平衡負荷や整流器負荷による電圧波形のひずみを小さくする役割がある。巻線のあとに付ける構造もある。誘導加熱装置](https://ygms3208.github.io/parts/generator-salient-pole-rotor/#op30)

### データセンター向け電気・制御系7

[**データセンター用低圧配電盤（発電機盤・閉鎖形）**OP30筐体の溶接・組立骨組みと側板・天板を溶接またはボルトで組み立て、ナットやスタッドボルトを溶接で植える。抵抗溶接機（プロジェクション・シーム）、アーク溶接機（半自動・TIG）](https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/#op30)[**データセンター用高圧配電盤（メタルクラッド形）**OP20筐体組立区画ごとの隔壁を組み、内部アークで出る高温のガスを決まった方向へ逃がす放圧ダクトと放圧板を組み込む。抵抗溶接機（プロジェクション・シーム）、アーク溶接機（半自動・TIG）](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/#op20)[**データセンター用真空遮断器（VCB）**OP60真空ろう付け（炉内一括封止）組み立てたバルブを高真空の炉に入れて800℃前後に加熱し、ろう材を溶かしてすべての継ぎ目を接合すると同時に、炉内の真空をそのまま容器に閉じ込める。ろう付け炉](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op60)[**データセンター用気中遮断器（ACB）**OP20導体・接点の製作銅の導体を加工し、銀系の接点を抵抗加熱や炉でろう付けする。アークを受ける接点と電流を流す主接点を分ける構造が多い。立形マシニングセンタ、抵抗溶接機（プロジェクション・シーム）](https://ygms3208.github.io/parts/air-circuit-breaker/#op20)[**データセンター用自動切替開閉器（ATS）**OP20導体・接点の製作銅の導体を切断・穴あけ・曲げし、銀系の接点をろう付けする。ブスバー加工機、抵抗溶接機（プロジェクション・シーム）](https://ygms3208.github.io/parts/automatic-transfer-switch/#op20)[**データセンター用主燃料タンク・移送ポンプユニット**OP30胴・鏡板の溶接円筒の長手継手と、円筒どうし・鏡板との周継手を溶接する。円筒をターニングロールで回しながら、サブマージアーク溶接で連続して溶接する。鏡板はプレスで成形したものを購入することが多い。サブマージアーク溶接機](https://ygms3208.github.io/parts/data-center-main-fuel-tank/#op30)[**データセンター用主燃料タンク・移送ポンプユニット**OP40ノズル・マンホールの取付け給油口、送油口、戻り油口、通気管、液面計、点検用のマンホールの座を溶接する。アーク溶接機（半自動・TIG）](https://ygms3208.github.io/parts/data-center-main-fuel-tank/#op40)

### ガスタービン・ガスエンジン発電1

[**ガスタービン 燃焼器（ライナ・尾筒）**OP30溶接継ぎ目や冷却用のリング、取付金具をTIG・レーザ・電子ビームで溶接する。裏側にもガスを流して酸化を防ぐ。レーザ溶接機、アーク溶接機（半自動・TIG）、電子ビーム溶接機](https://ygms3208.github.io/parts/gas-turbine-combustor/#op30)

---
出典：製造工程図鑑「溶接・接合」https://ygms3208.github.io/methods/joining/（更新 2026-10-19、CC BY-NC 4.0）
