---
title: "X線透過検査装置とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/x-ray-inspection-system/
description: "X線を当てて内部を透視し、鋳巣や接合部の欠陥を調べる。鋳物、はんだ接合、電池に使う。X線透過検査装置の仕組みと使われる部品・工程を図で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
非破壊・材質検査

# X線透過検査装置

X線を当てて内部を透視し、鋳巣や接合部の欠陥を調べる。鋳物、はんだ接合、電池に使う。

- 工程で使用：29
- 部品：29
- 系統：18

（図：X線透過検査装置の原理図（模式図））

## X線透過検査装置のしくみと使われ方

X線管から出したX線を部品に当て、反対側の検出器で透過した強さを画像にする装置である。内部に空洞があるとその部分はX線が吸収されにくく、画像上で濃淡の差として写る。ワークを回転・傾斜させて複数の方向から撮るマニピュレータ、放射線を遮る遮へい箱、画像処理による自動判定装置で構成される。

図鑑では、[シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)、[トランスミッションケース](https://ygms3208.github.io/parts/transmission-case/)、[モータ・e-Axleハウジング](https://ygms3208.github.io/parts/e-axle-housing/)、[アルミホイール](https://ygms3208.github.io/parts/aluminum-wheel/)の鋳巣を調べる。[ECU（電子制御ユニット）](https://ygms3208.github.io/parts/ecu/)では部品の裏側に端子が並ぶBGA・QFNのはんだ接合を、[パワーモジュール（SiC・IGBT）](https://ygms3208.github.io/parts/power-module/)では接合層のボイド（空洞）を見る。[リチウムイオン電池セル（角形）](https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/)では、負極が正極からはみ出す量を確認する。舶用エンジンや発電設備では、[主機台板（溶接構造）](https://ygms3208.github.io/parts/low-speed-engine-bedplate/)や[舶用排ガススクラバ（SOx洗浄塔）](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/)の溶接部の放射線透過試験、[ガスタービン タービン動翼（一方向凝固・単結晶）](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/)の中子の残りや鋳巣、[データセンター用真空遮断器（VCB）](https://ygms3208.github.io/parts/vacuum-circuit-breaker/)の極柱の樹脂の中の空隙の確認にも使われる。

鋳物では鋳巣の位置と大きさを規格と照合して全数または抜取で判定し、結果を鋳造条件の見直しに生かす。透過画像は内部を1方向に重ねて写すため深さ方向の位置がわかりにくく、立体的な解析には[X線CT](https://ygms3208.github.io/equipment/industrial-ct-scanner/)を使い分ける。放射線を扱うため、遮へいと法令に基づく管理が必要である。EV化で電池や大型鋳物の検査に用途が広がっている。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[Comet Yxlon](https://ygms3208.github.io/search/?q=Comet%20Yxlon)[オムロン](https://ygms3208.github.io/search/?q=%E3%82%AA%E3%83%A0%E3%83%AD%E3%83%B3)[ニコン](https://ygms3208.github.io/search/?q=%E3%83%8B%E3%82%B3%E3%83%B3)[リガク](https://ygms3208.github.io/search/?q=%E3%83%AA%E3%82%AC%E3%82%AF)[島津製作所](https://ygms3208.github.io/search/?q=%E5%B3%B6%E6%B4%A5%E8%A3%BD%E4%BD%9C%E6%89%80)[名古屋電機工業](https://ygms3208.github.io/search/?q=%E5%90%8D%E5%8F%A4%E5%B1%8B%E9%9B%BB%E6%A9%9F%E5%B7%A5%E6%A5%AD)

## 使われている部品と工程

### ボディ部品1

[**一体鋳造アンダーボディ（ギガキャスト）**OP40X線CT検査 検査重要部位のX線透過検査島津製作所・Comet Yxlon](https://ygms3208.github.io/parts/gigacast-underbody/#op40)

### エンジン3

[**シリンダーブロック**OP50鋳物検査 検査自動判定X線（全数または抜取）島津製作所・ニコン・Comet Yxlon](https://ygms3208.github.io/parts/cylinder-block/#op50)[**シリンダーヘッド**OP50鋳物検査 検査燃焼室・ポートまわりの鋳巣島津製作所・Comet Yxlon](https://ygms3208.github.io/parts/cylinder-head/#op50)[**ターボチャージャー**OP10タービンホイール精密鋳造 検査翼内部の欠陥島津製作所・Comet Yxlon](https://ygms3208.github.io/parts/turbocharger/#op10)

### 駆動系1

[**トランスミッションケース**OP30X線検査 検査自動判定島津製作所・Comet Yxlon](https://ygms3208.github.io/parts/transmission-case/#op30)

### シャシー1

[**ステアリングナックル**OP30材質・欠陥検査 検査内部欠陥（抜取）島津製作所](https://ygms3208.github.io/parts/steering-knuckle/#op30)

### 電動化ユニット3

[**リチウムイオン電池セル（角形）**OP60巻回・積層 検査電極の端面位置（負極の正極はみ出し量） |](https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/#op60)[**モータ・e-Axleハウジング**OP20X線検査 検査自動判定島津製作所・Comet Yxlon](https://ygms3208.github.io/parts/e-axle-housing/#op20)[**パワーモジュール（SiC・IGBT）**OP20ダイボンド 検査接合層のボイド |](https://ygms3208.github.io/parts/power-module/#op20)

### 電装・電子1

[**ECU（電子制御ユニット）**OP50外観・X線検査 検査BGA・QFNのはんだ接合オムロン・名古屋電機工業](https://ygms3208.github.io/parts/ecu/#op50)

### 内装・安全部品1

[**エアバッグ**OP50インフレータ製造 検査内部・溶接部 |](https://ygms3208.github.io/parts/airbag/#op50)

### タイヤ・ホイール2

[**タイヤ**OP70検査 検査内部構造（コード・ベルトの乱れ） |](https://ygms3208.github.io/parts/tire/#op70)[**アルミホイール**OP30X線検査 検査全数自動判定 |](https://ygms3208.github.io/parts/aluminum-wheel/#op30)

### 舶用2ストローク低速主機1

[**主機台板（溶接構造）**OP40溶接部の非破壊検査 検査必要な部位の放射線透過試験 |](https://ygms3208.github.io/parts/low-speed-engine-bedplate/#op40)

### 大型過給機・燃料噴射・排ガス処理3

[**舶用過給機タービン翼車・ロータ**OP60鋳物検査 検査翼・ハブの内部欠陥島津製作所・Comet Yxlon](https://ygms3208.github.io/parts/marine-turbocharger-turbine-rotor/#op60)[**舶用過給機（ケーシング・組立・試験）**OP10ケーシングの鋳造 検査肉厚部の内部欠陥（抜取） |](https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/#op10)[**舶用排ガススクラバ（SOx洗浄塔）**OP50溶接部の検査・酸洗い 検査突合せ溶接部の内部欠陥 |](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/#op50)

### データセンター向け電気・制御系2

[**データセンター用真空遮断器（VCB）**OP100極柱の注形 検査樹脂の中の空隙 |](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op100)[**データセンター用主燃料タンク・移送ポンプユニット**OP50溶接部検査 検査突合せ継手の放射線透過試験（抜取）リガク](https://ygms3208.github.io/parts/data-center-main-fuel-tank/#op50)

### ガスタービン・ガスエンジン発電3

[**ガスタービン タービン動翼（一方向凝固・単結晶）**OP60結晶・内部の検査 検査中子の残り・鋳巣・肉厚 |](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/#op60)[**ガスタービン 燃焼器（ライナ・尾筒）**OP30溶接 検査溶接部の内部欠陥 |](https://ygms3208.github.io/parts/gas-turbine-combustor/#op30)[**ガスエンジン発電設備 組立・試験**OP50ガストレインの組立 検査配管溶接部の内部欠陥 |](https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/#op50)

### 航空エンジン部品1

[**エンジンケース（燃焼器・タービンケース）**OP50溶接・放電加工 検査溶接部のX線検査Comet Yxlon・オムロン・ニコン・リガク・島津製作所・名古屋電機工業](https://ygms3208.github.io/parts/engine-case/#op50)

### 油圧・旋回・走行1

[**走行減速機（遊星歯車式）**OP10ハウジングの鋳造 検査鋳巣の確認（抜取り）Comet Yxlon・オムロン・ニコン・リガク・島津製作所・名古屋電機工業](https://ygms3208.github.io/parts/final-drive/#op10)

### 台車・輪軸1

[**軸箱（軸受箱）**OP10鋳造 検査荷重部の巣Comet Yxlon・オムロン・ニコン・リガク・島津製作所・名古屋電機工業](https://ygms3208.github.io/parts/axle-box/#op10)

### インプラント1

[**人工膝関節（大腿骨コンポーネント）**OP10精密鋳造 検査巣（全数）Comet Yxlon・オムロン・ニコン・リガク・島津製作所・名古屋電機工業](https://ygms3208.github.io/parts/knee-femoral/#op10)

### 産業用ロボットの部品1

[**ロボットアーム（鋳物）**OP20熱処理・X線検査 検査鋳巣の検査Comet Yxlon・オムロン・ニコン・リガク・島津製作所・名古屋電機工業](https://ygms3208.github.io/parts/robot-arm/#op20)

### 半導体製造装置の部品2

[**真空チャンバ（半導体製造装置）**OP40溶接（ステンレス製） 検査溶接部の検査Comet Yxlon・オムロン・ニコン・リガク・島津製作所・名古屋電機工業](https://ygms3208.github.io/parts/vacuum-chamber/#op40)[**静電チャック**OP10成形・焼成 検査電極の位置・内部の欠陥Comet Yxlon・オムロン・ニコン・リガク・島津製作所・名古屋電機工業](https://ygms3208.github.io/parts/electrostatic-chuck/#op10)

---
出典：製造工程図鑑「X線透過検査装置」https://ygms3208.github.io/equipment/x-ray-inspection-system/（更新 2026-12-01、CC BY-NC 4.0）
