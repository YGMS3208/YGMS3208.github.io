---
title: "バリ取り装置とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/deburring-machine/
description: "加工後のバリを除去する装置の総称。高圧水、ブラシ、ロボット、熱エネルギー法（TEM）、バレル研磨などがある。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
研削・仕上げ

# バリ取り装置

加工後のバリを除去する装置の総称。高圧水、ブラシ、ロボット、熱エネルギー法（TEM）、バレル研磨などがある。

- 工程で使用：20
- 部品：20
- 系統：13

（図：バリ取り装置の原理図（模式図））

## バリ取り装置のしくみと使われ方

バリ取り装置は、切削・プレス・鋳造などで部品の縁や穴の交差部にできた余分な突起（バリ）を取り除く装置の総称である。回転するブラシや工具をロボットで当てる機械的な方法、ノズルから高圧水を噴射する方法、部品を研磨石と一緒に容器の中で動かすバレル研磨、可燃ガスの燃焼で薄いバリを焼き切る熱エネルギー法（TEM）、電気分解で溶かす電解バリ取り（ECM）、砥粒を混ぜた粘い媒体を穴に流す砥粒流動加工（AFM）などがある。

この図鑑では、[コモンレール・高圧燃料ポンプ（ディーゼル）](https://ygms3208.github.io/parts/diesel-common-rail/)の交差穴の電解バリ取り・砥粒流動加工、[バルブボディ（AT油圧制御）](https://ygms3208.github.io/parts/valve-body/)の高圧水バリ取りと熱エネルギー法、[ABS・ESC油圧ユニット](https://ygms3208.github.io/parts/abs-esc-hydraulic-unit/)の高圧水バリ取り、[CVTスチールベルト](https://ygms3208.github.io/parts/cvt-steel-belt/)のエレメントのバレル研磨に使われる。舶用エンジンや発電設備では、[中速機関燃料弁（ノズル・電子制御噴射弁）](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/)の噴孔の流体研磨、[中速機関高圧燃料管・コモンレール](https://ygms3208.github.io/parts/medium-speed-high-pressure-fuel-line/)の交差部の丸め、[固定ピッチプロペラ](https://ygms3208.github.io/parts/fixed-pitch-propeller/)の翼面研磨、[同期発電機 固定子鉄心](https://ygms3208.github.io/parts/generator-stator-core/)のバリ押さえ、[ガスタービン 圧縮機翼（動翼・静翼）](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/)のベルト研磨にも用いる。

方法は、バリの場所と大きさ、求められる仕上がりで選ぶ。外から工具が届く縁はロボットのブラシや工具で、内部の交差穴には高圧水・TEM・電解・砥粒流動加工といった工具の届かない方法を使う。油圧部品や燃料系では、取り切れなかったバリが運転中に外れて弁の作動不良を起こすため、バリ取り後の洗浄・清浄度確認と一体で考える。手作業に頼る工程は品質がばらつきやすく、自動化の相談が多い。

## パワートレイン別の必要量

使用する工程の数に、部品の搭載数量を掛けた目安です。

ガソリン車2

ディーゼル車3 (+1)

ハイブリッド車1 (−1)

軽自動車3 (+1)

電気自動車1 (−1)

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[スギノマシン](https://ygms3208.github.io/search/?q=%E3%82%B9%E3%82%AE%E3%83%8E%E3%83%9E%E3%82%B7%E3%83%B3)

## 使われている部品と工程

### エンジン1

[**コモンレール・高圧燃料ポンプ（ディーゼル）**OP40交差穴のバリ取り 設備電解バリ取り（ECM）・砥粒流動加工（AFM） |](https://ygms3208.github.io/parts/diesel-common-rail/#op40)

### 駆動系2

[**バルブボディ（AT油圧制御）**OP40バリ取り 設備高圧水バリ取り・熱エネルギー法（TEM）スギノマシン](https://ygms3208.github.io/parts/valve-body/#op40)[**CVTスチールベルト**OP20エレメント熱処理・研磨 設備バレル研磨 |](https://ygms3208.github.io/parts/cvt-steel-belt/#op20)

### シャシー1

[**ABS・ESC油圧ユニット**OP30バリ取り・洗浄 設備高圧水バリ取りスギノマシン](https://ygms3208.github.io/parts/abs-esc-hydraulic-unit/#op30)

### 舶用4ストローク中速機関1

[**中速機関クランク軸（一体鍛造）**OP90油穴・取付け穴の加工 設備油穴出口の手仕上げによる丸め |](https://ygms3208.github.io/parts/medium-speed-engine-crankshaft/#op90)

### 大型過給機・燃料噴射・排ガス処理4

[**舶用過給機コンプレッサ羽根車**OP60ボス穴仕上げ・翼縁の仕上げ 設備翼縁の手仕上げ・研磨 |](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/#op60)[**中速機関燃料噴射ポンプ（プランジャ・バレル）**OP70ポンプ本体の加工 設備交差穴のバリ取り（砥粒流動加工など） |](https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/#op70)[**中速機関燃料弁（ノズル・電子制御噴射弁）**OP60噴孔の流体研磨 設備砥粒流動加工（流体研磨）、流量を見ながらの仕上げ |](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/#op60)[**中速機関高圧燃料管・コモンレール**OP40蓄圧器の加工 設備交差部の丸め（電解・砥粒流動加工） |](https://ygms3208.github.io/parts/medium-speed-high-pressure-fuel-line/#op40)

### 舶用推進系1

[**固定ピッチプロペラ**OP70研削・研磨 設備ロボット・手持ちグラインダでの翼面研磨 |](https://ygms3208.github.io/parts/fixed-pitch-propeller/#op70)

### 同期発電機1

[**同期発電機 固定子鉄心**OP30バリ取り・絶縁補修 設備ブラシ式・ロール式のバリ押さえ |](https://ygms3208.github.io/parts/generator-stator-core/#op30)

### ガスタービン・ガスエンジン発電1

[**ガスタービン 圧縮機翼（動翼・静翼）**OP50翼面の研磨 設備ロボットによるベルト研磨・バレル研磨 |](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/#op50)

### 機体構造・降着装置1

[**主翼リブ（一体削り出し）**OP50バリ取り・縁の仕上げ 設備縁の面取り・丸み付けスギノマシン](https://ygms3208.github.io/parts/wing-rib/#op50)

### 航空エンジン部品1

[**ブリスク（一体翼車）**OP50表面の仕上げ・ピーニング 設備翼面の研磨・縁の仕上げスギノマシン](https://ygms3208.github.io/parts/blisk/#op50)

### インプラント4

[**人工股関節ステム**OP50研磨・刻印 設備研磨・縁の仕上げスギノマシン](https://ygms3208.github.io/parts/hip-stem/#op50)[**骨接合スクリュー**OP30バリ取り 設備バレル・電解などのバリ取りスギノマシン](https://ygms3208.github.io/parts/bone-screw/#op30)[**歯科インプラント**OP20バリ取り・洗浄 設備バリ取りスギノマシン](https://ygms3208.github.io/parts/dental-implant/#op20)[**椎弓根スクリュー（脊椎固定）**OP30バリ取り・研磨 設備バリ取り・バレル研磨スギノマシン](https://ygms3208.github.io/parts/pedicle-screw/#op30)

### 産業用ロボットの部品1

[**波動歯車装置（フレクスプライン）**OP40底の加工・表面の仕上げ 設備歯と壁のバリ取りスギノマシン](https://ygms3208.github.io/parts/flexspline/#op40)

### 半導体製造装置の部品1

[**シャワーヘッド（ガス分散板）**OP30バリ取り・面の仕上げ 設備穴のバリ取りスギノマシン](https://ygms3208.github.io/parts/showerhead/#op30)

---
出典：製造工程図鑑「バリ取り装置」https://ygms3208.github.io/equipment/deburring-machine/（更新 2026-12-01、CC BY-NC 4.0）
