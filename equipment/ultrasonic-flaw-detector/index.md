---
title: "超音波探傷装置とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/
description: "超音波の反射から内部の欠陥や接合状態を調べる。スポット溶接のナゲット、鋳鉄の球状化率、パワーモジュールの剥離に使う。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
非破壊・材質検査

# 超音波探傷装置

超音波の反射から内部の欠陥や接合状態を調べる。スポット溶接のナゲット、鋳鉄の球状化率、パワーモジュールの剥離に使う。

- 工程で使用：56
- 部品：48
- 系統：20

（図：超音波探傷装置の原理図（模式図））

## 超音波探傷装置のしくみと使われ方

探触子（プローブ）から高い周波数（一般に数MHz以上）の超音波を材料に送り込み、欠陥や境界面で反射して戻る波の時間と強さから、内部の欠陥や接合状態を調べる装置である。探触子と材料の間には水などの接触媒質を入れて音を伝える。小さな振動子を多数並べ、音の向きを電子的に変えるアレイ探触子を使うと、内部を画像化できる。

図鑑では、[車体溶接工場（ボデー）](https://ygms3208.github.io/parts/body-shop/)のサブアッセンブリで、スポット溶接のナゲット径をマトリクスアレイで3D画像化して確認する。[デフケース](https://ygms3208.github.io/parts/differential-case/)と[ステアリングナックル](https://ygms3208.github.io/parts/steering-knuckle/)では、鋳鉄中の音速から黒鉛の球状化率を判定する。[パワーモジュール（SiC・IGBT）](https://ygms3208.github.io/parts/power-module/)では超音波映像装置（SAT）で接合層の剥離を、[バッテリケース（電池パック筐体）](https://ygms3208.github.io/parts/battery-case/)では接合部のトンネル欠陥を調べる。舶用エンジンや発電設備では、[舶用クランク軸（組立式）](https://ygms3208.github.io/parts/marine-crankshaft-semi-built/)、[プロペラ軸・中間軸](https://ygms3208.github.io/parts/propeller-shaft-intermediate-shaft/)、[ガスタービン タービンディスク](https://ygms3208.github.io/parts/gas-turbine-disk/)など大型鍛造品の内部探傷、[主機台板（溶接構造）](https://ygms3208.github.io/parts/low-speed-engine-bedplate/)の溶接部、[船尾管軸受・シール](https://ygms3208.github.io/parts/stern-tube-bearing-seal/)のホワイトメタルのはく離検査にも使われる。

放射線を使わず、金属の内部深くまで調べられる。一方、粗い組織や複雑な形状では判定が難しく、探触子の当て方で結果が変わるため、自動化や画像化で判定のばらつきを抑える。スポット溶接の確認は、たがねを打ち込んで剥がす検査で行われてきたが、非破壊化により部品を壊さずに検査頻度を上げられる。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[エビデント](https://ygms3208.github.io/search/?q=%E3%82%A8%E3%83%93%E3%83%87%E3%83%B3%E3%83%88)[東芝検査ソリューションズ](https://ygms3208.github.io/search/?q=%E6%9D%B1%E8%8A%9D%E6%A4%9C%E6%9F%BB%E3%82%BD%E3%83%AA%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%82%BA)[東芝検査ソリューションズ（Matrixeye）](https://ygms3208.github.io/search/?q=%E6%9D%B1%E8%8A%9D%E6%A4%9C%E6%9F%BB%E3%82%BD%E3%83%AA%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%82%BA%EF%BC%88Matrixeye%EF%BC%89)[日立パワーソリューションズ](https://ygms3208.github.io/search/?q=%E6%97%A5%E7%AB%8B%E3%83%91%E3%83%AF%E3%83%BC%E3%82%BD%E3%83%AA%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%82%BA)

## 使われている部品と工程

### 完成車工場2

[**車体溶接工場（ボデー）**OP10サブアッセンブリ 検査スポット溶接ナゲット径の非破壊確認（マトリクスアレイで3D画像化）東芝検査ソリューションズ（Matrixeye）・エビデント](https://ygms3208.github.io/parts/body-shop/#op10)[**車体溶接工場（ボデー）**OP40増打ち（リスポット） 検査ナゲットの非破壊抜取検査東芝検査ソリューションズ・エビデント](https://ygms3208.github.io/parts/body-shop/#op40)

### 駆動系1

[**デフケース**OP40材質検査 検査音速測定による球状化率判定 |](https://ygms3208.github.io/parts/differential-case/#op40)

### シャシー1

[**ステアリングナックル**OP30材質・欠陥検査 検査音速法による球状化率 |](https://ygms3208.github.io/parts/steering-knuckle/#op30)

### 電動化ユニット2

[**パワーモジュール（SiC・IGBT）**OP20ダイボンド 検査超音波映像装置（SAT）で剥離・ボイド日立パワーソリューションズ](https://ygms3208.github.io/parts/power-module/#op20)[**バッテリケース（電池パック筐体）**OP30底板・フレームの摩擦攪拌接合 検査接合部の内部欠陥（トンネル欠陥） |](https://ygms3208.github.io/parts/battery-case/#op30)

### 舶用2ストローク低速主機9

[**主機台板（溶接構造）**OP20軸受台の鋳造・荒加工 検査鋳鋼の内部欠陥（特に溶接部の近く）エビデント](https://ygms3208.github.io/parts/low-speed-engine-bedplate/#op20)[**主機台板（溶接構造）**OP40溶接部の非破壊検査 検査突合せ溶接部の内部欠陥（フェーズドアレイも使う）エビデント](https://ygms3208.github.io/parts/low-speed-engine-bedplate/#op40)[**架構（フレームボックス）**OP40溶接部の検査 検査突合せ溶接部の内部欠陥エビデント](https://ygms3208.github.io/parts/low-speed-engine-frame-box/#op40)[**シリンダフレーム（掃気室一体）**OP40焼鈍・鋳物検査 検査肉厚・内部欠陥エビデント](https://ygms3208.github.io/parts/low-speed-engine-cylinder-frame/#op40)[**舶用クランク軸（組立式）**OP40超音波探傷 検査鍛鋼品の全体探傷エビデント](https://ygms3208.github.io/parts/marine-crankshaft-semi-built/#op40)[**低速機関ピストン（クラウン・ピストン棒）**OP30超音波探傷 検査鍛鋼品の内部欠陥エビデント](https://ygms3208.github.io/parts/low-speed-engine-piston/#op30)[**クロスヘッド（ピン・シュー）**OP10ピンの鍛造・熱処理 検査内部欠陥エビデント](https://ygms3208.github.io/parts/low-speed-engine-crosshead/#op10)[**クロスヘッド（ピン・シュー）**OP80ホワイトメタルの鋳込み 検査母材とホワイトメタルの接着（はく離）検査エビデント](https://ygms3208.github.io/parts/low-speed-engine-crosshead/#op80)[**低速機関シリンダカバー**OP30超音波探傷 検査鍛鋼品の全体探傷エビデント](https://ygms3208.github.io/parts/low-speed-engine-cylinder-cover/#op30)

### 舶用4ストローク中速機関5

[**中速機関シリンダブロック**OP60鋳物検査 検査音速測定による球状化率の推定、内部欠陥エビデント](https://ygms3208.github.io/parts/medium-speed-engine-block/#op60)[**中速機関クランク軸（一体鍛造）**OP60材料試験・超音波探傷 検査全体の体積探傷エビデント](https://ygms3208.github.io/parts/medium-speed-engine-crankshaft/#op60)[**中速機関コンロッド（斜め割り・マリン形）**OP20調質・材料検査 検査内部欠陥エビデント](https://ygms3208.github.io/parts/medium-speed-engine-connecting-rod/#op20)[**中速機関ピストン（組立式）**OP20調質・探傷 検査内部欠陥エビデント](https://ygms3208.github.io/parts/medium-speed-engine-piston/#op20)[**中速機関主軸受メタル**OP20軸受合金の接合 検査合金と裏金の接合状態 |](https://ygms3208.github.io/parts/medium-speed-engine-main-bearing/#op20)

### 大型過給機・燃料噴射・排ガス処理2

[**舶用過給機タービン翼車・ロータ**OP80軸との接合 検査接合部の欠陥エビデント](https://ygms3208.github.io/parts/marine-turbocharger-turbine-rotor/#op80)[**舶用過給機コンプレッサ羽根車**OP30超音波探傷 検査水浸法による全体の探傷エビデント](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/#op30)

### 舶用推進系5

[**舶用減速機歯車**OP20予備熱処理・探傷 検査鍛鋼品の内部欠陥エビデント](https://ygms3208.github.io/parts/marine-reduction-gear/#op20)[**舶用減速機（ケース・組立試験）**OP50軸受の製作 検査ホワイトメタルの接着状態エビデント](https://ygms3208.github.io/parts/marine-gearbox-assembly/#op50)[**可変ピッチプロペラ（ハブ・翼・油圧機構）**OP20熱処理・鋳物検査 検査ハブ・翼根元の内部欠陥エビデント](https://ygms3208.github.io/parts/controllable-pitch-propeller/#op20)[**プロペラ軸・中間軸**OP30超音波探傷 検査長尺軸の全長探傷エビデント](https://ygms3208.github.io/parts/propeller-shaft-intermediate-shaft/#op30)[**船尾管軸受・シール**OP30接着検査 検査ホワイトメタルのはく離検査エビデント](https://ygms3208.github.io/parts/stern-tube-bearing-seal/#op30)

### データセンター向け発電機セット1

[**発電機セット共通台床（ベースフレーム）**OP40溶接部検査 検査突合せ継手の内部欠陥エビデント](https://ygms3208.github.io/parts/genset-base-frame/#op40)

### 同期発電機2

[**同期発電機 固定子フレーム**OP50ブラスト・溶接部の検査 検査突合せ溶接の内部欠陥 |](https://ygms3208.github.io/parts/generator-stator-frame/#op50)[**同期発電機 回転子軸**OP30荒旋削・超音波探傷 検査垂直・斜角探傷 |](https://ygms3208.github.io/parts/generator-rotor-shaft/#op30)

### データセンター向け電気・制御系1

[**データセンター用気中遮断器（ACB）**OP20導体・接点の製作 検査ろう付け部のはく離・接合率 |](https://ygms3208.github.io/parts/air-circuit-breaker/#op20)

### ガスタービン・ガスエンジン発電4

[**ガスタービン タービン動翼（一方向凝固・単結晶）**OP60結晶・内部の検査 検査中空翼の肉厚測定 |](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/#op60)[**ガスタービン タービンディスク**OP20ビレット鍛造 検査ビレット全体の探傷 |](https://ygms3208.github.io/parts/gas-turbine-disk/#op20)[**ガスタービン タービンディスク**OP50探傷用の荒削り・超音波探傷 検査水浸の自動探傷（多チャンネル） |](https://ygms3208.github.io/parts/gas-turbine-disk/#op50)[**ガスタービン ケーシング**OP20熱処理・探傷 検査内部の鋳巣 |](https://ygms3208.github.io/parts/gas-turbine-casing/#op20)

### 歯車2

[**大型歯車（一品生産）**OP10鍛造（リング圧延・自由鍛造） 検査内部欠陥の探傷エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/gear-large-one-off/#op10)[**大型歯車（一品生産）**OP20荒旋削 検査荒削り後の詳細な探傷エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/gear-large-one-off/#op20)

### 機体構造・降着装置3

[**主翼リブ（一体削り出し）**OP10厚板の受入・切断 検査厚板の内部欠陥の超音波探傷エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/wing-rib/#op10)[**ランディングギア（主脚）**OP10型鍛造 検査鍛造品の内部欠陥エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/landing-gear/#op10)[**ランディングギア（主脚）**OP70非破壊検査 検査内部の割れエビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/landing-gear/#op70)

### 航空エンジン部品4

[**ブリスク（一体翼車）**OP10鍛造・熱処理 検査内部欠陥（全数）エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/blisk/#op10)[**エンジンケース（燃焼器・タービンケース）**OP10リングローリング・熱処理 検査リングの内部欠陥エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/engine-case/#op10)[**エンジンシャフト（低圧タービン軸）**OP10型鍛造・熱処理 検査内部欠陥（全数）エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/engine-shaft/#op10)[**エンジンシャフト（低圧タービン軸）**OP20深穴加工 検査肉厚の分布（超音波）エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/engine-shaft/#op20)

### 油圧・旋回・走行3

[**油圧シリンダ**OP50ボトム・ヘッドの溶接と加工 検査溶接部の内部欠陥エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/hydraulic-cylinder/#op50)[**旋回ベアリング（旋回輪）**OP10リングローリング 検査内部欠陥エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/slewing-bearing/#op10)[**油圧ポンプ（斜板式ピストンポンプ）**OP10鋳造・鍛造 検査内部の巣エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/hydraulic-pump-block/#op10)

### 作業機・足回り1

[**ブーム（油圧ショベル）**OP20組立溶接・本溶接 検査溶け込みの超音波探傷エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/excavator-boom/#op20)

### 台車・輪軸6

[**鉄道車輪（一体圧延車輪）**OP50非破壊検査 検査リム・板部の内部（全数）エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/railway-wheel/#op50)[**鉄道車軸・輪軸**OP10鍛造 検査鍛造品の内部欠陥エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/railway-axle/#op10)[**鉄道車軸・輪軸**OP60非破壊検査 検査全長の探傷（全数）エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/railway-axle/#op60)[**台車枠**OP30溶接 検査突合せ溶接部の内部エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/bogie-frame/#op30)[**駆動歯車装置（大歯車・小歯車）**OP10鍛造・焼ならし 検査内部欠陥エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/railway-drive-gear/#op10)[**ブレーキディスク（鉄道車両）**OP10鋳造・鍛造 検査内部欠陥エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/railway-brake-disc/#op10)

### インプラント1

[**人工股関節ステム**OP10鍛造 検査内部欠陥エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/hip-stem/#op10)

### 半導体製造装置の部品1

[**真空チャンバ（半導体製造装置）**OP10材料の受入 検査内部欠陥エビデント・東芝検査ソリューションズ・東芝検査ソリューションズ（Matrixeye）・日立パワーソリューションズ](https://ygms3208.github.io/parts/vacuum-chamber/#op10)

---
出典：製造工程図鑑「超音波探傷装置」https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/（更新 2026-12-01、CC BY-NC 4.0）
