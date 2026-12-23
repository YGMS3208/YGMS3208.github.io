---
title: "素材工程（材料の受入・切断・混練）とは｜種類・工程と部品の例を図解｜製造工程図鑑"
url: https://ygms3208.github.io/methods/material-preparation/
description: "素材工程とは、鋼板・棒鋼・押出形材・粉末・ゴム・繊維などの材料を受け入れて確かめ、決められた長さや形に切断し、混合・混練や伸線・矯正などの前処理をして、鋳造・鍛造・プレス・切削などの加工に渡せる状態にする準備工程である…"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 素材工程（材料の受入・切断・混練）

素材工程とは、鋼板・棒鋼・押出形材・粉末・ゴム・繊維などの材料を受け入れて確かめ、決められた長さや形に切断し、混合・混練や伸線・矯正などの前処理をして、鋳造・鍛造・プレス・切削などの加工に渡せる状態にする準備工程である。材料の取り違えや欠陥は後工程で見つけにくいため、ここで材料と履歴を確かにしておくことが品質の出発点になる。

- 工程：26
- 部品：26
- 設備：17

## 仕組み

素材工程の役割は、大きく「材料が正しいかを確かめる」「加工しやすい大きさにする」「性質をそろえる」の3つである。どれも製品の形をつくる工程ではないが、ここで生じた誤りは、時間とコストをかけて加工したあとで不良として表に出る。

受入検査では、材料メーカーが発行する材料証明書（検査文書）の化学成分・機械的性質と、現物の寸法・板厚・外観を照合する。外観で見分けにくい鋼種や合金では、携帯式の分析計で成分を確かめることもある。材料の溶解ごとの番号（ヒート番号）やロット番号は、切断後の部材に刻印やラベルで書き写し、製品になるまで引き継ぐ。

切断は、材料の形と厚さで方法を選ぶ。棒鋼や形材は帯のこ・丸のこ・シャーで定寸に切り、厚板はプラズマやガスの熱で溶かして切りながら、溶接用の斜めの面（開先）を付ける。薄板はレーザやシャーで切り、コイル状の鋼板は巻き戻して平らにしてから打ち抜く。1枚の板に多くの部材を並べて切り出す配置（ネスティング）が、材料の歩留まりを左右する。

粉末やゴム、摩擦材の工程では、配合どおりに計量した原料を均一に混ぜることが中心になる。混ぜ方が不十分だと成分が偏り、成形や焼結のあとで密度・硬さ・強さがばらつく。線材は焼鈍で軟らかくしてから引き抜いて径をそろえ、曲がった棒は矯正して真直にする。

## 主な種類と違い

| 種類 | 原理 | 向いている部品 | 特徴 |
|---|---|---|---|
| 受入検査 | 材料証明書と現物の成分・寸法・傷を照合する | [中速機関高圧燃料管・コモンレール](https://ygms3208.github.io/parts/medium-speed-high-pressure-fuel-line/)、[舶用排ガススクラバ（SOx洗浄塔）](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/)、[同期発電機 固定子鉄心](https://ygms3208.github.io/parts/generator-stator-core/) | 取り違えを防ぎ、ヒート番号で履歴をたどれるようにする |
| 棒材・形材の切断 | 帯のこ・丸のこ・シャーで定寸に切る | [電動パワーステアリング（ラック＆ピニオン）](https://ygms3208.github.io/parts/electric-power-steering/)、[ABS・ESC油圧ユニット](https://ygms3208.github.io/parts/abs-esc-hydraulic-unit/)、[バッテリケース（電池パック筐体）](https://ygms3208.github.io/parts/battery-case/) | 切断長さと切り口の直角度が、後の加工の取り代を決める |
| 厚板の熱切断 | プラズマやガスの熱で溶かして切り、開先を付ける | [主機台板（溶接構造）](https://ygms3208.github.io/parts/low-speed-engine-bedplate/)、[架構（フレームボックス）](https://ygms3208.github.io/parts/low-speed-engine-frame-box/)、[発電機セット共通台床（ベースフレーム）](https://ygms3208.github.io/parts/genset-base-frame/) | 数十〜百数十mmの厚板も切れる。熱による変形と硬化を見込む |
| 薄板のレーザ切断・ブランキング | レーザや打抜きで板から形を切り出す | [ガスタービン 燃焼器（ライナ・尾筒）](https://ygms3208.github.io/parts/gas-turbine-combustor/)、[発電機セット燃料デイタンク（小出槽）](https://ygms3208.github.io/parts/genset-fuel-day-tank/)、同期発電機 固定子鉄心 | 形の自由度が高い。ネスティングで歩留まりを上げる |
| 混合・混練 | 粉末やゴムと配合剤を計量して均一に混ぜる | [ブレーキパッド](https://ygms3208.github.io/parts/brake-pad/)、[焼結部品](https://ygms3208.github.io/parts/sintered-parts/)、[タイヤ](https://ygms3208.github.io/parts/tire/)、[ウェザーストリップ](https://ygms3208.github.io/parts/weatherstrip/) | 配合と混ぜ方が、成形後の密度・硬さ・寿命を決める |
| 伸線・矯正・焼鈍 | 線材を引き抜いて径をそろえ、曲がりを直し、熱で軟らかくする | [高強度ボルト](https://ygms3208.github.io/parts/high-strength-bolt/)、電動パワーステアリング（ラック＆ピニオン） | 冷間圧造や切削の前に、寸法と加工しやすさを整える |
| 溶解・鋼塊 | 溶かした鋼や合金を精錬・脱ガスして鋼塊に鋳込む | [舶用クランク軸（組立式）](https://ygms3208.github.io/parts/marine-crankshaft-semi-built/)、[中速機関クランク軸（一体鍛造）](https://ygms3208.github.io/parts/medium-speed-engine-crankshaft/)、[ガスタービン タービンディスク](https://ygms3208.github.io/parts/gas-turbine-disk/) | 介在物や水素を減らし、後の超音波探傷に合格できる素材にする |
| 製織 | 糸を織って布や細幅のベルトにする | [エアバッグ](https://ygms3208.github.io/parts/airbag/) | 糸の密度と織り方で強さと通気が決まる |

## 自動車部品での使われ方

自動車では、鋼板コイルや棒鋼は鉄鋼メーカーで決められた寸法・材質にされて届くことが多く、部品工場の素材工程は切断と前処理が中心になる。

- 棒材・形材：電動パワーステアリング（ラック＆ピニオン）のラックバーは、棒鋼を[ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)で切って[矯正機](https://ygms3208.github.io/equipment/straightening-machine/)で曲がりを直す。ABS・ESC油圧ユニットはアルミの押出材を定寸に切ってブロックにし、バッテリケース（電池パック筐体）は中空の押出形材を所定の長さと角度で切断する。
- 線材：高強度ボルトは、線材を[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)で球状化焼鈍して軟らかくし、[伸線機](https://ygms3208.github.io/equipment/wire-drawing-machine/)で所定の径に引き抜いてから冷間圧造に渡す。
- 粉末・摩擦材：焼結部品は鉄粉に合金粉と潤滑剤を混ぜ、ブレーキパッドは繊維・摩擦調整材・結合材・充填材を計量して[粉体混合機](https://ygms3208.github.io/equipment/powder-mixer/)で均一に混ぜる。
- ゴム：タイヤとウェザーストリップは、ゴムにカーボン・オイル・加硫剤などを[密閉式混練機（バンバリー）](https://ygms3208.github.io/equipment/internal-mixer/)で練り込む。タイヤはトレッドやサイドなど部位ごとに配合が違う。
- 繊維：エアバッグの基布は高密度のナイロンを、[シートベルト](https://ygms3208.github.io/parts/seat-belt/)のウェビングはポリエステルを織機で織る。カーテンエアバッグには、袋の形のまま一体で織る方法がある。

## 舶用エンジン・発電設備での使われ方

舶用エンジンや発電設備では、厚板を溶接して組む構造物と、大型鍛造品のための鋼塊づくりが素材工程の中心になる。少量多品種で部材の形が1つずつ違うため、NC切断とネスティング、材料証明の管理が重要である。

- 溶接構造物：主機台板（溶接構造）や架構（フレームボックス）は、厚さ数十〜百数十mmの鋼板を[プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)で部材の形に切り出し、開先を付ける。発電機セット共通台床（ベースフレーム）、[発電機セット排気系（サイレンサ・伸縮継手）](https://ygms3208.github.io/parts/genset-exhaust-silencer/)、[データセンター用主燃料タンク・移送ポンプユニット](https://ygms3208.github.io/parts/data-center-main-fuel-tank/)も、鋼板の切断から始まる。
- 鋼塊：舶用クランク軸（組立式）や中速機関クランク軸（一体鍛造）の鋼は、[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)で溶かして取鍋精錬と真空脱ガスで清浄にし、数十t以上の鋼塊に鋳込む。ガスタービン タービンディスクのNi基合金は、真空中で溶かしたあと再溶解を重ねて、成分の偏りと介在物を減らす。
- 受入・前処理：中速機関高圧燃料管・コモンレールの厚肉鋼管は、[渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)で内外面の傷を調べる。舶用排ガススクラバ（SOx洗浄塔）の高耐食材は成分と材料証明を確かめて取り違えを防ぎ、[中速機関主軸受メタル](https://ygms3208.github.io/parts/medium-speed-engine-main-bearing/)は鋼板の油と酸化膜を[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)で落として軸受合金を張る準備をする。
- 電気機器：同期発電機 固定子鉄心は、電磁鋼板の鉄損・板厚・絶縁皮膜を確かめ、[ブランキングライン](https://ygms3208.github.io/equipment/blanking-line/)で巻き戻して角板に切る。[データセンター用真空遮断器（VCB）](https://ygms3208.github.io/parts/vacuum-circuit-breaker/)の接点材は、銅とクロムの粉末を混ぜて[焼結炉](https://ygms3208.github.io/equipment/sintering-furnace/)で焼き固めるなどしてつくる。

## 管理ポイントと典型的な不良

- 材料の取り違え：外観が同じでも成分や強度が違う材料は多い。識別色・刻印・バーコードで区別し、置き場を分け、[材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)で証明書と現物を照合する。
- 履歴の途切れ：切断で材料が小さく分かれると、ヒート番号が失われやすい。部材ごとに番号を書き写す。舶用・発電の主要部品では、船級協会や発注者の立会い検査で材料証明の提出を求められることが多い。
- 切断面の不良：熱切断では溶けかすの付着（ドロス）や切り口の硬化、シャー切断ではだれ・かえりが出る。後の溶接割れや機械加工の不良につながるため、切断条件と刃物の状態を管理する。
- 寸法と変形：切断長さがばらつくと、鍛造での欠肉やバリ、切削の取り代不足になる。厚板の熱切断では、熱による反りや細長い部材の曲がりを見込む。
- 混合の不均一：粉末の偏り、ゴムの分散不良や、練りの温度が上がりすぎて加硫が始まってしまう不良（スコーチ）がある。混合の時間・温度・電力を記録し、ロットごとに硬さや密度を確かめる。
- 内部欠陥：鋼塊の介在物や水素は、大型鍛造品の内部の割れや超音波探傷の不合格の原因になる。[溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)による脱ガスと[溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)で抑える。
- 保管中の劣化：鋼材の錆、粉末や繊維の吸湿、ゴム配合物の保管時間の超過は、加工後の不良になる。

## EV・電動化で変わること

電動化では、エンジン用の鍛鋼や鋳物の素材が減り、アルミの押出形材、モータ用の電磁鋼板、ヘアピン巻線の平角線やバスバーに使う銅の比重が上がる。電磁鋼板は薄く高価なため、打抜きの配置で歩留まりを上げることがいっそう重要になる。

電池では、電極材料を溶媒と混ぜる[電極スラリー混練機](https://ygms3208.github.io/equipment/electrode-slurry-mixer/)の工程が品質の出発点になる（図鑑では化学に分類）。電池材料は水分を嫌うため、[ドライルーム](https://ygms3208.github.io/equipment/dry-room/)での保管と受入が求められる。また、素材の受入では、リサイクル材の含有率や製造時のCO2排出量を示す情報の提出を求められる場面が増えている。

## 参考

- JIS G 0404 鋼材の一般受渡し条件
- JIS G 0415 鋼及び鋼製品—検査文書
- JIS G 3193 熱間圧延鋼板及び鋼帯の形状，寸法，質量及びその許容差
- JIS K 6200 ゴム用語

## 素材工程（材料の受入・切断・混練）で使う設備

[材料受入検査9](https://ygms3208.github.io/equipment/incoming-material-inspection/)[プラズマ・ガス切断機6](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)[ビレットシャー・切断機4](https://ygms3208.github.io/equipment/billet-cutting-machine/)[レーザ加工機3](https://ygms3208.github.io/equipment/laser-processing-machine/)[溶解炉3](https://ygms3208.github.io/equipment/melting-furnace/)[密閉式混練機（バンバリー）2](https://ygms3208.github.io/equipment/internal-mixer/)[織機2](https://ygms3208.github.io/equipment/weaving-machine/)[粉体混合機2](https://ygms3208.github.io/equipment/powder-mixer/)[溶湯処理装置1](https://ygms3208.github.io/equipment/melt-treatment-equipment/)[矯正機1](https://ygms3208.github.io/equipment/straightening-machine/)[伸線機1](https://ygms3208.github.io/equipment/wire-drawing-machine/)[ブランキングライン1](https://ygms3208.github.io/equipment/blanking-line/)[焼鈍・焼ならし炉1](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)[焼結炉1](https://ygms3208.github.io/equipment/sintering-furnace/)[洗浄機1](https://ygms3208.github.io/equipment/parts-washer/)[渦流探傷装置1](https://ygms3208.github.io/equipment/eddy-current-tester/)[溶湯品質検査1](https://ygms3208.github.io/equipment/melt-quality-testing/)

## この図鑑での素材工程（材料の受入・切断・混練）の工程

### シャシー3

[**ブレーキパッド**OP20原料計量・混合繊維、摩擦調整材、結合材、充填材を計量し、均一に混ぜる。粉体混合機](https://ygms3208.github.io/parts/brake-pad/#op20)[**ABS・ESC油圧ユニット**OP10素材切断アルミ押出材を定寸に切断する。ビレットシャー・切断機](https://ygms3208.github.io/parts/abs-esc-hydraulic-unit/#op10)[**電動パワーステアリング（ラック＆ピニオン）**OP10ラックバー素材棒鋼を切断し、曲がりを矯正する。ビレットシャー・切断機、矯正機](https://ygms3208.github.io/parts/electric-power-steering/#op10)

### 電動化ユニット1

[**バッテリケース（電池パック筐体）**OP10押出形材の切断中空の押出形材（6000系アルミ）を所定の長さと角度で切断する。ビレットシャー・切断機](https://ygms3208.github.io/parts/battery-case/#op10)

### 内装・安全部品2

[**エアバッグ**OP10基布製織高密度のナイロン66を織る。カーテンエアバッグは袋状に一体で織る（OPW）。織機](https://ygms3208.github.io/parts/airbag/#op10)[**シートベルト**OP10ウェビング製織ポリエステルを細幅織機で織る。織機](https://ygms3208.github.io/parts/seat-belt/#op10)

### 外装・ガラス1

[**ウェザーストリップ**OP10ゴム混練EPDMにカーボン・オイル・加硫剤を混ぜる。密閉式混練機（バンバリー）](https://ygms3208.github.io/parts/weatherstrip/#op10)

### タイヤ・ホイール1

[**タイヤ**OP10精練（混練）ゴムと配合剤を密閉式混練機で練る。部位ごとに配合が違う。密閉式混練機（バンバリー）](https://ygms3208.github.io/parts/tire/#op10)

### 締結・共通部品2

[**高強度ボルト**OP10球状化焼鈍・伸線線材を焼鈍して柔らかくし、所定の径に引き抜く。焼鈍・焼ならし炉、伸線機](https://ygms3208.github.io/parts/high-strength-bolt/#op10)[**焼結部品**OP10混粉鉄粉に合金粉と潤滑剤を混ぜる。粉体混合機](https://ygms3208.github.io/parts/sintered-parts/#op10)

### 舶用2ストローク低速主機3

[**主機台板（溶接構造）**OP10鋼板の受入・切断・開先加工厚さ数十〜百数十mmの鋼板を受け入れ、NC切断機で部材の形に切り出して溶接用の開先を付ける。プラズマ・ガス切断機](https://ygms3208.github.io/parts/low-speed-engine-bedplate/#op10)[**架構（フレームボックス）**OP10鋼板の切断・開先加工厚板を受け入れ、NC切断で側板・隔壁・ガイド部材を切り出して開先を付ける。プラズマ・ガス切断機](https://ygms3208.github.io/parts/low-speed-engine-frame-box/#op10)[**舶用クランク軸（組立式）**OP10鋼塊の製造電気炉で溶かした鋼を取鍋精錬・真空脱ガスし、数十〜数百tの大型鋼塊に鋳込む。溶解炉](https://ygms3208.github.io/parts/marine-crankshaft-semi-built/#op10)

### 舶用4ストローク中速機関2

[**中速機関クランク軸（一体鍛造）**OP10製鋼・鋼塊電気炉で溶かした鋼を取鍋精錬と真空脱ガスで清浄にし、数十tの鋼塊（インゴット）に鋳込む。水素や介在物を減らすことが、後の超音波探傷に合格する前提になる。溶解炉、溶湯処理装置](https://ygms3208.github.io/parts/medium-speed-engine-crankshaft/#op10)[**中速機関主軸受メタル**OP10鋼板の準備低炭素鋼の帯板・厚板を受け入れて切断し、軸受合金を張る面の油と酸化膜を落とす。洗浄機](https://ygms3208.github.io/parts/medium-speed-engine-main-bearing/#op10)

### 大型過給機・燃料噴射・排ガス処理2

[**中速機関高圧燃料管・コモンレール**OP10鋼管の受入れ厚肉の継目無鋼管の寸法と内外面の傷、材料証明を確かめる。—](https://ygms3208.github.io/parts/medium-speed-high-pressure-fuel-line/#op10)[**舶用排ガススクラバ（SOx洗浄塔）**OP10材料の受入れ高耐食ステンレス鋼やニッケル合金の板の成分・板厚と材料証明を確かめ、取り違えを防ぐ。—](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/#op10)

### データセンター向け発電機セット3

[**発電機セット共通台床（ベースフレーム）**OP10鋼材受入・切断厚板をNC熱切断機で切り出し、溶接する縁には開先（斜めの面）を付ける。形鋼は帯のこで定寸に切る。プラズマ・ガス切断機、ビレットシャー・切断機](https://ygms3208.github.io/parts/genset-base-frame/#op10)[**発電機セット燃料デイタンク（小出槽）**OP10板材切断鋼板をレーザやシャーで切断し、ノズル穴をあける。レーザ加工機](https://ygms3208.github.io/parts/genset-fuel-day-tank/#op10)[**発電機セット排気系（サイレンサ・伸縮継手）**OP10胴板・仕切り板の切断鋼板から胴板、鏡板、仕切り板を切り出す。プラズマ・ガス切断機](https://ygms3208.github.io/parts/genset-exhaust-silencer/#op10)

### 同期発電機2

[**同期発電機 固定子フレーム**OP10鋼板の切断端板（リング状の板）、リブ、外板、脚、吊り金具を鋼板からNC切断する。少量多品種のため、1枚の板に多くの部材を並べて（ネスティング）切り出す。レーザ加工機、プラズマ・ガス切断機](https://ygms3208.github.io/parts/generator-stator-frame/#op10)[**同期発電機 固定子鉄心**OP10受入・ブランク切断電磁鋼板コイルの鉄損・板厚・皮膜を確認し、巻き戻して平らにし、決まった大きさの角板（ブランク）に切断する。ブランキングライン](https://ygms3208.github.io/parts/generator-stator-core/#op10)

### データセンター向け電気・制御系2

[**データセンター用真空遮断器（VCB）**OP10接点材料の製造銅とクロムの粉末を混ぜて真空中で焼結するなどして、アークに強く溶着しにくい銅クロム接点材をつくる。焼結炉](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op10)[**データセンター用主燃料タンク・移送ポンプユニット**OP10鋼板の切断・開先鋼板から胴板・鏡板・補強材を切り出し、溶接する縁に開先を付ける。プラズマ・ガス切断機](https://ygms3208.github.io/parts/data-center-main-fuel-tank/#op10)

### ガスタービン・ガスエンジン発電2

[**ガスタービン タービンディスク**OP10溶解・鋼塊Ni基合金は真空誘導溶解（VIM）でつくった電極を、エレクトロスラグ再溶解（ESR）や真空アーク再溶解（VAR）でもう一度溶かし、介在物と偏析の少ない鋼塊にする。鋼のディスクも、真空脱ガスや再溶解で清浄度を高める。溶解炉](https://ygms3208.github.io/parts/gas-turbine-disk/#op10)[**ガスタービン 燃焼器（ライナ・尾筒）**OP10板の切断耐熱合金の薄板をレーザで展開形状に切断する。レーザ加工機](https://ygms3208.github.io/parts/gas-turbine-combustor/#op10)

---
出典：製造工程図鑑「素材工程（材料の受入・切断・混練）」https://ygms3208.github.io/methods/material-preparation/（更新 2026-10-19、CC BY-NC 4.0）
