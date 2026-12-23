---
title: "表面処理とは｜種類・工程と部品の例を図解｜製造工程図鑑"
url: https://ygms3208.github.io/methods/surface-treatment/
description: "表面処理とは、部品の形や寸法をほとんど変えずに、洗浄・めっき・化成処理・コーティング・ショットピーニングなどで表面の性質だけを変え、耐食性・耐摩耗性・疲労強度・密着性を高める加工の総称である。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 表面処理

表面処理とは、部品の形や寸法をほとんど変えずに、洗浄・めっき・化成処理・コーティング・ショットピーニングなどで表面の性質だけを変え、耐食性・耐摩耗性・疲労強度・密着性を高める加工の総称である。

- 工程：59
- 部品：47
- 設備：36

## 仕組み

部品の不具合の多くは表面から始まる。錆は表面の腐食から、摩耗は相手と接する面から、疲労破壊は多くの場合表面の小さな傷から起こる。そこで母材（部品本体の材料）はそのままに、表面に皮膜をつけるか表面の状態を変えて、必要な性質を与える。皮膜をつける方法には、電気で金属を析出させる電気めっき、薬液との反応で薄い皮膜をつくる化成処理、アルミを電解して酸化皮膜を育てる陽極酸化（アルマイト）、溶かした材料を吹き付ける溶射などがある。表面の状態を変える方法には、窒化（窒素を表面にしみ込ませて硬くする処理）やショットピーニングがある。

ショットピーニングでは、硬く小さな粒（投射材）を表面に高速で打ち付ける。表面層は伸びようとするが内部に拘束されるため、押し縮められた状態の応力（圧縮残留応力）が残る。疲労き裂は引張の力で開いて進むので、表面に圧縮応力があると発生も進展もしにくくなる。なお、洗浄やバリ取りは後工程の品質を左右するため、表面処理と一緒に扱われることが多い。

## 主な種類と違い

| 種類 | 原理 | 向いている部品 | 特徴 |
|---|---|---|---|
| 電気めっき | 部品を陰極にし、電解液中の金属イオンを表面に析出させる | [ブレーキキャリパ](https://ygms3208.github.io/parts/brake-caliper/)、[吸排気バルブ](https://ygms3208.github.io/parts/engine-valve/)、[コネクタ（端子・ハウジング）](https://ygms3208.github.io/parts/connector/) | 亜鉛・クロム・錫など目的で金属を選ぶ。凹部は膜が薄くなりやすい |
| 無電解めっき | 還元剤の化学反応で金属を析出させる | [ラジエータグリル（めっき樹脂）](https://ygms3208.github.io/parts/radiator-grille/) | 膜厚が均一になりやすい。樹脂にもめっきの下地をつくれる |
| 化成処理・陽極酸化 | 薬液との反応や電解酸化で、化合物や酸化物の皮膜をつくる | [塗装工場](https://ygms3208.github.io/parts/paint-shop/)、[ピストン](https://ygms3208.github.io/parts/piston/)、[ABS・ESC油圧ユニット](https://ygms3208.github.io/parts/abs-esc-hydraulic-unit/) | 塗装の下地や、耐食・耐摩耗に使う |
| 溶射・コーティング | 溶かした粒子を吹き付ける、またはスラリーや樹脂を塗って固める | [シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)、[排気系・触媒コンバータ](https://ygms3208.github.io/parts/catalytic-converter/)、[ECU（電子制御ユニット）](https://ygms3208.github.io/parts/ecu/) | 摺動・触媒・防湿など、母材にない機能を足せる |
| ショットピーニング・フィレットロール | 投射材やローラで表面を塑性変形させる | [変速機ギヤ](https://ygms3208.github.io/parts/transmission-gear/)、[コイルスプリング](https://ygms3208.github.io/parts/coil-spring/)、[クランクシャフト](https://ygms3208.github.io/parts/crankshaft/) | 膜をつけずに疲労強度を上げる |
| 窒化・軟窒化 | 窒素（軟窒化では窒素と炭素）を表面から拡散させる | 吸排気バルブ | 焼入れのような急冷をしないため、ひずみが小さい |

## 自動車部品での使われ方

表面処理は、目的別に次のように使われる。

- 防錆：塗装工場では、リン酸亜鉛またはジルコニウム系の化成処理で電着塗膜の密着性と耐食性を高める。ブレーキキャリパは亜鉛めっき等、[高強度ボルト](https://ygms3208.github.io/parts/high-strength-bolt/)は亜鉛フレーク塗装などで防錆する。
- 摺動・耐摩耗：ピストンはスカートに固体潤滑樹脂をスクリーン印刷し、トップリング溝に硬質アルマイトを施す。吸排気バルブは軸部に窒化や硬質クロムめっきを施す。シリンダーブロックには、ボア内面に鉄系の溶射皮膜をつけてライナーを省く仕様がある。
- 疲労強度：変速機ギヤ、コイルスプリング、[スタビライザ](https://ygms3208.github.io/parts/stabilizer-bar/)はショットピーニングで、クランクシャフトはフィレットロールで圧縮残留応力を与える。
- 機能皮膜：排気系・触媒コンバータの触媒コーティング、コネクタ（端子・ハウジング）の錫・金の部分めっき、[ヘッドランプ](https://ygms3208.github.io/parts/headlamp/)のアルミ蒸着、ラジエータグリル（めっき樹脂）の装飾めっきがある。
- 清浄化：[バルブボディ（AT油圧制御）](https://ygms3208.github.io/parts/valve-body/)や[コモンレール・高圧燃料ポンプ（ディーゼル）](https://ygms3208.github.io/parts/diesel-common-rail/)は、バリや異物が作動不良につながるため、洗浄後の清浄度（部品に残る異物の量）を管理する。

## 管理ポイントと典型的な不良

- 密着不良・ふくれ：脱脂や洗浄が不十分だと皮膜がはがれる。洗浄液の濃度・温度・汚れを管理する。
- 膜厚のばらつき：電気めっきは形状によって膜厚が変わるため、決めた位置を[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)で測る。
- 水素脆化：高強度鋼を酸洗いや電気めっきすると、侵入した水素で後から割れる遅れ破壊が起こることがある。めっき後のベーキング（加熱して水素を抜く処理）や処理方法の選定で防ぐ。
- ピーニングの過不足：アークハイト（薄い試験片の反り量）とカバレージ（打痕が表面を覆う割合）で管理し、X線で残留応力を確認する。
- 清浄度不足：残った切粉やバリは、油圧部品のスプール固着の原因になる。洗浄液をろ過して異物の量と大きさを測る。
- 封孔・含浸の不足：アルマイトは封孔が不十分だと耐食性が下がる。[トランスミッションケース](https://ygms3208.github.io/parts/transmission-case/)のように鋳巣を樹脂で含浸する部品では、含浸不足が漏れにつながる。

## EV・電動化で変わること

エンジンの摺動部や高温部に使われてきた処理は、エンジン部品の減少とともに減っていく。一方、電動化ユニットでは、電気を通す・絶縁する・湿気から守るための処理が増える。コネクタ（端子・ハウジング）のめっきは接触抵抗の安定に関わり、[駆動モータ ステータ](https://ygms3208.github.io/parts/traction-motor-stator/)ではワニス含浸で巻線を固定・絶縁し、ECU（電子制御ユニット）には防湿コーティングを塗る。環境対応として、ラジエータグリル（めっき樹脂）では六価クロムを使わないエッチングへの移行が進んでいる。

## 参考

- JIS H 0400 電気めっき及び関連処理用語
- JIS H 0201 アルミニウム表面処理用語
- JIS B 2711 ばねのショットピーニング

## 表面処理で使う設備

[めっき設備13](https://ygms3208.github.io/equipment/plating-line/)[洗浄機11](https://ygms3208.github.io/equipment/parts-washer/)[膜厚計6](https://ygms3208.github.io/equipment/coating-thickness-gauge/)[清浄度分析装置6](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)[ショットピーニング機5](https://ygms3208.github.io/equipment/shot-peening-machine/)[溶射装置5](https://ygms3208.github.io/equipment/thermal-spray-system/)[コーティング装置5](https://ygms3208.github.io/equipment/coating-machine/)[含浸装置4](https://ygms3208.github.io/equipment/vacuum-impregnation-system/)[バリ取り装置3](https://ygms3208.github.io/equipment/deburring-machine/)[ショットブラスト機3](https://ygms3208.github.io/equipment/shot-blasting-machine/)[化成処理設備（前処理）3](https://ygms3208.github.io/equipment/conversion-coating-line/)[真空蒸着装置3](https://ygms3208.github.io/equipment/vacuum-metallizing-system/)[スクリーン印刷機3](https://ygms3208.github.io/equipment/screen-printer/)[浸透探傷設備3](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)[高周波焼入れ装置2](https://ygms3208.github.io/equipment/induction-hardening-machine/)[X線残留応力測定装置2](https://ygms3208.github.io/equipment/x-ray-residual-stress-analyzer/)[フィレットロール機1](https://ygms3208.github.io/equipment/fillet-rolling-machine/)[誘導加熱装置1](https://ygms3208.github.io/equipment/induction-heater/)[窒化・軟窒化炉1](https://ygms3208.github.io/equipment/nitriding-furnace/)[熱硬化炉1](https://ygms3208.github.io/equipment/post-curing-oven/)[ろう付け炉1](https://ygms3208.github.io/equipment/brazing-furnace/)[レーザクラッド装置1](https://ygms3208.github.io/equipment/laser-cladding-system/)[PTA肉盛り溶接機1](https://ygms3208.github.io/equipment/pta-hardfacing-machine/)[ハードコート装置1](https://ygms3208.github.io/equipment/hard-coating-system/)[ディップスピン塗装装置1](https://ygms3208.github.io/equipment/dip-spin-coater/)[火炎・プラズマ処理装置1](https://ygms3208.github.io/equipment/flame-plasma-treatment-system/)[染色・熱処理設備1](https://ygms3208.github.io/equipment/dyeing-heat-setting-line/)[シーラー・接着剤塗布装置1](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)[塗装ブース1](https://ygms3208.github.io/equipment/paint-booth/)[乾燥・焼付炉1](https://ygms3208.github.io/equipment/paint-curing-oven/)[粉体塗装設備1](https://ygms3208.github.io/equipment/powder-coating-line/)[ディスペンサ（コーティング・ポッティング）1](https://ygms3208.github.io/equipment/resin-dispensing-system/)[重量測定・選別機1](https://ygms3208.github.io/equipment/weight-sorting-machine/)[X線透過検査装置1](https://ygms3208.github.io/equipment/x-ray-inspection-system/)[セラミック焼成炉1](https://ygms3208.github.io/equipment/ceramic-firing-kiln/)[熱間等方圧加圧装置（HIP）1](https://ygms3208.github.io/equipment/hot-isostatic-press/)

## この図鑑での表面処理の工程

### 完成車工場2

[**塗装工場**OP10脱脂・水洗プレス油と溶接スパッタ、鉄粉を浸漬とスプレーで除去する。化成処理設備（前処理）](https://ygms3208.github.io/parts/paint-shop/#op10)[**塗装工場**OP20化成処理リン酸亜鉛またはジルコニウム系の皮膜をつくり、電着塗膜の密着性と耐食性を高める。化成処理設備（前処理）](https://ygms3208.github.io/parts/paint-shop/#op20)

### エンジン7

[**シリンダーブロック**OP100ボア溶射（ライナーレス仕様）ライナーの代わりに、ボア内面へ鉄系の溶射皮膜をつける。冷却性と軽量化に有利。溶射装置](https://ygms3208.github.io/parts/cylinder-block/#op100)[**シリンダーブロック**OP120洗浄・バリ取り油路の交差部バリと切粉を高圧水で取り、洗浄する。洗浄機](https://ygms3208.github.io/parts/cylinder-block/#op120)[**クランクシャフト**OP130フィレットロールフィレット部をローラで押し固めて圧縮残留応力を与え、疲労強度を上げる（焼入れの代わりに使うこともある）。フィレットロール機](https://ygms3208.github.io/parts/crankshaft/#op130)[**ピストン**OP70表面処理スカートに固体潤滑樹脂をスクリーン印刷し、トップリング溝には硬質アルマイトを施す。スクリーン印刷機、めっき設備](https://ygms3208.github.io/parts/piston/#op70)[**吸排気バルブ**OP70表面処理軸部に窒化や硬質クロムめっきを施して耐摩耗性を上げる。窒化・軟窒化炉、めっき設備](https://ygms3208.github.io/parts/engine-valve/#op70)[**コモンレール・高圧燃料ポンプ（ディーゼル）**OP70洗浄燃料系に異物を残さないよう、高圧水と超音波で洗浄する。洗浄機](https://ygms3208.github.io/parts/diesel-common-rail/#op70)[**排気系・触媒コンバータ**OP30触媒コーティング白金・パラジウム・ロジウムを含むスラリーを担体の壁に塗り、焼き付ける。コーティング装置](https://ygms3208.github.io/parts/catalytic-converter/#op30)

### 駆動系5

[**変速機ギヤ**OP90ショットピーニング歯元に硬い投射材を打ち付けて圧縮残留応力を与え、曲げ疲労強度を上げる。ショットピーニング機](https://ygms3208.github.io/parts/transmission-gear/#op90)[**トランスミッションケース**OP50洗浄切粉と油を除去する。洗浄機](https://ygms3208.github.io/parts/transmission-case/#op50)[**トランスミッションケース**OP60含浸微細な鋳巣に樹脂を真空含浸して漏れを止める。含浸装置](https://ygms3208.github.io/parts/transmission-case/#op60)[**バルブボディ（AT油圧制御）**OP40バリ取り交差穴のバリを高圧水や熱エネルギー法で除く。バリはスプールの固着の原因になる。バリ取り装置](https://ygms3208.github.io/parts/valve-body/#op40)[**バルブボディ（AT油圧制御）**OP50洗浄・清浄度洗浄し、残留異物を管理する。洗浄機](https://ygms3208.github.io/parts/valve-body/#op50)

### シャシー5

[**コイルスプリング**OP50ショットピーニング多段・温間ショットで表面に圧縮残留応力を与える。ショットピーニング機](https://ygms3208.github.io/parts/coil-spring/#op50)[**スタビライザ**OP40ショットピーニング疲労強度を上げる。ショットピーニング機](https://ygms3208.github.io/parts/stabilizer-bar/#op40)[**ブレーキキャリパ**OP30表面処理防錆のため亜鉛めっき等を施す。めっき設備](https://ygms3208.github.io/parts/brake-caliper/#op30)[**ABS・ESC油圧ユニット**OP30バリ取り・洗浄交差穴のバリを高圧水で取り、洗浄する。バリ取り装置、洗浄機](https://ygms3208.github.io/parts/abs-esc-hydraulic-unit/#op30)[**ABS・ESC油圧ユニット**OP40陽極酸化アルマイトで耐食性を持たせる。めっき設備](https://ygms3208.github.io/parts/abs-esc-hydraulic-unit/#op40)

### 電動化ユニット2

[**駆動モータ ステータ**OP60ワニス含浸・絶縁樹脂を含浸・硬化させ、巻線を固定・絶縁する。含浸装置](https://ygms3208.github.io/parts/traction-motor-stator/#op60)[**バッテリケース（電池パック筐体）**OP70洗浄・シーラー塗布切粉と油を洗い流し、合わせ部と接合部にシーラーを塗布する。洗浄機、シーラー・接着剤塗布装置](https://ygms3208.github.io/parts/battery-case/#op70)

### 電装・電子4

[**ECU（電子制御ユニット）**OP70コーティング防湿コーティングを塗布する。ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/parts/ecu/#op70)[**ヘッドランプ**OP20ハードコート耐傷・耐候性のためにハードコートを塗り、UVで硬化させる。ハードコート装置](https://ygms3208.github.io/parts/headlamp/#op20)[**ヘッドランプ**OP40アルミ蒸着リフレクタやエクステンションにアルミを蒸着して鏡面にする。真空蒸着装置](https://ygms3208.github.io/parts/headlamp/#op40)[**コネクタ（端子・ハウジング）**OP20めっきリール状のまま錫・金の部分めっきを連続で行う。めっき設備](https://ygms3208.github.io/parts/connector/#op20)

### 内装・安全部品2

[**エアバッグ**OP20コーティングシリコーンでコーティングして気密性を持たせる。コーティング装置](https://ygms3208.github.io/parts/airbag/#op20)[**シートベルト**OP20染色・熱セット染色し、熱で寸法を安定させる。染色・熱処理設備](https://ygms3208.github.io/parts/seat-belt/#op20)

### 外装・ガラス6

[**バンパー**OP20前処理洗浄し、PPに塗料が付くよう火炎やプラズマで表面を活性化する。洗浄機、火炎・プラズマ処理装置](https://ygms3208.github.io/parts/bumper/#op20)[**フロントウインドシールド（合わせガラス）**OP30黒セラミック印刷周辺に黒いセラミックを印刷する（接着剤の紫外線劣化防止と見栄え）。スクリーン印刷機](https://ygms3208.github.io/parts/windshield/#op30)[**サイド・リアガラス（強化ガラス）**OP20印刷熱線・アンテナの銀ペーストと黒セラミックを印刷する。スクリーン印刷機](https://ygms3208.github.io/parts/side-and-rear-glass/#op20)[**ウェザーストリップ**OP40表面処理・切断植毛やウレタンコートを施し、定寸で切る。コーティング装置](https://ygms3208.github.io/parts/weatherstrip/#op40)[**ラジエータグリル（めっき樹脂）**OP20エッチング・触媒付与表面を化学的に荒らし、めっきが付く触媒を付ける。六価クロムを使わないエッチングへの移行が進む。めっき設備](https://ygms3208.github.io/parts/radiator-grille/#op20)[**ラジエータグリル（めっき樹脂）**OP30めっき無電解ニッケルの後、電解で銅・ニッケル・クロムを重ねる。めっき設備](https://ygms3208.github.io/parts/radiator-grille/#op30)

### 締結・共通部品1

[**高強度ボルト**OP50表面処理亜鉛フレーク塗装などで防錆する。ディップスピン塗装装置](https://ygms3208.github.io/parts/high-strength-bolt/#op50)

### 舶用2ストローク低速主機4

[**低速機関ピストン（クラウン・ピストン棒）**OP60リング溝の硬化処理リング溝の面に硬質クロムめっきを施したり、高周波焼入れで硬くしたりして、リングとの摩耗を抑える（方法は設計による）。めっき設備、高周波焼入れ装置](https://ygms3208.github.io/parts/low-speed-engine-piston/#op60)[**低速機関ピストン（クラウン・ピストン棒）**OP70燃焼面の肉盛り高温腐食や焼損を防ぐため、燃焼面にNi基合金を肉盛りする設計もある。レーザクラッド装置](https://ygms3208.github.io/parts/low-speed-engine-piston/#op70)[**低速機関排気弁（油圧駆動）**OP30弁座部の肉盛り・クラッド耐熱鋼のスピンドルでは、弁座面にNi基・Co基の合金を溶接肉盛りするか、合金粉末をHIPで一体に接合して、耐食性と耐摩耗性を上げる（方式は設計による）。PTA肉盛り溶接機、熱間等方圧加圧装置（HIP）](https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/#op30)[**低速機関排気弁（油圧駆動）**OP50弁棒の表面処理弁棒がガイドと滑る部分に、溶射やめっきなどで硬い皮膜を付ける（方法は設計による）。溶射装置、めっき設備](https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/#op50)

### 舶用4ストローク中速機関2

[**中速機関ピストン（組立式）**OP60リング溝の硬化摩耗を防ぐため、上側のリング溝の側面を高周波焼入れしたり、硬質クロムめっきをしたりする。高周波焼入れ装置、めっき設備](https://ygms3208.github.io/parts/medium-speed-engine-piston/#op60)[**中速機関主軸受メタル**OP60めっき（オーバレイ）3層メタルはニッケルの中間層をはさんで軟らかいめっき層をつけ、高負荷用にはスパッタで硬めの層をつけるものもある。最後にさびと傷を防ぐ薄いすずめっきをする。鉛を使わない材料への切替えが進んでいる。めっき設備、真空蒸着装置](https://ygms3208.github.io/parts/medium-speed-engine-main-bearing/#op60)

### 大型過給機・燃料噴射・排ガス処理2

[**中速機関高圧燃料管・コモンレール**OP60洗浄・清浄度確認管と蓄圧器の内部を洗い、残った異物の量を調べる。洗浄機](https://ygms3208.github.io/parts/medium-speed-high-pressure-fuel-line/#op60)[**舶用排ガススクラバ（SOx洗浄塔）**OP50溶接部の検査・酸洗い溶接部を浸透探傷やX線で検査し、溶接の焼け色を酸洗いで落として、さびにくい表面の膜（不動態皮膜）を回復させる。洗浄機](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/#op50)

### 舶用推進系1

[**プロペラ軸・中間軸**OP90シールライナ・防食シール部に耐食性のライナ（スリーブ）を焼ばめやボルト締めで取り付け、海水に触れる部分を防食被覆する（方式は軸受の潤滑方式や設計による）。誘導加熱装置、塗装ブース](https://ygms3208.github.io/parts/propeller-shaft-intermediate-shaft/#op90)

### データセンター向け発電機セット3

[**発電機セット共通台床（ベースフレーム）**OP60ひずみ取り・ブラスト溶接ひずみをガス加熱やプレスで直し、ショットブラストでスケールとスパッタを落として塗装の下地をつくる。ショットブラスト機](https://ygms3208.github.io/parts/genset-base-frame/#op60)[**発電機セット防音パッケージ（エンクロージャ）**OP50前処理ショットブラストや脱脂・化成処理で、塗料が長く密着する下地をつくる。ショットブラスト機、化成処理設備（前処理）](https://ygms3208.github.io/parts/genset-acoustic-enclosure/#op50)[**発電機セット燃料デイタンク（小出槽）**OP50内面洗浄・防錆内面のスパッタやスケールを取り除いて洗浄し、燃料に溶け出さない防錆処置をする。洗浄機](https://ygms3208.github.io/parts/genset-fuel-day-tank/#op50)

### 同期発電機3

[**同期発電機 固定子鉄心**OP30バリ取り・絶縁補修ブラシやロールでバリを押さえ、必要に応じて絶縁ワニスを追加で塗って焼き付ける。バリ取り装置、乾燥・焼付炉](https://ygms3208.github.io/parts/generator-stator-core/#op30)[**同期発電機 固定子巻線・真空加圧含浸**OP70予熱・真空加圧含浸（VPI）固定子を予熱して湿気を飛ばし、含浸タンクの中で真空に引いてから樹脂を注入し、さらに数気圧で加圧して絶縁の奥まで樹脂を押し込む。含浸装置](https://ygms3208.github.io/parts/generator-stator-winding-vpi/#op70)[**同期発電機 突極形回転子**OP60含浸・硬化回転子全体を樹脂で含浸し、回しながら加熱して硬化させ、コイルが動かないように固める。含浸装置、熱硬化炉](https://ygms3208.github.io/parts/generator-salient-pole-rotor/#op60)

### データセンター向け電気・制御系4

[**データセンター用低圧配電盤（発電機盤・閉鎖形）**OP60ブスバーのめっき・絶縁接続部に錫や銀のめっきをして接触抵抗を安定させ、必要な所は絶縁被覆や絶縁チューブで覆う。めっき設備、粉体塗装設備](https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/#op60)[**データセンター用真空遮断器（VCB）**OP30絶縁筒のメタライズアルミナ磁器の絶縁筒の端面にモリブデン・マンガンのメタライズ層を焼き付け、ニッケルめっきをして金属とろう付けできるようにする（処理済みを購入することも多い）。セラミック焼成炉、めっき設備](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op30)[**データセンター用真空遮断器（VCB）**OP40部品洗浄・脱ガス部品を超音波洗浄し、水素炉や真空炉で加熱して表面と内部のガスを抜く。洗浄機、ろう付け炉](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op40)[**データセンター用主燃料タンク・移送ポンプユニット**OP70ブラスト・二重殻の被覆鋼製タンクの外面をブラストし、漏れを検知するためのすき間（検知層）をとって、ガラス繊維強化プラスチックの外殻を積層する。ショットブラスト機、コーティング装置](https://ygms3208.github.io/parts/data-center-main-fuel-tank/#op70)

### ガスタービン・ガスエンジン発電6

[**ガスタービン 圧縮機翼（動翼・静翼）**OP60ショットピーニング根元と翼面に圧縮残留応力を与え、振動による疲労や、異物が当たったときの損傷に強くする。ショットピーニング機](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/#op60)[**ガスタービン 圧縮機翼（動翼・静翼）**OP70耐食コーティング湿った空気や塩分による腐食、汚れの付着を防ぐため、翼面に耐食皮膜（アルミ粉を含む無機皮膜など）を付けることがある。コーティング装置](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/#op70)[**ガスタービン タービン動翼（一方向凝固・単結晶）**OP110ボンドコート酸化・腐食を防ぐMCrAlY合金を減圧プラズマ溶射や高速フレーム溶射（HVOF）で付けるか、拡散アルミナイズ処理を行う。溶射装置](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/#op110)[**ガスタービン タービン動翼（一方向凝固・単結晶）**OP120遮熱コーティング（TBC）ボンドコートの上にジルコニア系セラミックを大気プラズマ溶射か電子ビーム物理蒸着（EB-PVD）で付け、母材の温度を下げる。溶射装置、真空蒸着装置](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/#op120)[**ガスタービン タービンディスク**OP90ショットピーニング溝や穴の表面に圧縮残留応力を与えて、疲労き裂を出にくくする。ショットピーニング機](https://ygms3208.github.io/parts/gas-turbine-disk/#op90)[**ガスタービン 燃焼器（ライナ・尾筒）**OP60遮熱コーティング燃焼ガスに触れる内面に、ボンドコートとジルコニア系の遮熱コーティングを溶射する。溶射装置](https://ygms3208.github.io/parts/gas-turbine-combustor/#op60)

---
出典：製造工程図鑑「表面処理」https://ygms3208.github.io/methods/surface-treatment/（更新 2026-10-19、CC BY-NC 4.0）
