---
title: "三次元測定機とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/coordinate-measuring-machine/
description: "プローブを3次元に動かして部品の寸法・位置・形状を測る測定機（CMM）。量産の抜取検査と新規立上げの全寸法測定の基本。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
寸法・形状測定

# 三次元測定機

プローブを3次元に動かして部品の寸法・位置・形状を測る測定機（CMM）。量産の抜取検査と新規立上げの全寸法測定の基本。

- 工程で使用：74
- 部品：61
- 系統：22

（図：三次元測定機の原理図（模式図））

## 三次元測定機のしくみと使われ方

石定盤の上で門形フレームなどがX・Y・Zの3軸に動き、先端のプローブを部品に当てて表面の点の座標を読み取る測定機で、CMMとも呼ぶ。測った点の座標から、穴の位置や径、平面度、同軸度などを計算で求める。プローブには、触れた瞬間に信号を出すタッチトリガ式、なぞって連続的に点を取るスキャニング式、非接触式がある。

図鑑では、[シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)や[トランスミッションケース](https://ygms3208.github.io/parts/transmission-case/)の全寸法測定、[モータ・e-Axleハウジング](https://ygms3208.github.io/parts/e-axle-housing/)の同軸度、[ステアリングナックル](https://ygms3208.github.io/parts/steering-knuckle/)の穴位置、[サスペンションメンバ（サブフレーム）](https://ygms3208.github.io/parts/subframe/)の取付点、[バッテリケース（電池パック筐体）](https://ygms3208.github.io/parts/battery-case/)のシール面の平面度を測る。[プレス工場](https://ygms3208.github.io/parts/press-shop/)のパネル検査では検査治具と組み合わせ、[車体溶接工場（ボデー）](https://ygms3208.github.io/parts/body-shop/)では大型機で車体全体を測る。舶用エンジンや発電設備では、大型機で[中速機関シリンダブロック](https://ygms3208.github.io/parts/medium-speed-engine-block/)の軸受穴の同軸度や[舶用減速機（ケース・組立試験）](https://ygms3208.github.io/parts/marine-gearbox-assembly/)の軸間距離・平行度を測り、[舶用過給機コンプレッサ羽根車](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/)や[ガスタービン 圧縮機翼（動翼・静翼）](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/)では翼面の形状を測る。

1個の測定に時間がかかるため、量産では抜取検査と、新規立上げ時の全寸法測定が主な役割である。結果は加工機の補正や、ばらつきが規格に対して十分小さいかを示す工程能力の確認に使う。温度の影響を避けるため恒温室に置くことが多い。全数測定が必要な径はライン内の自動計測機、真円度や粗さは専用の測定機と使い分ける。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[Hexagon](https://ygms3208.github.io/search/?q=Hexagon)[Zeiss](https://ygms3208.github.io/search/?q=Zeiss)[ミツトヨ](https://ygms3208.github.io/search/?q=%E3%83%9F%E3%83%84%E3%83%88%E3%83%A8)[東京精密](https://ygms3208.github.io/search/?q=%E6%9D%B1%E4%BA%AC%E7%B2%BE%E5%AF%86)

## 使われている部品と工程

### 完成車工場3

[**プレス工場**OP60パネル検査 検査検査治具（チェッキングフィクスチャ）＋CMMで基準穴・フランジ位置を測定ミツトヨ・Zeiss・Hexagon](https://ygms3208.github.io/parts/press-shop/#op60)[**プレス工場**OP80金型保全・トライ 検査金型形状の測定ミツトヨ・Zeiss](https://ygms3208.github.io/parts/press-shop/#op80)[**車体溶接工場（ボデー）**OP60メタルフィニッシュ・車体精度検査 検査大型CMMで車体全体を抜取測定Zeiss・Hexagon・ミツトヨ](https://ygms3208.github.io/parts/body-shop/#op60)

### ボディ部品1

[**超ハイテン骨格部品（冷間プレス）**OP40寸法検査 検査検査治具＋CMMミツトヨ・Zeiss](https://ygms3208.github.io/parts/cold-stamped-uhss-parts/#op40)

### エンジン4

[**シリンダーブロック**OP90仕上げ加工（デッキ面・ボア・ねじ） 検査工程内抜取測定ミツトヨ・Zeiss・東京精密](https://ygms3208.github.io/parts/cylinder-block/#op90)[**シリンダーブロック**OP140最終検査 検査抜取全寸法測定ミツトヨ・Zeiss・東京精密](https://ygms3208.github.io/parts/cylinder-block/#op140)[**シリンダーヘッド**OP100洗浄・リーク検査 検査抜取全寸法ミツトヨ・Zeiss](https://ygms3208.github.io/parts/cylinder-head/#op100)[**ターボチャージャー**OP30コンプレッサホイール加工 検査翼形状Zeiss・ミツトヨ](https://ygms3208.github.io/parts/turbocharger/#op30)

### 駆動系4

[**トランスミッションケース**OP40機械加工 検査工程内抜取ミツトヨ・Zeiss](https://ygms3208.github.io/parts/transmission-case/#op40)[**トランスミッションケース**OP70リークテスト・最終検査 検査全寸法抜取ミツトヨ・Zeiss](https://ygms3208.github.io/parts/transmission-case/#op70)[**デフケース**OP60穴・内球面加工 検査内球面形状ミツトヨ・Zeiss](https://ygms3208.github.io/parts/differential-case/#op60)[**ドライブシャフト（等速ジョイント）**OP40ボール溝仕上げ 検査溝形状・ピッチミツトヨ・Zeiss](https://ygms3208.github.io/parts/driveshaft-cv-joint/#op40)

### シャシー5

[**ロアアーム（鋼板プレス）**OP50寸法・強度検査 検査取付点の位置ミツトヨ・Zeiss](https://ygms3208.github.io/parts/stamped-lower-control-arm/#op50)[**ステアリングナックル**OP40機械加工 検査穴位置・取付面ミツトヨ・Zeiss](https://ygms3208.github.io/parts/steering-knuckle/#op40)[**アルミ鍛造アーム**OP60探傷・検査 検査寸法ミツトヨ](https://ygms3208.github.io/parts/forged-aluminum-control-arm/#op60)[**サスペンションメンバ（サブフレーム）**OP50精度検査 検査取付点の位置ミツトヨ・Zeiss・Hexagon](https://ygms3208.github.io/parts/subframe/#op50)[**ABS・ESC油圧ユニット**OP20多面穴加工 検査穴位置・径ミツトヨ・Zeiss](https://ygms3208.github.io/parts/abs-esc-hydraulic-unit/#op20)

### 電動化ユニット3

[**モータ・e-Axleハウジング**OP30機械加工 検査同軸度ミツトヨ・Zeiss](https://ygms3208.github.io/parts/e-axle-housing/#op30)[**バッテリケース（電池パック筐体）**OP60取付面・シール面の仕上げ加工 検査取付穴位置・シール面の平面度ミツトヨ・Zeiss](https://ygms3208.github.io/parts/battery-case/#op60)[**動力分割機構（遊星歯車）**OP70キャリア加工・組立 検査ピニオン軸穴の位置ミツトヨ](https://ygms3208.github.io/parts/power-split-device/#op70)

### 熱マネジメント1

[**電動コンプレッサ（スクロール）**OP20スクロール渦巻き加工 検査渦巻き形状ミツトヨ・Zeiss](https://ygms3208.github.io/parts/electric-compressor/#op20)

### 舶用2ストローク低速主機2

[**低速機関シリンダライナ**OP100水圧試験・最終検査 検査大型CMMでの内外径・ポート位置の測定（工場による）ミツトヨ・Zeiss](https://ygms3208.github.io/parts/low-speed-engine-cylinder-liner/#op100)[**低速機関シリンダカバー**OP80探傷・最終検査 検査穴位置・合わせ面の測定ミツトヨ・Zeiss](https://ygms3208.github.io/parts/low-speed-engine-cylinder-cover/#op80)

### 舶用4ストローク中速機関7

[**中速機関シリンダブロック**OP90主軸受穴・カム軸穴の加工 検査大型門形CMMで軸受穴の同軸度・径を測定Zeiss・ミツトヨ](https://ygms3208.github.io/parts/medium-speed-engine-block/#op90)[**中速機関シリンダブロック**OP120洗浄・最終検査 検査恒温室の大型門形CMMZeiss・ミツトヨ](https://ygms3208.github.io/parts/medium-speed-engine-block/#op120)[**中速機関シリンダヘッド**OP60弁座・弁ガイド穴・燃料弁穴の加工 検査弁座穴・ガイド穴の同軸度Zeiss・ミツトヨ](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-head/#op60)[**中速機関コンロッド（斜め割り・マリン形）**OP70大端・小端穴の仕上げ 検査穴径・中心距離・平行度・ねじれZeiss・ミツトヨ](https://ygms3208.github.io/parts/medium-speed-engine-connecting-rod/#op70)[**中速機関ピストン（組立式）**OP90検査・重量合わせ 検査外周プロファイル・溝寸法Zeiss・ミツトヨ](https://ygms3208.github.io/parts/medium-speed-engine-piston/#op90)[**中速機関シリンダライナ**OP110最終検査 検査外周のはめあい部・座面Zeiss・ミツトヨ](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-liner/#op110)[**中速機関カム軸**OP90探傷・最終検査 検査カム位相・フランジ穴位置Zeiss・ミツトヨ](https://ygms3208.github.io/parts/medium-speed-engine-camshaft/#op90)

### 大型過給機・燃料噴射・排ガス処理4

[**舶用過給機タービン翼車・ロータ**OP90軸流タービンの翼溝加工・翼植込み 検査翼溝・翼根元の形状Zeiss・ミツトヨ](https://ygms3208.github.io/parts/marine-turbocharger-turbine-rotor/#op90)[**舶用過給機コンプレッサ羽根車**OP70翼形状の測定 検査翼面のスキャニング測定Zeiss・ミツトヨ](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/#op70)[**舶用過給機（ケーシング・組立・試験）**OP30軸受ケーシングの加工 検査軸受穴の径と同軸度Zeiss・ミツトヨ](https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/#op30)[**舶用過給機（ケーシング・組立・試験）**OP40ノズルリングの製造 検査のど面積・翼角度Zeiss・ミツトヨ](https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/#op40)

### 舶用推進系3

[**舶用減速機（ケース・組立試験）**OP40軸受穴の中ぐり 検査大型CMMでの軸間距離・平行度ミツトヨ・Zeiss](https://ygms3208.github.io/parts/marine-gearbox-assembly/#op40)[**可変ピッチプロペラ（ハブ・翼・油圧機構）**OP40翼取付け座の加工 検査翼座の角度・位置ミツトヨ・Zeiss](https://ygms3208.github.io/parts/controllable-pitch-propeller/#op40)[**プロペラ軸・中間軸**OP70テーパ部の測定・当たり確認 検査テーパ角度・径の測定（可搬式の多関節形などを使い、テーパゲージと併用） |](https://ygms3208.github.io/parts/propeller-shaft-intermediate-shaft/#op70)

### 同期発電機3

[**同期発電機 固定子フレーム**OP80寸法検査 検査大型の門形三次元測定機ミツトヨ・Zeiss](https://ygms3208.github.io/parts/generator-stator-frame/#op80)[**同期発電機 固定子鉄心**OP70寸法・スロットの検査 検査内径・真円度・スロット位置ミツトヨ・Zeiss](https://ygms3208.github.io/parts/generator-stator-core/#op70)[**同期発電機 回転子軸**OP70最終検査 検査大型、径・同軸度 |](https://ygms3208.github.io/parts/generator-rotor-shaft/#op70)

### ガスタービン・ガスエンジン発電5

[**ガスタービン 圧縮機翼（動翼・静翼）**OP90寸法・探傷検査と重量測定 検査翼断面の形状測定（翼専用の評価ソフト）ミツトヨ・Zeiss](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/#op90)[**ガスタービン タービン動翼（一方向凝固・単結晶）**OP130最終検査 検査翼形・根元の寸法ミツトヨ・Zeiss](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/#op130)[**ガスタービン タービンディスク**OP100最終検査 検査溝形状・寸法ミツトヨ・Zeiss](https://ygms3208.github.io/parts/gas-turbine-disk/#op100)[**ガスタービン 燃焼器（ライナ・尾筒）**OP80流量試験・最終検査 検査取合い寸法 |](https://ygms3208.github.io/parts/gas-turbine-combustor/#op80)[**ガスタービン ケーシング**OP70寸法検査 検査大型の三次元測定機 |](https://ygms3208.github.io/parts/gas-turbine-casing/#op70)

### 歯車1

[**大型歯車（一品生産）**OP100歯当たり確認・最終検査 検査軸穴・取付け面の位置Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/gear-large-one-off/#op100)

### 治具・金型・成形ロール4

[**高精度治具（加工・検査治具）**OP60ジグ研削（位置決め穴） 検査穴位置・径の測定Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/precision-jig/#op60)[**高精度治具（加工・検査治具）**OP90精度測定・検査成績書 検査全基準の位置測定Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/precision-jig/#op90)[**精密プレス金型（順送金型）**OP70ジグ研削（ガイド穴・ダイ穴） 検査穴位置Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/precision-press-die/#op70)[**精密プレス金型（順送金型）**OP90組立・トライ（試し打ち） 検査製品寸法Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/precision-press-die/#op90)

### 機体構造・降着装置4

[**主翼リブ（一体削り出し）**OP30応力の解放・反転 検査そりの測定Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/wing-rib/#op30)[**主翼リブ（一体削り出し）**OP40仕上げ加工（薄肉・ポケット） 検査壁厚・ポケットの位置Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/wing-rib/#op40)[**主翼リブ（一体削り出し）**OP60寸法検査（初品・抜取り） 検査全寸法の測定（初品検査）Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/wing-rib/#op60)[**ランディングギア（主脚）**OP40仕上げ加工・研削 検査穴位置・寸法Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/landing-gear/#op40)

### 航空エンジン部品5

[**ブリスク（一体翼車）**OP20ディスクの旋削 検査基準面の寸法Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/blisk/#op20)[**ブリスク（一体翼車）**OP40翼の仕上げ 検査翼形の測定（断面ごと）Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/blisk/#op40)[**エンジンケース（燃焼器・タービンケース）**OP30応力除去・仕上げ旋削 検査真円度・壁厚・いんろう径Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/engine-case/#op30)[**エンジンケース（燃焼器・タービンケース）**OP40ボス・穴の5軸加工 検査穴位置・同軸度Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/engine-case/#op40)[**エンジンケース（燃焼器・タービンケース）**OP60非破壊検査・寸法検査 検査全寸法の測定Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/engine-case/#op60)

### 油圧・旋回・走行4

[**旋回ベアリング（旋回輪）**OP30旋削 検査径・平面度Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/slewing-bearing/#op30)[**旋回ベアリング（旋回輪）**OP60軌道の仕上げ・穴あけ 検査軌道の形・穴位置Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/slewing-bearing/#op60)[**走行減速機（遊星歯車式）**OP20ハウジング・キャリアの加工 検査穴位置・同軸度Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/final-drive/#op20)[**油圧ポンプ（斜板式ピストンポンプ）**OP20ブロックの旋削・穴あけ 検査穴の位置・平行Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/hydraulic-pump-block/#op20)

### 台車・輪軸4

[**鉄道車輪（一体圧延車輪）**OP40機械加工 検査ボス穴・踏面の形Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/railway-wheel/#op40)[**台車枠**OP50機械加工 検査穴位置Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/bogie-frame/#op50)[**軸箱（軸受箱）**OP30軸受穴の中ぐり 検査穴径・真円度・座面との位置Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/axle-box/#op30)[**ブレーキディスク（鉄道車両）**OP50検査 検査寸法Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/railway-brake-disc/#op50)

### インプラント3

[**人工股関節ステム**OP70最終検査 検査寸法Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/hip-stem/#op70)[**歯科インプラント**OP50最終検査 検査接続部の寸法Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/dental-implant/#op50)[**人工膝関節（大腿骨コンポーネント）**OP30内側の5軸加工 検査内側の寸法Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/knee-femoral/#op30)

### 産業用ロボットの部品2

[**精密減速機（RV形）**OP10ケースの加工 検査ピン溝の位置・径Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/rv-reducer/#op10)[**ロボットアーム（鋳物）**OP30多面加工 検査穴位置・同軸度Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/robot-arm/#op30)

### 半導体製造装置の部品2

[**真空チャンバ（半導体製造装置）**OP30仕上げ加工 検査ポート位置・平面度Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/vacuum-chamber/#op30)[**静電チャック**OP20平面の研削 検査厚さ・平行Hexagon・Zeiss・ミツトヨ・東京精密](https://ygms3208.github.io/parts/electrostatic-chuck/#op20)

---
出典：製造工程図鑑「三次元測定機」https://ygms3208.github.io/equipment/coordinate-measuring-machine/（更新 2026-12-01、CC BY-NC 4.0）
