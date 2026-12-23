---
title: "NC旋盤で加工する部品と工程｜9業界の44例｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/cnc-lathe/
description: "工作物を回転させ、刃物（バイト）で外径・内径・端面・溝・ねじを削る基本の加工機。自動車部品では2主軸対向形やガントリーローダ付きで自動化したセルが主流。焼入れ後の鋼を削るハードターニングにも使われる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
旋削・複合

# NC旋盤

工作物を回転させ、刃物（バイト）で外径・内径・端面・溝・ねじを削る基本の加工機。自動車部品では2主軸対向形やガントリーローダ付きで自動化したセルが主流。焼入れ後の鋼を削るハードターニングにも使われる。

- 工程で使用：59
- 部品：46
- 系統：22

（図：NC旋盤の原理図（模式図））

## NC旋盤のしくみと使われ方

チャックでつかんだ工作物を主軸で回転させ、刃物台のバイトを径方向（X軸）と軸方向（Z軸）にサーボモータで送って削る。工具の経路や回転数はNC装置（数値制御装置）のプログラムで決まるため、テーパや円弧も同じ精度で繰り返し削れる。主な構成要素は主軸台、チャック、複数の工具を割り出すタレット刃物台、長い軸を支える心押し台、ベッドである。

この図鑑では、[クランクシャフト](https://ygms3208.github.io/parts/crankshaft/)の端面・フランジ、[ピストン](https://ygms3208.github.io/parts/piston/)の粗加工とリング溝、[変速機ギヤ](https://ygms3208.github.io/parts/transmission-gear/)のブランク（歯を切る前の素形材）、[変速機シャフト](https://ygms3208.github.io/parts/transmission-shaft/)、[CVTプーリ](https://ygms3208.github.io/parts/cvt-pulley/)、[ハブベアリング（第3世代）](https://ygms3208.github.io/parts/hub-bearing/)、[ブレーキディスクロータ](https://ygms3208.github.io/parts/brake-rotor/)などを削る。[モータシャフト（中空）・レゾルバ](https://ygms3208.github.io/parts/motor-shaft-resolver/)や[e-Axle減速機ギヤ](https://ygms3208.github.io/parts/e-axle-reduction-gear/)の旋削にも使われる。舶用エンジンや発電設備では、[中速機関ピストン（組立式）](https://ygms3208.github.io/parts/medium-speed-engine-piston/)のリング溝とスカートの樽形・だ円プロファイル、[中速機関燃料噴射ポンプ（プランジャ・バレル）](https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/)や[中速機関燃料弁（ノズル・電子制御噴射弁）](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/)の旋削、[データセンター用真空遮断器（VCB）](https://ygms3208.github.io/parts/vacuum-circuit-breaker/)の電極の精密旋削にも使われる。

量産では2主軸機で表裏の加工を1台にまとめ、ガントリーローダ（機械上部を走る搬送装置）で無人運転する。焼入れで硬くなった鋼をCBN（立方晶窒化ホウ素）工具で削るハードターニングは、研削工程の一部を置き換える手段になる。エンジン部品の加工が減っても、モータ軸や減速機ギヤで旋削の需要は残る。

[**NC旋盤の構造・種類・選び方**工作機械図鑑で、主な部位の名前と仕組みを図解で見る](https://ygms3208.github.io/machine-tools/cnc-lathe/)

## パワートレイン別の必要量

使用する工程の数に、部品の搭載数量を掛けた目安です。

ガソリン車67

ディーゼル車73 (+6)

ハイブリッド車65 (−2)

軽自動車52 (−15)

電気自動車31 (−36)

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[DMG森精機](https://ygms3208.github.io/search/?q=DMG%E6%A3%AE%E7%B2%BE%E6%A9%9F)[オークマ](https://ygms3208.github.io/search/?q=%E3%82%AA%E3%83%BC%E3%82%AF%E3%83%9E)[村田機械](https://ygms3208.github.io/search/?q=%E6%9D%91%E7%94%B0%E6%A9%9F%E6%A2%B0)[中村留精密工業](https://ygms3208.github.io/search/?q=%E4%B8%AD%E6%9D%91%E7%95%99%E7%B2%BE%E5%AF%86%E5%B7%A5%E6%A5%AD)

## 使われている部品と工程

### エンジン6

[**クランクシャフト**OP70端面・フランジ旋削 設備両端チャック・ガントリーローダ付きオークマ・DMG森精機・中村留精密工業](https://ygms3208.github.io/parts/crankshaft/#op70)[**クランクシャフト**OP80ピン・ジャーナル荒加工 設備ターンブローチ（ジャーナル） |](https://ygms3208.github.io/parts/crankshaft/#op80)[**カムシャフト**OP10パイプ切断・端部加工 設備端部加工オークマ・DMG森精機](https://ygms3208.github.io/parts/camshaft/#op10)[**ピストン**OP30粗加工 設備2主軸自動旋盤オークマ・中村留精密工業](https://ygms3208.github.io/parts/piston/#op30)[**ピストン**OP60リング溝加工 設備溝加工オークマ・中村留精密工業](https://ygms3208.github.io/parts/piston/#op60)[**吸排気バルブ**OP50旋削 設備小型自動旋盤オークマ・DMG森精機](https://ygms3208.github.io/parts/engine-valve/#op50)

### 駆動系7

[**変速機ギヤ**OP30旋削（ブランク加工） 設備2主軸対向・ガントリーローダ付きオークマ・DMG森精機・中村留精密工業・村田機械](https://ygms3208.github.io/parts/transmission-gear/#op30)[**変速機シャフト**OP20旋削・センタ穴 設備両センタ・ガントリーローダ付きオークマ・DMG森精機・村田機械](https://ygms3208.github.io/parts/transmission-shaft/#op20)[**CVTプーリ**OP20旋削 設備大型チャック・ロボット搬送オークマ・中村留精密工業](https://ygms3208.github.io/parts/cvt-pulley/#op20)[**ディファレンシャルギヤ（ハイポイド）**OP20旋削 設備立形・横形旋盤オークマ・DMG森精機](https://ygms3208.github.io/parts/hypoid-gear/#op20)[**デフケース**OP50旋削 設備2工程加工オークマ・中村留精密工業](https://ygms3208.github.io/parts/differential-case/#op50)[**ドライブシャフト（等速ジョイント）**OP20外輪旋削・スプライン転造 設備軸部旋削オークマ・中村留精密工業](https://ygms3208.github.io/parts/driveshaft-cv-joint/#op20)[**ドライブシャフト（等速ジョイント）**OP50内輪・ケージ加工 設備内輪・ケージの旋削オークマ・村田機械](https://ygms3208.github.io/parts/driveshaft-cv-joint/#op50)

### シャシー5

[**ハブベアリング（第3世代）**OP20旋削 設備2主軸自動旋盤オークマ・中村留精密工業・村田機械](https://ygms3208.github.io/parts/hub-bearing/#op20)[**ブレーキディスクロータ**OP30旋削 設備立形2主軸・摺動面両面同時旋削オークマ・中村留精密工業](https://ygms3208.github.io/parts/brake-rotor/#op30)[**ブレーキキャリパ**OP40ピストン 設備鋼ピストンの旋削 |](https://ygms3208.github.io/parts/brake-caliper/#op40)[**電動パワーステアリング（ラック＆ピニオン）**OP30ボールねじ溝加工 設備ねじ溝の旋削（研削前） |](https://ygms3208.github.io/parts/electric-power-steering/#op30)[**タイロッド・ボールジョイント**OP30ソケット加工 設備内面加工 |](https://ygms3208.github.io/parts/tie-rod-ball-joint/#op30)

### 電動化ユニット4

[**駆動モータ ロータ**OP30シャフト加工・圧入 設備シャフト旋削オークマ・DMG森精機](https://ygms3208.github.io/parts/traction-motor-rotor/#op30)[**モータシャフト（中空）・レゾルバ**OP20旋削 設備2主軸対向旋盤＋ガントリーローダオークマ・中村留精密工業・DMG森精機](https://ygms3208.github.io/parts/motor-shaft-resolver/#op20)[**動力分割機構（遊星歯車）**OP20旋削 設備2主軸対向旋盤オークマ・中村留精密工業](https://ygms3208.github.io/parts/power-split-device/#op20)[**e-Axle減速機ギヤ**OP20旋削 設備2主軸旋盤オークマ・中村留精密工業](https://ygms3208.github.io/parts/e-axle-reduction-gear/#op20)

### タイヤ・ホイール1

[**アルミホイール**OP80塗装・切削光輝 設備ダイヤモンドカット |](https://ygms3208.github.io/parts/aluminum-wheel/#op80)

### 締結・共通部品2

[**焼結部品**OP50機械加工・熱処理 設備二次加工 |](https://ygms3208.github.io/parts/sintered-parts/#op50)[**転がり軸受（深溝玉軸受）**OP10リング鍛造・旋削 設備内外輪旋削 |](https://ygms3208.github.io/parts/ball-bearing/#op10)

### 舶用2ストローク低速主機2

[**低速機関排気弁（油圧駆動）**OP40スピンドルの旋削 設備長尺物用の大型NC旋盤 |](https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/#op40)[**低速機関排気弁（油圧駆動）**OP90油圧駆動部・空気ばねの加工 設備シリンダ・ピストンの旋削 |](https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/#op90)

### 舶用4ストローク中速機関6

[**中速機関ピストン（組立式）**OP40クラウンの旋削・冷却通路の加工 設備比較的小さいピストンの旋削 |](https://ygms3208.github.io/parts/medium-speed-engine-piston/#op40)[**中速機関ピストン（組立式）**OP50リング溝の加工 設備リング溝の精密旋削 |](https://ygms3208.github.io/parts/medium-speed-engine-piston/#op50)[**中速機関ピストン（組立式）**OP70スカートのピン穴・外周の加工 設備外周の樽形・だ円プロファイルの旋削 |](https://ygms3208.github.io/parts/medium-speed-engine-piston/#op70)[**中速機関シリンダライナ**OP50荒旋削 設備中小径ライナ |](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-liner/#op50)[**中速機関カム軸**OP20焼ならし・荒旋削 設備両センタでの荒旋削 |](https://ygms3208.github.io/parts/medium-speed-engine-camshaft/#op20)[**中速機関カム軸**OP30カムの荒加工 設備C軸付き複合加工機によるカム輪郭のフライス加工 |](https://ygms3208.github.io/parts/medium-speed-engine-camshaft/#op30)

### 大型過給機・燃料噴射・排ガス処理5

[**舶用過給機コンプレッサ羽根車**OP40ブランクの旋削 設備外形・ボス穴の旋削 |](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/#op40)[**舶用過給機コンプレッサ羽根車**OP60ボス穴仕上げ・翼縁の仕上げ 設備ボス穴・端面の仕上げ |](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/#op60)[**中速機関燃料噴射ポンプ（プランジャ・バレル）**OP10素材の旋削 設備外形・内径の旋削 |](https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/#op10)[**中速機関燃料噴射ポンプ（プランジャ・バレル）**OP20リードの加工 設備C軸付き複合加工機によるリードの加工 |](https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/#op20)[**中速機関燃料弁（ノズル・電子制御噴射弁）**OP10ノズル本体・ニードルの旋削 設備ノズル本体の外形・内径 |](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/#op10)

### 舶用推進系2

[**可変ピッチプロペラ（ハブ・翼・油圧機構）**OP60内部機構部品の加工 設備ピストン・リング部品の旋削 |](https://ygms3208.github.io/parts/controllable-pitch-propeller/#op60)[**船尾管軸受・シール**OP50シールハウジング・ライナの加工 設備大径リング部品の旋削 |](https://ygms3208.github.io/parts/stern-tube-bearing-seal/#op50)

### 同期発電機1

[**同期発電機 ブラシレス励磁機・AVR**OP30整流器ハブの加工 設備ハブの旋削 |](https://ygms3208.github.io/parts/generator-brushless-exciter-avr/#op30)

### データセンター向け電気・制御系1

[**データセンター用真空遮断器（VCB）**OP20電極・シールドの加工 設備無酸素銅・接点材の精密旋削 |](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op20)

### ガスタービン・ガスエンジン発電2

[**ガスエンジン 副室・ガス供給弁**OP20副室の旋削 設備ミーリング付きの複合加工（ガス通路の穴あけも） |](https://ygms3208.github.io/parts/gas-engine-prechamber-gas-valve/#op20)[**ガスエンジン 副室・ガス供給弁**OP50ガス供給弁の本体加工 設備弁座・可動部の旋削 |](https://ygms3208.github.io/parts/gas-engine-prechamber-gas-valve/#op50)

### 歯車1

[**量産歯車（はすば歯車）**OP30旋削（ブランク加工） 設備2主軸・ガントリーローダ付きの量産ラインDMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/gear-mass-production/#op30)

### ボールねじ3

[**精密ボールねじ（研削ボールねじ）**OP20旋削（軸端・センタ穴） 設備長尺軸用・振れ止め付きDMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/precision-ball-screw/#op20)[**精密ボールねじ（研削ボールねじ）**OP30ねじ溝の荒加工 設備ワーリングユニットによる溝加工DMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/precision-ball-screw/#op30)[**精密ボールねじ（研削ボールねじ）**OP80ナットの加工と熱処理 設備ナットの旋削DMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/precision-ball-screw/#op80)

### 治具・金型・成形ロール2

[**フォーミングロール（ロール成形用）**OP30荒旋削・キー溝加工 設備外形・内径の荒削りDMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/roll-forming-rolls/#op30)[**フォーミングロール（ロール成形用）**OP60外形の仕上げ（ハードターニング・成形研削） 設備焼入れ後のハードターニングDMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/roll-forming-rolls/#op60)

### 航空エンジン部品1

[**エンジンシャフト（低圧タービン軸）**OP30外径の旋削 設備長尺軸の旋削・振れ止めDMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/engine-shaft/#op30)

### 油圧・旋回・走行3

[**油圧シリンダ**OP30ロッドの旋削・高周波焼入れ 設備ロッドの外径・ねじDMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/hydraulic-cylinder/#op30)[**走行減速機（遊星歯車式）**OP30歯車素材の鍛造・旋削 設備内径・端面・外径DMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/final-drive/#op30)[**油圧ポンプ（斜板式ピストンポンプ）**OP20ブロックの旋削・穴あけ 設備外形・端面DMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/hydraulic-pump-block/#op20)

### 台車・輪軸1

[**駆動歯車装置（大歯車・小歯車）**OP20旋削 設備歯車素材の旋削DMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/railway-drive-gear/#op20)

### インプラント1

[**人工股関節ステム**OP30テーパの仕上げ 設備テーパの旋削DMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/hip-stem/#op30)

### 産業用ロボットの部品2

[**精密減速機（RV形）**OP20歯車（曲線板）の加工 設備素材の旋削DMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/rv-reducer/#op20)[**波動歯車装置（フレクスプライン）**OP20薄肉の旋削 設備薄肉の内外径の旋削DMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/flexspline/#op20)

### 半導体製造装置の部品1

[**シャワーヘッド（ガス分散板）**OP10素材の切断・旋削 設備外形・段の旋削DMG森精機・オークマ・村田機械・中村留精密工業](https://ygms3208.github.io/parts/showerhead/#op10)

---
出典：製造工程図鑑「NC旋盤」https://ygms3208.github.io/equipment/cnc-lathe/（更新 2026-12-01、CC BY-NC 4.0）
