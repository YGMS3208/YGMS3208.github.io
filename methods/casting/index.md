---
title: "鋳造とは｜種類・工程と部品の例を図解｜製造工程図鑑"
url: https://ygms3208.github.io/methods/casting/
description: "鋳造とは、金属を溶かして液体（溶湯）にし、型の空洞に流し込んで冷やし固め、目的の形をつくる加工法である。内部に空洞や油路を持つ複雑な形状を一度につくれるため、エンジンのブロックや各種ケースに広く使われる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 鋳造

鋳造とは、金属を溶かして液体（溶湯）にし、型の空洞に流し込んで冷やし固め、目的の形をつくる加工法である。内部に空洞や油路を持つ複雑な形状を一度につくれるため、エンジンのブロックや各種ケースに広く使われる。

- 工程：62
- 部品：29
- 設備：31

## 仕組み

鋳造は「溶かす→型に満たす→固める→取り出す→仕上げる」の順に進む。型の空洞の形がそのまま製品の外形になり、内部の空洞は砂を固めた「中子（なかご）」を型の中に置いてつくる。[シリンダーヘッド](https://ygms3208.github.io/parts/cylinder-head/)のウォータジャケット（冷却水の通路）や吸排気ポートは、中子で形づくる代表例である。

金属は固まるときに体積が縮む（凝固収縮）。最後に固まる部分へ溶湯を補給できないと、内部に空洞（引け巣）が残る。そのため型には、溶湯の入口となる湯口、溶湯をためて補給する押湯（おしゆ）、先端の空気や冷えた溶湯を逃がすオーバーフローを設け、鋳造後に切断する。

溶湯の品質も製品を左右する。アルミの溶湯は水素を溶かし込みやすく、固まるときに気泡になるため、脱ガス処理で水素や酸化物を除く。鋳鉄では、マグネシウムで黒鉛を球状にする球状化処理により、ねずみ鋳鉄より強く粘り強いダクタイル鋳鉄をつくる。

## 主な種類と違い

| 種類 | 原理・型 | 向いている部品 | 特徴 |
|---|---|---|---|
| 砂型鋳造（生型） | 粘土と水を混ぜた砂を固めた型に、重力で注湯する。型は毎回壊す | [デフケース](https://ygms3208.github.io/parts/differential-case/)、[ステアリングナックル](https://ygms3208.github.io/parts/steering-knuckle/)、[ブレーキディスクロータ](https://ygms3208.github.io/parts/brake-rotor/) | 鋳鉄の量産の主力。型費が安く中空形状に強いが、寸法精度と鋳肌は金型に劣る |
| 重力金型鋳造 | 金属製の型に重力で注湯する。砂中子と組み合わせることも多い | [ピストン](https://ygms3208.github.io/parts/piston/)、シリンダーヘッド | 速く冷えるため組織が細かく、機械的性質がよい |
| 低圧鋳造 | 密閉炉の溶湯を低い気体圧力で下から押し上げ、金型に静かに満たす | [アルミホイール](https://ygms3208.github.io/parts/aluminum-wheel/)、シリンダーヘッド | 流れが穏やかで巻き込み欠陥が少ない。1回の鋳造時間はダイカストより長い |
| 高圧ダイカスト | 溶湯を高速・高圧で金型に射出する | [シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)、[トランスミッションケース](https://ygms3208.github.io/parts/transmission-case/)、[バルブボディ（AT油圧制御）](https://ygms3208.github.io/parts/valve-body/)、[モータ・e-Axleハウジング](https://ygms3208.github.io/parts/e-axle-housing/) | 薄肉・複雑形状を短いサイクルで量産できる。空気を巻き込みやすく、熱処理や溶接に制約が出やすい |
| 精密鋳造（ロストワックス） | ろう（ワックス）の模型をセラミックで覆い、ろうを溶かし出した型に注湯する | [ターボチャージャー](https://ygms3208.github.io/parts/turbocharger/)（タービンホイール） | 薄い翼などを高精度に鋳造でき、削りにくい材料の加工を減らせる。コストは高い |

## 自動車部品での使われ方

自動車の鋳造材料はアルミ合金と鋳鉄が中心で、求められる強度・気密・生産量で工法を選ぶ。

- アルミの高圧ダイカスト：シリンダーブロック、トランスミッションケース、バルブボディ（AT油圧制御）、モータ・e-Axleハウジングなどの薄肉ケース類。シリンダーブロックは鋳鉄ライナーを鋳ぐるむ（型に置いた部品を溶湯で包んで一体にする）。
- アルミの低圧・重力鋳造：強度や気密が必要なシリンダーヘッド、アルミホイール、ピストン。鋳造後に溶体化・時効などの熱処理で強度を上げる。
- 鋳鉄の砂型鋳造：ダクタイル鋳鉄のデフケース、ステアリングナックル、[ブレーキキャリパ](https://ygms3208.github.io/parts/brake-caliper/)と、ねずみ鋳鉄のブレーキディスクロータ。
- 精密鋳造：ターボチャージャーのタービンホイールは、Ni基超合金を真空中で鋳込む。
- 大型ダイカスト：車体骨格を一度に鋳造する[一体鋳造アンダーボディ（ギガキャスト）](https://ygms3208.github.io/parts/gigacast-underbody/)。

## 管理ポイントと典型的な不良

- 鋳巣（いす）：内部に残る空洞。ガスによるガス巣と凝固収縮による引け巣があり、強度低下や漏れの原因になる。脱ガス、押湯と冷却の設計、真空ダイカストで抑え、X線透過検査で確認する。
- 湯回り不良・湯境：溶湯が型の先端まで満ちる前に固まる、または合流した溶湯が溶け合わず境目が残る不良。溶湯温度、金型温度、充填速度を管理する。
- 介在物：酸化物や砂が製品に入り込む不良。溶湯処理、フィルタ、湯口の設計で防ぐ。
- 焼付き：ダイカストで溶湯が金型に張り付く不良。離型剤の塗布と金型温度を管理する。
- 割れ：凝固の終わりに収縮が妨げられて生じる。表面の割れは浸透探傷で調べる。
- 黒鉛の球状化不良：鋳鉄の球状化処理の効果は時間とともに薄れるため、注湯までの時間を管理し、組織観察で確認する。

## EV・電動化で変わること

エンジンがなくなると、シリンダーブロックやシリンダーヘッドの鋳物は減る。代わりに、モータ・e-Axleハウジングやインバータ・電池パックのケースなど、大型のアルミダイカストが増える。冷却水の通路を鋳物の中に設けたモータケースもあり、中空形状をつくれる鋳造の強みが生きる。

車体では、多数のプレス部品と溶接を1つの大型ダイカストに置き換える一体鋳造アンダーボディ（ギガキャスト）が実用化されている。型締力が目安として6,000〜12,000t級の超大型[ダイカストマシン](https://ygms3208.github.io/equipment/die-casting-machine/)、熱処理なしで伸びと強度が出る専用合金、巻き込みガスを減らす真空ダイカストが要素技術で、大物全体の寸法精度の確保や損傷時の補修方法が課題とされる。

## 参考

- JIS B 0403 鋳造品―寸法公差方式及び削り代方式
- JIS H 5302 アルミニウム合金ダイカスト
- JIS G 5501 ねずみ鋳鉄品
- JIS G 5502 球状黒鉛鋳鉄品

## 鋳造で使う設備

[溶解炉17](https://ygms3208.github.io/equipment/melting-furnace/)[溶湯処理装置10](https://ygms3208.github.io/equipment/melt-treatment-equipment/)[ショットブラスト機10](https://ygms3208.github.io/equipment/shot-blasting-machine/)[自硬性砂型造型設備（大型鋳物）10](https://ygms3208.github.io/equipment/no-bake-sand-molding/)[溶湯品質検査9](https://ygms3208.github.io/equipment/melt-quality-testing/)[砂落とし・湯口切断機7](https://ygms3208.github.io/equipment/shakeout-degating-machine/)[生型造型機（砂型造型ライン）6](https://ygms3208.github.io/equipment/green-sand-molding-line/)[中子造型機6](https://ygms3208.github.io/equipment/core-shooter/)[ダイカストマシン5](https://ygms3208.github.io/equipment/die-casting-machine/)[精密鋳造設備（ロストワックス）5](https://ygms3208.github.io/equipment/investment-casting-equipment/)[遠心鋳造機5](https://ygms3208.github.io/equipment/centrifugal-casting-machine/)[重力金型鋳造機3](https://ygms3208.github.io/equipment/gravity-die-casting-machine/)[トリミングプレス3](https://ygms3208.github.io/equipment/trim-press/)[オートクレーブ3](https://ygms3208.github.io/equipment/autoclave/)[超音波探傷装置3](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)[立形旋盤2](https://ygms3208.github.io/equipment/vertical-turning-lathe/)[低圧鋳造機2](https://ygms3208.github.io/equipment/low-pressure-casting-machine/)[めっき設備2](https://ygms3208.github.io/equipment/plating-line/)[ハンドリングロボット2](https://ygms3208.github.io/equipment/material-handling-robot/)[X線透過検査装置2](https://ygms3208.github.io/equipment/x-ray-inspection-system/)[セラミック焼成炉2](https://ygms3208.github.io/equipment/ceramic-firing-kiln/)[横中ぐりフライス盤2](https://ygms3208.github.io/equipment/horizontal-boring-mill/)[横形マシニングセンタ1](https://ygms3208.github.io/equipment/horizontal-machining-center/)[5軸マシニングセンタ1](https://ygms3208.github.io/equipment/5-axis-machining-center/)[射出成形機1](https://ygms3208.github.io/equipment/injection-molding-machine/)[非接触3D測定機1](https://ygms3208.github.io/equipment/optical-3d-scanner/)[画像検査装置1](https://ygms3208.github.io/equipment/vision-inspection-system/)[浸透探傷設備1](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)[一方向凝固・単結晶鋳造炉1](https://ygms3208.github.io/equipment/directional-solidification-furnace/)[天井クレーン（大型）1](https://ygms3208.github.io/equipment/overhead-crane/)[レーザトラッカ1](https://ygms3208.github.io/equipment/laser-tracker/)

## この図鑑での鋳造の工程

### ボディ部品3

[**一体鋳造アンダーボディ（ギガキャスト）**OP10溶解・溶湯処理熱処理しなくても伸びと強度が出る専用合金を溶かし、脱ガスで水素と介在物を除く。溶解炉、溶湯処理装置](https://ygms3208.github.io/parts/gigacast-underbody/#op10)[**一体鋳造アンダーボディ（ギガキャスト）**OP20超大型ダイカスト型締力6,000〜12,000t級のマシンで、1ショットで車体の大物骨格を鋳造する。真空ダイカストで巻き込みガスを減らす。ダイカストマシン、ハンドリングロボット](https://ygms3208.github.io/parts/gigacast-underbody/#op20)[**一体鋳造アンダーボディ（ギガキャスト）**OP30トリミング湯口・オーバーフローを切断する。トリミングプレス](https://ygms3208.github.io/parts/gigacast-underbody/#op30)

### エンジン9

[**シリンダーブロック**OP10溶解・溶湯処理アルミ地金とリターン材を溶かし、脱ガスで水素と酸化物を除く。溶解炉、溶湯処理装置](https://ygms3208.github.io/parts/cylinder-block/#op10)[**シリンダーブロック**OP20鋳造（高圧ダイカスト）鋳鉄ライナーを金型にセットし、溶湯を高速で射出して鋳ぐるむ。高強度品は低圧鋳造や砂型を使う。ダイカストマシン、ハンドリングロボット](https://ygms3208.github.io/parts/cylinder-block/#op20)[**シリンダーブロック**OP30トリミング・ショット湯口・オーバーフロー・バリを除き、ショットで表面を整える。トリミングプレス、ショットブラスト機](https://ygms3208.github.io/parts/cylinder-block/#op30)[**シリンダーヘッド**OP10中子造型ウォータジャケット、吸排気ポート、油路の形を砂中子でつくる。中子造型機](https://ygms3208.github.io/parts/cylinder-head/#op10)[**シリンダーヘッド**OP20鋳造（低圧・重力）金型に砂中子を組み込み、低圧または重力で注湯する。燃焼室側を急冷して組織を細かくする。低圧鋳造機、重力金型鋳造機](https://ygms3208.github.io/parts/cylinder-head/#op20)[**シリンダーヘッド**OP30砂落とし・湯口切断中子砂を振動・加熱で落とし、湯口を切断する。砂落とし・湯口切断機、ショットブラスト機](https://ygms3208.github.io/parts/cylinder-head/#op30)[**ピストン**OP10鋳造（金型重力鋳造）金型に注湯して鋳造する。ディーゼルや高負荷用はトップリング溝にニレジスト耐摩環を鋳ぐるむ。溶解炉、重力金型鋳造機](https://ygms3208.github.io/parts/piston/#op10)[**ターボチャージャー**OP10タービンホイール精密鋳造ワックス模型をセラミックで覆って鋳型をつくり、真空中でNi基超合金を鋳込む（ロストワックス）。精密鋳造設備（ロストワックス）](https://ygms3208.github.io/parts/turbocharger/#op10)[**ターボチャージャー**OP40ハウジング鋳造・加工タービンハウジングを砂型鋳造し、横形MCでフランジ・スクロール部を加工する。生型造型機（砂型造型ライン）、横形マシニングセンタ](https://ygms3208.github.io/parts/turbocharger/#op40)

### 駆動系6

[**トランスミッションケース**OP10高圧ダイカスト大型の薄肉ケースをダイカストで鋳造する。ダイカストマシン](https://ygms3208.github.io/parts/transmission-case/#op10)[**トランスミッションケース**OP20トリミング・ショット湯口・バリを除き、表面を整える。トリミングプレス、ショットブラスト機](https://ygms3208.github.io/parts/transmission-case/#op20)[**バルブボディ（AT油圧制御）**OP10ダイカスト薄肉で複雑な油路を持つブロックを鋳造する。ダイカストマシン](https://ygms3208.github.io/parts/valve-body/#op10)[**デフケース**OP10溶解・球状化処理鋳鉄を溶かし、マグネシウムで黒鉛を球状化する。溶解炉、溶湯処理装置](https://ygms3208.github.io/parts/differential-case/#op10)[**デフケース**OP20造型・鋳造生型に中子を組み、注湯する。生型造型機（砂型造型ライン）、中子造型機](https://ygms3208.github.io/parts/differential-case/#op20)[**デフケース**OP30砂落とし・仕上げ砂を落とし、ショットとグラインダで仕上げる。ショットブラスト機](https://ygms3208.github.io/parts/differential-case/#op30)

### シャシー5

[**ステアリングナックル**OP10溶解・造型・鋳造球状化処理した溶湯を生型に注湯する。溶解炉、生型造型機（砂型造型ライン）、溶湯処理装置](https://ygms3208.github.io/parts/steering-knuckle/#op10)[**ステアリングナックル**OP20砂落とし・ショット・仕上げ砂を落とし、湯口を切り、ショットで仕上げる。ショットブラスト機](https://ygms3208.github.io/parts/steering-knuckle/#op20)[**ブレーキディスクロータ**OP10溶解・造型・鋳造生型にベンチ（通風）穴用の中子を組み、注湯する。溶解炉、生型造型機（砂型造型ライン）、中子造型機](https://ygms3208.github.io/parts/brake-rotor/#op10)[**ブレーキディスクロータ**OP20砂落とし・ショット砂を落とし、表面を整える。ショットブラスト機](https://ygms3208.github.io/parts/brake-rotor/#op20)[**ブレーキキャリパ**OP10鋳造鋳鉄は生型、アルミは重力・低圧鋳造でつくる。生型造型機（砂型造型ライン）、重力金型鋳造機](https://ygms3208.github.io/parts/brake-caliper/#op10)

### 電動化ユニット1

[**モータ・e-Axleハウジング**OP10高圧ダイカスト大型ケースをダイカストで鋳造する。ダイカストマシン](https://ygms3208.github.io/parts/e-axle-housing/#op10)

### タイヤ・ホイール2

[**アルミホイール**OP10溶解・溶湯処理アルミを溶かし、脱ガスする。溶解炉、溶湯処理装置](https://ygms3208.github.io/parts/aluminum-wheel/#op10)[**アルミホイール**OP20低圧鋳造下から溶湯を押し上げて金型に充填する。低圧鋳造機](https://ygms3208.github.io/parts/aluminum-wheel/#op20)

### 舶用2ストローク低速主機8

[**主機台板（溶接構造）**OP20軸受台の鋳造・荒加工主軸受を受ける軸受台（ベアリングサポート）を鋳鋼でつくり、溶接前に開先と基準面を荒加工して内部を探傷する。自硬性砂型造型設備（大型鋳物）、横中ぐりフライス盤](https://ygms3208.github.io/parts/low-speed-engine-bedplate/#op20)[**シリンダフレーム（掃気室一体）**OP10模型・造型木型や発泡模型と、掃気室・ライナ穴をつくる大きな砂中子を用意し、フラン砂などの自硬性砂で大型の鋳型をつくる。自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/parts/low-speed-engine-cylinder-frame/#op10)[**シリンダフレーム（掃気室一体）**OP20溶解・注湯誘導炉などで溶かした鋳鉄を、成分と温度を確かめてから大型の取鍋で注ぐ。1個数t〜数十t。溶解炉、溶湯処理装置](https://ygms3208.github.io/parts/low-speed-engine-cylinder-frame/#op20)[**シリンダフレーム（掃気室一体）**OP30冷却・型ばらし・湯口切断鋳型の中で時間をかけて冷やした後（大物は数日）、砂を落として湯口・押湯を切断し、ブラストで表面を清掃する。砂落とし・湯口切断機、ショットブラスト機](https://ygms3208.github.io/parts/low-speed-engine-cylinder-frame/#op30)[**低速機関シリンダライナ**OP10溶解・成分調整誘導炉で溶かした鋳鉄に合金元素を加え、成分と温度を確かめる。溶解炉、溶湯処理装置](https://ygms3208.github.io/parts/low-speed-engine-cylinder-liner/#op10)[**低速機関シリンダライナ**OP20鋳造回転する金型に溶湯を注ぎ、遠心力で緻密な筒をつくる遠心鋳造か、砂型に立てて鋳込む方法でつくる（つば部の形や大きさ、工場によって異なる）。遠心鋳造機、自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/parts/low-speed-engine-cylinder-liner/#op20)[**クロスヘッド（ピン・シュー）**OP70ガイドシュー本体の製作鋳鋼（または鋼）でシュー本体をつくり、ホワイトメタルを張る面を荒加工する。自硬性砂型造型設備（大型鋳物）、横中ぐりフライス盤](https://ygms3208.github.io/parts/low-speed-engine-crosshead/#op70)[**クロスヘッド（ピン・シュー）**OP80ホワイトメタルの鋳込みシュー本体の摺動面に錫の下地をつけ（ティンニング）、溶かしたホワイトメタル（錫基の軸受合金）を鋳込んで密着させる。めっき設備、溶解炉](https://ygms3208.github.io/parts/low-speed-engine-crosshead/#op80)

### 舶用4ストローク中速機関10

[**中速機関シリンダブロック**OP10模型・中子取りの製作木型・樹脂型や発泡スチロールの模型と、中子をつくる型（中子取り）を用意する。生産台数が少ないため、金型ではなく木型・樹脂型を使うのが一般的。5軸マシニングセンタ](https://ygms3208.github.io/parts/medium-speed-engine-block/#op10)[**中速機関シリンダブロック**OP20造型・中子組みフラン樹脂などの自硬性砂を大型の鋳枠や床のピットに込めて外型をつくり、クランク室・水路・油路の中子を組み込んで型を合わせる。自硬性砂型造型設備（大型鋳物）、中子造型機、天井クレーン（大型）](https://ygms3208.github.io/parts/medium-speed-engine-block/#op20)[**中速機関シリンダブロック**OP30溶解・球状化処理・注湯誘導炉で溶かした鋳鉄にマグネシウム合金を加えて黒鉛を球状にし、接種してから取鍋で数t〜数十tを一気に注湯する。溶解炉、溶湯処理装置](https://ygms3208.github.io/parts/medium-speed-engine-block/#op30)[**中速機関シリンダブロック**OP40型内冷却・型ばらし・押湯除去肉の厚い大物は固まって冷えるまで型の中で数日置き、型をばらしてから押湯・湯口を切断し、ショットで焼き付いた砂を落とす。砂落とし・湯口切断機、ショットブラスト機](https://ygms3208.github.io/parts/medium-speed-engine-block/#op40)[**中速機関シリンダヘッド**OP10中子造型・造型吸排気ポート、冷却水路、燃料弁穴まわりを形づくる多数の中子を組み合わせ、自硬性砂などの砂型に組み込む。中子造型機、自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-head/#op10)[**中速機関シリンダヘッド**OP20溶解・注湯合金を加えた鋳鉄を誘導炉で溶かし、接種や球状化（CV化）処理をして注湯する。燃焼面は高温と圧力を繰り返し受けるため、黒鉛の形と強度の管理が重要。溶解炉、溶湯処理装置](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-head/#op20)[**中速機関シリンダヘッド**OP30砂落とし・ショット細い水路に詰まった中子砂を振動とショットで落とし、内視鏡で残砂がないか確かめる。砂落とし・湯口切断機、ショットブラスト機](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-head/#op30)[**中速機関ピストン（組立式）**OP30スカートの鋳造スカートはダクタイル鋳鉄を砂型で鋳造する（アルミ合金の鍛造品を使う機種もある）。生型造型機（砂型造型ライン）、溶湯処理装置](https://ygms3208.github.io/parts/medium-speed-engine-piston/#op30)[**中速機関シリンダライナ**OP10溶解合金元素を加えたねずみ鋳鉄を誘導炉で溶かし、成分と温度をそろえる。溶解炉](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-liner/#op10)[**中速機関シリンダライナ**OP20遠心鋳造回転する金型に溶湯を注ぎ、遠心力で型の内面に押し付けて厚肉の円筒にする。軽い介在物は内側に集まり、後の加工で削り取られる。遠心鋳造機](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-liner/#op20)

### 大型過給機・燃料噴射・排ガス処理5

[**舶用過給機タービン翼車・ロータ**OP10ワックス模型・シェル造型金型にワックスを射出して翼車の模型をつくり、湯口を付けて、セラミックの泥しょう（スラリー）と砂を何層も付けては乾かし、殻状の鋳型（シェル）をつくる。精密鋳造設備（ロストワックス）](https://ygms3208.github.io/parts/marine-turbocharger-turbine-rotor/#op10)[**舶用過給機タービン翼車・ロータ**OP20脱ロウ・焼成高圧の蒸気釜でワックスを溶かし出し、シェルを高温で焼き固めて鋳込み前に予熱する。オートクレーブ、セラミック焼成炉](https://ygms3208.github.io/parts/marine-turbocharger-turbine-rotor/#op20)[**舶用過給機タービン翼車・ロータ**OP30真空溶解・鋳込みNi基超合金を真空中で溶かして、予熱したシェルに鋳込む。薄い翼の先端まで湯が回るよう、鋳型の温度と鋳込みの速さを管理する。精密鋳造設備（ロストワックス）](https://ygms3208.github.io/parts/marine-turbocharger-turbine-rotor/#op30)[**舶用過給機タービン翼車・ロータ**OP40シェル除去・湯口切断シェルを衝撃や薬品で落とし、湯口を切断して鋳肌を整える。砂落とし・湯口切断機、ショットブラスト機](https://ygms3208.github.io/parts/marine-turbocharger-turbine-rotor/#op40)[**舶用過給機（ケーシング・組立・試験）**OP10ケーシングの鋳造ガス入口・タービン側のケーシングは耐熱性のある鋳鉄や鋳鋼で、コンプレッサ側はアルミ合金で、流路の中子を組んだ砂型で鋳造する。自硬性砂型造型設備（大型鋳物）、中子造型機](https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/#op10)

### 舶用推進系7

[**舶用減速機（ケース・組立試験）**OP50軸受の製作鋼の裏金にホワイトメタルを遠心鋳造で張り、内面を中ぐりする（市販の軸受を使うこともある）。遠心鋳造機、立形旋盤](https://ygms3208.github.io/parts/marine-gearbox-assembly/#op50)[**固定ピッチプロペラ**OP10鋳型の製作翼の正面（圧力面）を下にして、回転する掻き板でらせん状の翼面を砂に写す方法や、模型を使う方法で、自硬性砂の大きな鋳型をつくる。自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/parts/fixed-pitch-propeller/#op10)[**固定ピッチプロペラ**OP20溶解・注湯銅合金を溶かして成分を調整し、複数の炉・取鍋から短時間で一気に注ぐ。溶解炉](https://ygms3208.github.io/parts/fixed-pitch-propeller/#op20)[**固定ピッチプロペラ**OP30冷却・型ばらし・押湯切断鋳型の中で数日かけて冷やし、砂を落として押湯・湯口を切断する。砂落とし・湯口切断機](https://ygms3208.github.io/parts/fixed-pitch-propeller/#op30)[**可変ピッチプロペラ（ハブ・翼・油圧機構）**OP10ハブ・翼の鋳造ハブ本体と翼を別々に鋳造する。翼は根元にハブへボルトで留めるフランジを持つ。自硬性砂型造型設備（大型鋳物）、溶解炉](https://ygms3208.github.io/parts/controllable-pitch-propeller/#op10)[**船尾管軸受・シール**OP10裏金（ブッシュ）の製作鋳鉄や鋼で軸受の筒（裏金）をつくり、外径と内径を荒加工する。遠心鋳造機、立形旋盤](https://ygms3208.github.io/parts/stern-tube-bearing-seal/#op10)[**船尾管軸受・シール**OP20ホワイトメタルの鋳込み裏金の内面を清浄にして錫の下地をつけ（ティンニング）、回転させながらホワイトメタルを鋳込む。遠心鋳造機、めっき設備、溶解炉](https://ygms3208.github.io/parts/stern-tube-bearing-seal/#op20)

### ガスタービン・ガスエンジン発電6

[**ガスタービン タービン動翼（一方向凝固・単結晶）**OP10セラミック中子・ワックス模型冷却通路の形をしたセラミック中子を射出成形して焼成し、金型に置いてワックスを射出し、翼の模型をつくる。射出成形機、セラミック焼成炉](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/#op10)[**ガスタービン タービン動翼（一方向凝固・単結晶）**OP20ツリー組立・シェル造型模型を湯口系のワックスに取り付け、単結晶では結晶を1つに絞るらせん状の通路（セレクタ）か種結晶を付ける。セラミックのスラリに浸してスタッコ（砂）をまぶす作業を、乾燥をはさんで何回も繰り返し、殻（シェル）をつくる。精密鋳造設備（ロストワックス）](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/#op20)[**ガスタービン タービン動翼（一方向凝固・単結晶）**OP30脱ろう・焼成蒸気の加圧容器でワックスを溶かし出し、シェルを高温で焼いて強くする。オートクレーブ、精密鋳造設備（ロストワックス）](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/#op30)[**ガスタービン タービン動翼（一方向凝固・単結晶）**OP40一方向凝固・単結晶鋳造真空炉の中でシェルを高温に保って溶かした超合金を注ぎ、鋳型を加熱部から冷却部へゆっくり引き下げて下から上へ固める。結晶粒界を翼の長さ方向にそろえる（一方向凝固）か、粒界のない1つの結晶にする（単結晶）。一方向凝固・単結晶鋳造炉](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/#op40)[**ガスタービン タービン動翼（一方向凝固・単結晶）**OP50型ばらし・中子の除去シェルを振動やブラストで落とし、湯口を切断する。内部のセラミック中子は、加圧したアルカリ液で溶かし出す。砂落とし・湯口切断機、オートクレーブ](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/#op50)[**ガスタービン ケーシング**OP10鋳造自硬性の砂型で上下半割りのケーシングを鋳造する。肉厚の違う部分が多いため、押湯と冷やし金で固まる順番を整える。自硬性砂型造型設備（大型鋳物）、溶解炉](https://ygms3208.github.io/parts/gas-turbine-casing/#op10)

---
出典：製造工程図鑑「鋳造」https://ygms3208.github.io/methods/casting/（更新 2026-10-19、CC BY-NC 4.0）
