---
title: "中速機関シリンダブロックの製造工程｜鋳造から切削まで12工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/medium-speed-engine-block/
description: "中速機関シリンダブロックは鋳造→熱処理→切削の流れでつくられる。全12工程の内容と、使う工作機械・検査機、縮み代（鋳物の収縮）などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用4ストローク中速機関](https://ygms3208.github.io/systems/marine-medium-speed-engine/)

# 中速機関シリンダブロックの製造工程

中速機関シリンダブロック

ダクタイル鋳鉄（FCD）／ねずみ鋳鉄（FC）

（図：中速機関シリンダブロックのイメージ（模式図））

- 工程：12
- 加工・生産設備：14
- 検査・測定：7
- 業界 舶用エンジン

機関の骨格となる一体鋳物で、主軸受・カム軸受・シリンダライナの穴と、冷却水路・潤滑油路を持つ。直列6〜9気筒やV形12〜20気筒で全長3〜10m級、重さ数t〜数十tになり、クランク軸を下から吊る「吊り下げ式（アンダースラング）」の主軸受を持つものが多い。

## 12の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 中速機関シリンダブロックの工程と設備

### OP10 模型・中子取りの製作（鋳造）

木型・樹脂型や発泡スチロールの模型と、中子をつくる型（中子取り）を用意する。生産台数が少ないため、金型ではなく木型・樹脂型を使うのが一般的。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：—
- **管理ポイント**：縮み代（鋳物の収縮）、削り代、抜け勾配、模型の寸法と摩耗

### OP20 造型・中子組み（鋳造）

フラン樹脂などの自硬性砂を大型の鋳枠や床のピットに込めて外型をつくり、クランク室・水路・油路の中子を組み込んで型を合わせる。

- **設備**：[自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)、[中子造型機](https://ygms3208.github.io/equipment/core-shooter/)、[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：砂の強度と硬化時間、中子の位置ずれと浮き上がり、ガス抜き、型の乾燥

### OP30 溶解・球状化処理・注湯（鋳造）

誘導炉で溶かした鋳鉄にマグネシウム合金を加えて黒鉛を球状にし、接種してから取鍋で数t〜数十tを一気に注湯する。

- **設備**：[溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)、[溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)
- **検査**：[溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)
- **管理ポイント**：成分（C・Si・Mg・S）、注湯温度、球状化処理から注湯までの時間（効果の消失）、注湯速度

### OP40 型内冷却・型ばらし・押湯除去（鋳造）

肉の厚い大物は固まって冷えるまで型の中で数日置き、型をばらしてから押湯・湯口を切断し、ショットで焼き付いた砂を落とす。

- **設備**：[砂落とし・湯口切断機](https://ygms3208.github.io/equipment/shakeout-degating-machine/)、[ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)
- **検査**：—
- **管理ポイント**：型内の冷却時間（残留応力・割れ）、押湯の切り残し、焼付き砂、中子砂の残り

### OP50 応力除去焼鈍（熱処理）

台車炉で500〜600℃前後に加熱してゆっくり冷やし、鋳造時の残留応力を除いて加工後のひずみを防ぐ（省く機種もある）。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：—
- **管理ポイント**：加熱・冷却速度、保持温度、炉内の温度むら

### OP60 鋳物検査（検査）

付属の試験片で引張強さと伸びを確かめ、超音波の伝わる速さから黒鉛の球状化の度合いを推定し、主軸受部など重要部の欠陥を調べる。船級協会の材料試験の対象になる機関もある。

- **設備**：—
- **検査**：[材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)、[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)、[金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)
- **管理ポイント**：引張強さ・伸び、球状化率、引け巣・ガス欠陥、硬さ

### OP70 荒加工（切削）

上面・底面・側面の基準面、主軸受部、シリンダ穴を荒削りして黒皮と削り代の大半を落とす。荒加工の後に時間を置いたり応力除去をしたりして、ひずみを出し切ってから仕上げることが多い。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：削り代の配分（鋳物の寄り）、クランプによるひずみ、荒加工後のひずみ取り

### OP80 上面・シリンダ穴の加工（切削）

上面と、シリンダライナがはまる上下のはめあい穴、ライナのつば（カラー）が載る座面、シリンダヘッドのスタッド穴を加工する。V形機関では、アングルヘッドや傾けた治具でバンク角に合わせて削る。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：はめあい穴の径と真円度（0.02〜0.05mm級）、座面の平面度と穴との直角度、気筒間のピッチ

### OP90 主軸受穴・カム軸穴の加工（切削）

主軸受キャップを油圧で本締めした状態で、主軸受穴とカム軸受穴を端から端まで一直線に中ぐりする（ラインボーリング）。長い中ぐり棒を途中で支える方法と、テーブルを180°回して両側から加工する方法がある。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)、[油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：主軸受穴の同軸度（全長で数十μm以下）、穴径と真円度、キャップ合わせ面の段差、加工中の温度変化（熱変位）

### OP100 側面・端面と油路の加工（切削）

カム軸側・排気側の側面、前後の端面、燃料噴射ポンプやカバーの取付面を加工し、長い主油路（オイルギャラリ）と主軸受への給油穴を深穴加工する（油路を配管で設ける機種もある）。

- **設備**：[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)、[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)
- **検査**：—
- **管理ポイント**：穴の位置と交差、深穴の曲がり、ねじ穴の加工漏れ

### OP110 水圧試験（検査）

冷却水の通路に水を満たして圧力をかけ、にじみや漏れがないかを確かめる。鋳物の小さな巣で水路と油路がつながると、機関の重大な故障につながる。

- **設備**：—
- **検査**：[水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)
- **管理ポイント**：試験圧力と保持時間、にじみ・漏れ、試験後の水抜きと防錆

### OP120 洗浄・最終検査（検査）

油路・水路に残った切粉と砂を洗い流し、主要寸法を測定して記録する。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：油路の清浄度（切粉・砂）、主要寸法の記録、鋳物番号によるトレーサビリティ

## この部品で使う設備

加工・生産設備

- [横中ぐりフライス盤 ×4](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [門形マシニングセンタ ×2](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [溶解炉](https://ygms3208.github.io/equipment/melting-furnace/)

- [溶湯処理装置](https://ygms3208.github.io/equipment/melt-treatment-equipment/)

- [中子造型機](https://ygms3208.github.io/equipment/core-shooter/)

- [砂落とし・湯口切断機](https://ygms3208.github.io/equipment/shakeout-degating-machine/)

- [ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)

- [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)

- [油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)

検査・測定・試験機

- [三次元測定機 ×2](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)

- [溶湯品質検査](https://ygms3208.github.io/equipment/melt-quality-testing/)

- [レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)

- [材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)

- [水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)

## 中速機関シリンダブロックの加工法と工作機械を詳しく

[鋳造とは](https://ygms3208.github.io/methods/casting/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

---
出典：製造工程図鑑「中速機関シリンダブロックの製造工程」https://ygms3208.github.io/parts/medium-speed-engine-block/（更新 2026-10-19、CC BY-NC 4.0）
