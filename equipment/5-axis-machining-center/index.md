---
title: "5軸マシニングセンタで加工する部品と工程｜9業界の18例｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/5-axis-machining-center/
description: "直線3軸に回転2軸を加え、工具を任意の角度から当てられるマシニングセンタ。翼形状（コンプレッサホイール）や多面の取付面を1回の段取りで加工する。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
マシニング・穴加工

# 5軸マシニングセンタ

直線3軸に回転2軸を加え、工具を任意の角度から当てられるマシニングセンタ。翼形状（コンプレッサホイール）や多面の取付面を1回の段取りで加工する。

- 工程で使用：29
- 部品：27
- 系統：12

（図：5軸マシニングセンタの原理図（模式図））

## 5軸マシニングセンタのしくみと使われ方

X・Y・Zの直線3軸に加えて、テーブルの傾斜・回転や主軸頭の旋回による2つの回転軸を持つ。5軸を同時に動かして曲面をなぞる同時5軸加工と、回転軸で工具の向きを決めてから3軸で削る割出し加工（3＋2軸加工）がある。

この図鑑では、[ターボチャージャー](https://ygms3208.github.io/parts/turbocharger/)のコンプレッサホイールの翼形状を同時5軸加工で削る工程と、[一体鋳造アンダーボディ（ギガキャスト）](https://ygms3208.github.io/parts/gigacast-underbody/)の取付面・穴を5面から加工する工程で使われる。翼はねじれた薄い曲面が隣り合うため、工具の傾きを連続的に変えて翼の間に差し込む必要がある。舶用エンジンや発電設備では、[舶用過給機コンプレッサ羽根車](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/)、[固定ピッチプロペラ](https://ygms3208.github.io/parts/fixed-pitch-propeller/)、[ガスタービン 圧縮機翼（動翼・静翼）](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/)の翼面の同時5軸加工や、[低速機関シリンダカバー](https://ygms3208.github.io/parts/low-speed-engine-cylinder-cover/)の斜め穴を1回の段取りで加工する工程にも使われる。

1回の段取りで多くの面を削れるため、付け替えのたびに生じる位置ずれが減り、面や穴どうしの位置精度を確保しやすい。一方で、工具と治具・工作物の干渉を避ける工具経路をCAM（加工経路を作るソフトウェア）で作り、シミュレーションで確認する必要がある。回転軸の中心位置の誤差は加工精度に直結するため、定期的な校正も欠かせない。

[**5軸マシニングセンタの構造・種類・選び方**工作機械図鑑で、主な部位の名前と仕組みを図解で見る](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

## パワートレイン別の必要量

使用する工程の数に、部品の搭載数量を掛けた目安です。

ガソリン車0

ディーゼル車1 (+1)

ハイブリッド車0

軽自動車0

電気自動車1 (+1)

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[DMG森精機](https://ygms3208.github.io/search/?q=DMG%E6%A3%AE%E7%B2%BE%E6%A9%9F)[Liechti](https://ygms3208.github.io/search/?q=Liechti)[Starrag](https://ygms3208.github.io/search/?q=Starrag)[オークマ](https://ygms3208.github.io/search/?q=%E3%82%AA%E3%83%BC%E3%82%AF%E3%83%9E)[牧野フライス製作所](https://ygms3208.github.io/search/?q=%E7%89%A7%E9%87%8E%E3%83%95%E3%83%A9%E3%82%A4%E3%82%B9%E8%A3%BD%E4%BD%9C%E6%89%80)

## 使われている部品と工程

### ボディ部品1

[**一体鋳造アンダーボディ（ギガキャスト）**OP50機械加工（取付面・穴） 設備取付面・穴の5面加工DMG森精機・オークマ・牧野フライス製作所](https://ygms3208.github.io/parts/gigacast-underbody/#op50)

### エンジン1

[**ターボチャージャー**OP30コンプレッサホイール加工 設備翼形状の同時5軸加工DMG森精機・牧野フライス製作所・Starrag](https://ygms3208.github.io/parts/turbocharger/#op30)

### 舶用2ストローク低速主機3

[**低速機関シリンダライナ**OP50掃気ポートの加工 設備大型5軸機での加工（工場による） |](https://ygms3208.github.io/parts/low-speed-engine-cylinder-liner/#op50)[**低速機関ピストン（クラウン・ピストン棒）**OP50冷却穴の加工 設備割出し・斜め穴あけ |](https://ygms3208.github.io/parts/low-speed-engine-piston/#op50)[**低速機関シリンダカバー**OP60弁穴・スタッド穴の加工 設備大型5軸機で斜め穴を1回の段取りで加工 |](https://ygms3208.github.io/parts/low-speed-engine-cylinder-cover/#op60)

### 舶用4ストローク中速機関2

[**中速機関シリンダブロック**OP10模型・中子取りの製作 設備木型・樹脂ブロックからの模型の削り出し |](https://ygms3208.github.io/parts/medium-speed-engine-block/#op10)[**中速機関シリンダライナ**OP60カラーの冷却穴加工 設備割り出しながらの斜め穴加工 |](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-liner/#op60)

### 大型過給機・燃料噴射・排ガス処理3

[**舶用過給機タービン翼車・ロータ**OP70翼車の機械加工 設備翼先端・前縁の仕上げ |](https://ygms3208.github.io/parts/marine-turbocharger-turbine-rotor/#op70)[**舶用過給機コンプレッサ羽根車**OP50翼の5軸加工 設備翼形状の同時5軸加工（専用CAM）Starrag・DMG森精機・牧野フライス製作所](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/#op50)[**舶用過給機（ケーシング・組立・試験）**OP40ノズルリングの製造 設備削り出し・翼の仕上げ |](https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/#op40)

### 舶用推進系3

[**舶用減速機歯車**OP40歯切り 設備大モジュール歯の総形ミーリング（工場による） |](https://ygms3208.github.io/parts/marine-reduction-gear/#op40)[**固定ピッチプロペラ**OP60翼面の5軸加工 設備翼面加工用の大型5軸機（回転テーブル付き） |](https://ygms3208.github.io/parts/fixed-pitch-propeller/#op60)[**可変ピッチプロペラ（ハブ・翼・油圧機構）**OP50翼の加工 設備翼面と根元フランジの加工 |](https://ygms3208.github.io/parts/controllable-pitch-propeller/#op50)

### ガスタービン・ガスエンジン発電5

[**ガスタービン 圧縮機翼（動翼・静翼）**OP40翼面の切削 設備翼専用の同時5軸機（翼端を心押しで支える）Starrag・Liechti](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/#op40)[**ガスタービン タービン動翼（一方向凝固・単結晶）**OP80根元（ファーツリー）の研削 設備プラットフォーム・シール部の加工 |](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/#op80)[**ガスタービン タービンディスク**OP70結合部・穴の加工 設備タイボルト穴・冷却空気穴 |](https://ygms3208.github.io/parts/gas-turbine-disk/#op70)[**ガスタービン 燃焼器（ライナ・尾筒）**OP70燃料ノズル（バーナ）の加工・組立 設備スワラの羽根の加工 |](https://ygms3208.github.io/parts/gas-turbine-combustor/#op70)[**ガスエンジン 副室・ガス供給弁**OP30噴孔の加工 設備角度付きの小径穴あけ |](https://ygms3208.github.io/parts/gas-engine-prechamber-gas-valve/#op30)

### 治具・金型・成形ロール2

[**高精度治具（加工・検査治具）**OP50仕上げ加工・穴加工 設備斜めの穴・面DMG森精機・Liechti・Starrag・オークマ・牧野フライス製作所](https://ygms3208.github.io/parts/precision-jig/#op50)[**精密プレス金型（順送金型）**OP80形彫放電・成形部の仕上げ 設備成形面の高速仕上げDMG森精機・Liechti・Starrag・オークマ・牧野フライス製作所](https://ygms3208.github.io/parts/precision-press-die/#op80)

### 機体構造・降着装置2

[**主翼リブ（一体削り出し）**OP20荒加工（表側） 設備中型部品の5軸荒加工DMG森精機・Liechti・Starrag・オークマ・牧野フライス製作所](https://ygms3208.github.io/parts/wing-rib/#op20)[**主翼リブ（一体削り出し）**OP40仕上げ加工（薄肉・ポケット） 設備薄肉の側面・ポケットの仕上げDMG森精機・Liechti・Starrag・オークマ・牧野フライス製作所](https://ygms3208.github.io/parts/wing-rib/#op40)

### 航空エンジン部品4

[**ブリスク（一体翼車）**OP30翼間の荒加工 設備同時5軸の荒加工・高圧クーラントDMG森精機・Liechti・Starrag・オークマ・牧野フライス製作所](https://ygms3208.github.io/parts/blisk/#op30)[**ブリスク（一体翼車）**OP40翼の仕上げ 設備フランク加工・ボールエンドミルの点加工DMG森精機・Liechti・Starrag・オークマ・牧野フライス製作所](https://ygms3208.github.io/parts/blisk/#op40)[**エンジンケース（燃焼器・タービンケース）**OP40ボス・穴の5軸加工 設備ボス・計測口の加工DMG森精機・Liechti・Starrag・オークマ・牧野フライス製作所](https://ygms3208.github.io/parts/engine-case/#op40)[**エンジンシャフト（低圧タービン軸）**OP40スプライン・フランジの加工 設備フランジの穴・取付け面DMG森精機・Liechti・Starrag・オークマ・牧野フライス製作所](https://ygms3208.github.io/parts/engine-shaft/#op40)

### インプラント2

[**人工股関節ステム**OP205軸加工 設備ステムの曲面・ネックDMG森精機・Liechti・Starrag・オークマ・牧野フライス製作所](https://ygms3208.github.io/parts/hip-stem/#op20)[**人工膝関節（大腿骨コンポーネント）**OP30内側の5軸加工 設備内側の平面・突起DMG森精機・Liechti・Starrag・オークマ・牧野フライス製作所](https://ygms3208.github.io/parts/knee-femoral/#op30)

### 半導体製造装置の部品1

[**真空チャンバ（半導体製造装置）**OP30仕上げ加工 設備ポート・内面の仕上げDMG森精機・Liechti・Starrag・オークマ・牧野フライス製作所](https://ygms3208.github.io/parts/vacuum-chamber/#op30)

---
出典：製造工程図鑑「5軸マシニングセンタ」https://ygms3208.github.io/equipment/5-axis-machining-center/（更新 2026-12-01、CC BY-NC 4.0）
