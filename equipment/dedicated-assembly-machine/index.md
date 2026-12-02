---
title: "専用組立機とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/dedicated-assembly-machine/
description: "特定の部品を組み立てるための専用自動機・治具。専用組立機の仕組みと使われる部品・工程を図で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
組立・搬送

# 専用組立機

特定の部品を組み立てるための専用自動機・治具。

- 工程で使用：69
- 部品：55
- 系統：22

（図：専用組立機の原理図（模式図））

## 専用組立機のしくみと使われ方

専用組立機は、特定の部品やユニットを決まった手順で組み付けるために、その製品専用につくられた自動機・治具である。圧入、ねじ締め、挿入、選択組付け（寸法を測って相性のよい部品同士を組み合わせること）などの動作を、エアシリンダや[サーボプレス](https://ygms3208.github.io/equipment/servo-press/)、ロボットで行い、締付けトルクや圧入荷重を記録しながら組む。工程ごとの機械をコンベヤでつないだ組立ラインにすることが多く、人手作業の位置決め治具や誤組防止装置も含めて呼ぶ。

この図鑑では、[シリンダーヘッド](https://ygms3208.github.io/parts/cylinder-head/)の動弁サブ組立（コッター自動組付け）、[エンジン組立・試験](https://ygms3208.github.io/parts/engine-assembly/)の[ピストン](https://ygms3208.github.io/parts/piston/)挿入とメタル選択組付け、[ディファレンシャルギヤ（ハイポイド）](https://ygms3208.github.io/parts/hypoid-gear/)のシム自動選択・予圧調整、[駆動モータ ロータ](https://ygms3208.github.io/parts/traction-motor-rotor/)の磁石自動挿入、[ワイヤハーネス](https://ygms3208.github.io/parts/wire-harness/)の誤挿入防止装置などで使われる。舶用エンジンや発電設備では、[中速機関シリンダヘッド](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-head/)の弁座リングの冷やしばめ治具、[舶用過給機（ケーシング・組立・試験）](https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/)のロータ挿入治具、[同期発電機 固定子鉄心](https://ygms3208.github.io/parts/generator-stator-core/)の積層治具など、少量生産向けの組立治具として登場する。

仕様を決める際は、サイクルタイム、対象品種の数と段取り替えの方法、圧入荷重・締付けトルクの監視と記録（トレーサビリティ）をまず確認する。圧入では荷重と変位の曲線を見て、かじりや入り不足を判定する。品種追加に治具交換で対応できるか、設備の改造が要るかで将来の費用が大きく変わるため、構想段階で生産計画をすり合わせておくことが大切である。

## パワートレイン別の必要量

使用する工程の数に、部品の搭載数量を掛けた目安です。

ガソリン車21

ディーゼル車22 (+1)

ハイブリッド車27 (+6)

軽自動車22 (+1)

電気自動車21

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[Burr Oak Tool](https://ygms3208.github.io/search/?q=Burr%20Oak%20Tool)[日高精機](https://ygms3208.github.io/search/?q=%E6%97%A5%E9%AB%98%E7%B2%BE%E6%A9%9F)

## 使われている部品と工程

### エンジン3

[**シリンダーヘッド**OP110動弁サブ組立 設備コッター自動組付け機、カム組付け |](https://ygms3208.github.io/parts/cylinder-head/#op110)[**エンジン組立・試験**OP10ブロックサブ組立 設備ピストン挿入機、メタル選択組付け |](https://ygms3208.github.io/parts/engine-assembly/#op10)[**エンジン組立・試験**OP30動弁・タイミングチェーン組付け 設備位相合わせ治具 |](https://ygms3208.github.io/parts/engine-assembly/#op30)

### 駆動系6

[**バルブボディ（AT油圧制御）**OP60スプール・ソレノイド組付け 設備選択組付け・自動組立 |](https://ygms3208.github.io/parts/valve-body/#op60)[**CVTプーリ**OP70組立・検査 設備プーリ組立 |](https://ygms3208.github.io/parts/cvt-pulley/#op70)[**CVTスチールベルト**OP50ベルト組立・検査 設備エレメント自動挿入 |](https://ygms3208.github.io/parts/cvt-steel-belt/#op50)[**トルクコンバータ**OP40ロックアップ・ダンパ組付け 設備自動組立 |](https://ygms3208.github.io/parts/torque-converter/#op40)[**ディファレンシャルギヤ（ハイポイド）**OP70デフ組立・プリロード調整 設備シム自動選択・予圧調整 |](https://ygms3208.github.io/parts/hypoid-gear/#op70)[**トランスミッション組立・試験**OP20クラッチ・ブレーキ組付け 設備自動組付け |](https://ygms3208.github.io/parts/transmission-assembly/#op20)

### シャシー2

[**ブレーキキャリパ**OP50組立 設備自動組立 |](https://ygms3208.github.io/parts/brake-caliper/#op50)[**電動パワーステアリング（ラック＆ピニオン）**OP80組立・性能試験 設備自動組立 |](https://ygms3208.github.io/parts/electric-power-steering/#op80)

### 電動化ユニット6

[**電池モジュール・パック**OP20セル積層・拘束 設備加圧拘束 |](https://ygms3208.github.io/parts/battery-pack/#op20)[**電池モジュール・パック**OP40電圧監視基板・配線 設備基板・配線組付け |](https://ygms3208.github.io/parts/battery-pack/#op40)[**駆動モータ ステータ**OP20絶縁紙挿入 設備絶縁紙の成形・挿入 |](https://ygms3208.github.io/parts/traction-motor-stator/#op20)[**駆動モータ ロータ**OP20磁石挿入・固定 設備磁石自動挿入 |](https://ygms3208.github.io/parts/traction-motor-rotor/#op20)[**動力分割機構（遊星歯車）**OP70キャリア加工・組立 設備ピニオン・軸受の自動組付け |](https://ygms3208.github.io/parts/power-split-device/#op70)[**e-Axle組立・試験**OP20ロータ挿入 設備ロータ挿入治具 |](https://ygms3208.github.io/parts/e-axle-assembly/#op20)

### 電装・電子3

[**ワイヤハーネス**OP30サブ組立 設備挿入指示・誤挿入防止装置 |](https://ygms3208.github.io/parts/wire-harness/#op30)[**ADASカメラ（前方センシング）**OP10レンズ組立 設備レンズ積層 |](https://ygms3208.github.io/parts/adas-camera/#op10)[**コネクタ（端子・ハウジング）**OP40組立・検査 設備高速自動組立 |](https://ygms3208.github.io/parts/connector/#op40)

### 内装・安全部品4

[**シート**OP90シート組立 設備吊込み・ホグリング |](https://ygms3208.github.io/parts/seat/#op90)[**インストルメントパネル**OP60コックピットモジュール組立 設備モジュール組立ライン |](https://ygms3208.github.io/parts/instrument-panel/#op60)[**エアバッグ**OP60折り畳み・モジュール組立 設備自動折り畳み |](https://ygms3208.github.io/parts/airbag/#op60)[**シートベルト**OP40プリテンショナ組立 設備自動組立 |](https://ygms3208.github.io/parts/seat-belt/#op40)

### 外装・ガラス1

[**フロントウインドシールド（合わせガラス）**OP50中間膜合わせ 設備中間膜の積層 |](https://ygms3208.github.io/parts/windshield/#op50)

### 熱マネジメント2

[**ラジエータ・熱交換器**OP30コア組立 設備コア組立 |](https://ygms3208.github.io/parts/radiator-heat-exchanger/#op30)[**電動コンプレッサ（スクロール）**OP40モータ・インバータ組付け 設備自動組立 |](https://ygms3208.github.io/parts/electric-compressor/#op40)

### 締結・共通部品1

[**転がり軸受（深溝玉軸受）**OP60組立・グリース・シール 設備自動組立 |](https://ygms3208.github.io/parts/ball-bearing/#op60)

### 舶用2ストローク低速主機1

[**低速機関排気弁（油圧駆動）**OP100組立・作動試験 設備組立治具・空気ばねの組込み |](https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/#op100)

### 舶用4ストローク中速機関4

[**中速機関シリンダヘッド**OP90弁座リング・弁ガイドの組付け 設備液体窒素による冷やしばめ治具 |](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-head/#op90)[**中速機関シリンダヘッド**OP110弁・動弁部品の組付けと気密確認 設備弁ばねの圧縮・コッタ組付け治具 |](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-head/#op110)[**中速機関組立・試運転**OP30カム軸・ライナの組付け 設備ライナ挿入治具、カム軸の差込み治具 |](https://ygms3208.github.io/parts/medium-speed-engine-assembly-test/#op30)[**中速機関組立・試運転**OP40ピストン・コンロッドの組付け 設備リングを縮めて挿入するガイド |](https://ygms3208.github.io/parts/medium-speed-engine-assembly-test/#op40)

### 大型過給機・燃料噴射・排ガス処理6

[**舶用過給機（ケーシング・組立・試験）**OP50軸受・ロータの組付け 設備ロータ挿入・羽根車締付け治具 |](https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/#op50)[**中速機関燃料噴射ポンプ（プランジャ・バレル）**OP80組立 設備部品の組付け・締付け治具 |](https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/#op80)[**中速機関燃料弁（ノズル・電子制御噴射弁）**OP70組立・開弁圧の設定 設備選択組合せ・ばねの組付け |](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/#op70)[**中速機関燃料弁（ノズル・電子制御噴射弁）**OP80電子制御噴射弁の組付け 設備電磁弁・制御弁の組付け |](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/#op80)[**中速機関高圧燃料管・コモンレール**OP70二重管の組立 設備二重管の組付け治具 |](https://ygms3208.github.io/parts/medium-speed-high-pressure-fuel-line/#op70)[**舶用SCR脱硝装置（反応器・触媒）**OP30触媒モジュールの組立 設備枠への詰め込み治具 |](https://ygms3208.github.io/parts/marine-scr-denox-system/#op30)

### 舶用推進系1

[**舶用減速機（ケース・組立試験）**OP60クラッチ・推力軸受の組立 設備クラッチ・推力軸受の組立治具 |](https://ygms3208.github.io/parts/marine-gearbox-assembly/#op60)

### データセンター向け発電機セット4

[**発電機セット用高速ディーゼル機関（組立・試運転）**OP30ピストン・コンロッド組付け 設備リング圧縮ガイド付きのピストン挿入治具 |](https://ygms3208.github.io/parts/genset-high-speed-diesel-engine/#op30)[**発電機セット用高速ディーゼル機関（組立・試運転）**OP40歯車列・燃料噴射系組付け 設備位相合わせ治具、バックラッシ測定治具 |](https://ygms3208.github.io/parts/genset-high-speed-diesel-engine/#op40)[**発電機セット用大型ラジエータ**OP30コア組立 設備コア積層治具、チューブ挿入 |](https://ygms3208.github.io/parts/genset-radiator/#op30)[**発電機セット用大型ラジエータ**OP50機械拡管（丸管式） 設備縦形・横形の拡管機日高精機・Burr Oak Tool](https://ygms3208.github.io/parts/genset-radiator/#op50)

### 同期発電機8

[**同期発電機 固定子鉄心**OP40積層 設備積層治具（マンドレル・スロットバー）、セグメントは継ぎ目をずらして積む |](https://ygms3208.github.io/parts/generator-stator-core/#op40)[**同期発電機 固定子鉄心**OP50加圧 設備油圧の鉄心加圧装置 |](https://ygms3208.github.io/parts/generator-stator-core/#op50)[**同期発電機 固定子巻線・真空加圧含浸**OP10スロット絶縁の挿入 設備絶縁紙の切断・成形・挿入機 |](https://ygms3208.github.io/parts/generator-stator-winding-vpi/#op10)[**同期発電機 固定子巻線・真空加圧含浸**OP30コイル挿入・ウェッジ 設備鉄心を回す回転台・ポジショナ |](https://ygms3208.github.io/parts/generator-stator-winding-vpi/#op30)[**同期発電機 固定子巻線・真空加圧含浸**OP50コイルエンドの固定 設備コイルエンドの成形治具 |](https://ygms3208.github.io/parts/generator-stator-winding-vpi/#op50)[**同期発電機 突極形回転子**OP20積層・軸への組付け 設備積層治具・油圧加圧装置 |](https://ygms3208.github.io/parts/generator-salient-pole-rotor/#op20)[**同期発電機 突極形回転子**OP50極間の支え・結線 設備極間の支え（くさび・ブロック）の取付け治具 |](https://ygms3208.github.io/parts/generator-salient-pole-rotor/#op50)[**同期発電機 ブラシレス励磁機・AVR**OP60補助電源（PMG）の組立 設備磁石回転子の組立 |](https://ygms3208.github.io/parts/generator-brushless-exciter-avr/#op60)

### データセンター向け電気・制御系6

[**データセンター用高圧配電盤（メタルクラッド形）**OP60引出し機構の組付け・調整 設備引出し機構の位置決め治具 |](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/#op60)[**データセンター用真空遮断器（VCB）**OP50バルブ組立 設備クリーンルーム内の組立治具（同軸の位置決め） |](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op50)[**データセンター用真空遮断器（VCB）**OP110遮断器の組立・調整 設備ストローク・ワイプの調整治具 |](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op110)[**データセンター用気中遮断器（ACB）**OP40操作機構の組立 設備機構ユニットの組立治具 |](https://ygms3208.github.io/parts/air-circuit-breaker/#op40)[**データセンター用気中遮断器（ACB）**OP60本体組立・接触調整 設備接触圧・ワイプの調整治具 |](https://ygms3208.github.io/parts/air-circuit-breaker/#op60)[**データセンター用自動切替開閉器（ATS）**OP30切替機構の組立 設備機構ユニットの組立治具 |](https://ygms3208.github.io/parts/automatic-transfer-switch/#op30)

### ガスタービン・ガスエンジン発電2

[**ガスタービン ロータ組立・試運転**OP20動翼の植込み 設備植込み治具 |](https://ygms3208.github.io/parts/gas-turbine-rotor-assembly-testing/#op20)[**ガスタービン ロータ組立・試運転**OP40積み重ね・タイボルト締付け 設備立形の積み重ね台 |](https://ygms3208.github.io/parts/gas-turbine-rotor-assembly-testing/#op40)

### 機体構造・降着装置1

[**ランディングギア（主脚）**OP80組立・作動試験 設備シール・ピストンの組込みBurr Oak Tool・日高精機](https://ygms3208.github.io/parts/landing-gear/#op80)

### 油圧・旋回・走行4

[**油圧シリンダ**OP70組立 設備パッキンの組込み・ピストンの締付けBurr Oak Tool・日高精機](https://ygms3208.github.io/parts/hydraulic-cylinder/#op70)[**旋回ベアリング（旋回輪）**OP70組立・検査 設備玉・スペーサの充填、シールの取付けBurr Oak Tool・日高精機](https://ygms3208.github.io/parts/slewing-bearing/#op70)[**走行減速機（遊星歯車式）**OP70組立・試験 設備遊星歯車・軸受の組込みBurr Oak Tool・日高精機](https://ygms3208.github.io/parts/final-drive/#op70)[**油圧ポンプ（斜板式ピストンポンプ）**OP50洗浄・選択組立 設備選択組立Burr Oak Tool・日高精機](https://ygms3208.github.io/parts/hydraulic-pump-block/#op50)

### 台車・輪軸1

[**軸箱（軸受箱）**OP50軸受の組込み 設備軸箱の組込み・ボルト締めBurr Oak Tool・日高精機](https://ygms3208.github.io/parts/axle-box/#op50)

### インプラント1

[**椎弓根スクリュー（脊椎固定）**OP50組立・洗浄 設備受けの組込みBurr Oak Tool・日高精機](https://ygms3208.github.io/parts/pedicle-screw/#op50)

### 産業用ロボットの部品2

[**精密減速機（RV形）**OP60選択組立 設備選択組立・予圧調整Burr Oak Tool・日高精機](https://ygms3208.github.io/parts/rv-reducer/#op60)[**波動歯車装置（フレクスプライン）**OP50組立 設備3つの部品の組立Burr Oak Tool・日高精機](https://ygms3208.github.io/parts/flexspline/#op50)

---
出典：製造工程図鑑「専用組立機」https://ygms3208.github.io/equipment/dedicated-assembly-machine/（更新 2026-12-01、CC BY-NC 4.0）
