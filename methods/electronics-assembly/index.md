---
title: "電子部品の実装（基板実装・SMT・はんだ付け）とは｜種類・工程と部品の例を図解｜製造工程図鑑"
url: https://ygms3208.github.io/methods/electronics-assembly/
description: "電子部品の実装とは、プリント基板にクリームはんだを印刷し、部品を載せてリフロー炉ではんだを溶かして接合する表面実装（SMT）を中心に、電子部品を基板に電気的・機械的につなぐ工程である。パワー半導体では、チップの接合、ワイヤボンド…"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 電子部品の実装（基板実装・SMT・はんだ付け）

電子部品の実装とは、プリント基板にクリームはんだを印刷し、部品を載せてリフロー炉ではんだを溶かして接合する表面実装（SMT）を中心に、電子部品を基板に電気的・機械的につなぐ工程である。パワー半導体では、チップの接合、ワイヤボンド、封止までを組み立ててパワーモジュールにする。

- 工程：23
- 部品：14
- 設備：22

## 仕組み

基板実装の工程は、表面実装を中心に次の順で流れる。基板を受け入れて2次元コードを刻み、メタルマスク（部品の電極の位置に穴をあけた薄い金属板）を通してクリームはんだ（はんだの粉とフラックスを練ったペースト）を印刷する。印刷したはんだの量と位置を3次元で測り、部品を高速で載せ、炉で加熱してはんだを溶かす。そのあと外観とX線で接合部を検査し、表面実装できない大型部品やコネクタを付け、防湿コーティング、電気的な検査へ進む。この一連の設備を連ねたものをSMTラインと呼ぶ。

はんだ付けは、母材の銅を溶かさずに、より低い温度で溶けるはんだを流して接合するろう接の一種である。溶けたはんだは銅の電極と反応して金属間化合物の薄い層をつくり、これが冷えて固まることで電気と力の両方を伝える。現在は鉛を含まない錫・銀・銅系のはんだが主流で、融点は217℃前後とされ、リフローでは目安として230〜250℃のピークまで上げる。フラックスは電極の酸化膜を除いてはんだを濡れ広がらせる。炉の温度の上げ方（温度プロファイル）は、予熱、本加熱、冷却の段階に分けて部品と基板ごとに決める。

パワー半導体は、大きな電流と高い温度にさらされるため、つなぎ方が基板実装と異なる。チップを絶縁基板に接合するダイボンドでは、はんだのほかに、銀の微粒子を加圧・加熱して焼き固める焼結銀接合が使われる。チップの上面はアルミの太線や銅のワイヤ・板（クリップ）でつなぎ、樹脂で封止して冷却器に接合する。チップの熱をいかに冷却器へ逃がすか（熱抵抗）が、性能と寿命を決める。

## 主な種類と違い

| 種類 | 原理 | 向いている部品 | 特徴 |
|---|---|---|---|
| 表面実装（SMT） | 印刷したクリームはんだに部品を載せ、炉で一括して溶かす | [ECU（電子制御ユニット）](https://ygms3208.github.io/parts/ecu/)、[インバータ（組立）](https://ygms3208.github.io/parts/inverter/)の制御基板 | 小さな部品を高密度・高速に実装できる。車載電子の主流 |
| 挿入実装（フロー・選択はんだ） | 部品のリードを穴に通し、溶けたはんだを下から当てる | 大型のコンデンサやコネクタ、大電流部品 | 重い部品も強く付く。必要な箇所だけに付ける選択はんだが増えている |
| プレスフィット | 弾性のあるピンを基板の穴（スルーホール）に圧入し、はんだを使わずに接続する | 車載ECUのコネクタ | 熱をかけない。圧入荷重と穴径の管理が要る |
| ダイボンド | 半導体チップを、はんだや焼結銀で絶縁基板に接合する | [パワーモジュール（SiC・IGBT）](https://ygms3208.github.io/parts/power-module/) | 接合層のすき間（ボイド）が放熱を妨げる。X線や超音波で確かめる |
| ワイヤボンド・クリップ接合 | アルミ・銅のワイヤや銅板を、超音波などで電極に接合する | パワーモジュール（SiC・IGBT） | 大電流を流せる。温度変化の繰返しで接合部が疲労しやすい |
| 光学部品の実装 | LEDやイメージセンサを位置精度よく基板に載せる | [ヘッドランプ](https://ygms3208.github.io/parts/headlamp/)、[ADASカメラ（前方センシング）](https://ygms3208.github.io/parts/adas-camera/) | 位置ずれが配光や画像の精度に直結する |

## 自動車部品での使われ方

自動車1台には数十個以上の電子制御ユニットが載るとされ、基板実装は電装部品の主要な工程である。図鑑では、ECU（電子制御ユニット）の工程を基板実装の基本とし、ほかの基板はそこを参照している。

- ECU：基板受入で[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)により2次元コードを刻み、[はんだ印刷機](https://ygms3208.github.io/equipment/solder-paste-printer/)でクリームはんだを印刷して、[SPI（はんだ印刷検査装置）](https://ygms3208.github.io/equipment/solder-paste-inspection/)で量と位置を測る。[チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)で部品を載せ、窒素雰囲気の[リフロー炉](https://ygms3208.github.io/equipment/reflow-oven/)で接合し、[AOI（自動光学検査装置）](https://ygms3208.github.io/equipment/automated-optical-inspection/)と[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)で、BGA（部品の裏に電極が並ぶパッケージ）のような外から見えない接合部まで確かめる。大型部品は[選択はんだ付け装置](https://ygms3208.github.io/equipment/selective-soldering-machine/)で付け、コネクタは[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)でプレスフィットする。そのあと[ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/equipment/resin-dispensing-system/)で防湿コーティングを塗り、[インサーキットテスタ](https://ygms3208.github.io/equipment/in-circuit-tester/)と[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)で検査し、[環境試験機](https://ygms3208.github.io/equipment/environmental-test-chamber/)の温度サイクルで初期不良を出し切る。
- 電動化ユニット：インバータ（組立）の制御基板とゲート駆動基板も同じ表面実装でつくる。パワーモジュール（SiC・IGBT）は、[ダイシングソー](https://ygms3208.github.io/equipment/dicing-saw/)でウェハをチップに切り分け、[ダイボンダ](https://ygms3208.github.io/equipment/die-bonder/)で絶縁基板に接合し、[ワイヤボンダ](https://ygms3208.github.io/equipment/wire-bonder/)でアルミ太線や銅クリップをつなぐ。[トランスファ成形機](https://ygms3208.github.io/equipment/transfer-molding-machine/)で封止し、[ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)で冷却器に接合したあと、[パワー半導体テスタ](https://ygms3208.github.io/equipment/power-semiconductor-tester/)で全数の電気特性を確かめる。
- 光学部品：ヘッドランプのLEDモジュールや、ADASカメラ（前方センシング）のイメージセンサ基板も表面実装でつくる。
- 着磁：[駆動モータ ロータ](https://ygms3208.github.io/parts/traction-motor-rotor/)に組み込んだ磁石を[着磁装置](https://ygms3208.github.io/equipment/magnetizer/)で磁化し、[着磁検査装置](https://ygms3208.github.io/equipment/magnetization-inspection-system/)で磁束を確かめる工程も、図鑑では電子に分けている。

## 舶用エンジン・発電設備での使われ方

舶用エンジンや発電設備でも、電子制御の機関の制御装置や、保護・切替を受け持つ装置の中身は、自動車と同じ表面実装の基板でできている。生産台数が少ないため多品種少量の実装ラインでつくり、振動・湿気・塩分に耐えるよう防湿コーティングを重視する。装置を組み上げる段階では、基板そのものより、センサや制御装置の取付け、配線と導通の確認が電子工程の中心になる。

- 発電機：[同期発電機 ブラシレス励磁機・AVR](https://ygms3208.github.io/parts/generator-brushless-exciter-avr/)では、電圧を一定に保つAVR（自動電圧調整器）の制御基板を実装して防湿コーティングを施す。回転する整流器には、ダイオードとサージを吸収する素子を決められたトルクで取り付け、遠心力でずれないよう配線を固定する。
- 遮断器・切替器：[データセンター用気中遮断器（ACB）](https://ygms3208.github.io/parts/air-circuit-breaker/)の電子式の引外し装置や、[データセンター用自動切替開閉器（ATS）](https://ygms3208.github.io/parts/automatic-transfer-switch/)の制御器は、チップマウンタで部品を実装し、インサーキットテスタで検査する。[データセンター用大容量UPS（インバータ盤・蓄電池盤）](https://ygms3208.github.io/parts/data-center-ups/)の制御基板とゲート駆動基板も表面実装でつくる。
- 機関の制御と配線：[発電機セット用高速ディーゼル機関（組立・試運転）](https://ygms3208.github.io/parts/genset-high-speed-diesel-engine/)では、機関制御装置と回転・温度・圧力のセンサを、[電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)で加工した電線でつなぎ、[導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)で確かめる。[ガスエンジン発電設備 組立・試験](https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/)では、気筒ごとの点火系とノッキングセンサを組み付け、[データセンター用発電機並列盤（同期・負荷分担）](https://ygms3208.github.io/parts/generator-paralleling-switchgear/)では、PLCにプログラムを書き込んで入力・出力を1点ずつ確かめる。

## 管理ポイントと典型的な不良

- はんだ印刷：はんだ付け不良の多くは印刷が原因といわれる。メタルマスクの開口と清掃、クリームはんだの保管（冷蔵・使用前の常温戻し・使用時間）を管理し、印刷したはんだの体積を全数測る。
- 部品の搭載：位置ずれ、極性の逆、欠品、部品の取り違えが起こる。部品リールのバーコードを照合し、搭載後の外観検査で確かめる。
- リフロー：加熱が足りないと溶け残りや濡れ不良、強すぎると部品の損傷や基板の反りが起こる。典型的な不良は、隣の電極とつながるブリッジ、未はんだ、内部の気泡（ボイド）、小さなチップ部品が立ち上がるチップ立ち、はんだボールである。
- 吸湿：部品のパッケージが湿気を吸ったままリフローすると、中の水分が膨張して割れることがある。防湿袋での保管と開封後の管理、必要に応じた乾燥（ベーキング）で防ぐ。
- 長期の信頼性：温度の上下を繰り返すと、部品と基板の伸び縮みの差ではんだ接合部にき裂が進む（熱疲労）。車載では、目安として-40℃〜125℃程度の温度サイクル試験で確かめる。
- 静電気と清浄度：静電気は半導体を壊すため、作業者と設備を接地する。フラックスの残りや汚れは、湿気の中で電極間に金属が析出する絶縁不良（マイグレーション）の原因になる。
- パワーモジュール：接合層のボイド率をX線透過検査装置や[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)で確かめ、ワイヤ接合部のはがれや熱抵抗のばらつきを管理する。

## EV・電動化で変わること

電動化で、車に載る電子部品の量は大きく増える。インバータ、DC-DCコンバータ、車載充電器、電池の電圧を監視する基板など、数百Vの高電圧を扱う電子が加わり、絶縁距離や部分放電（絶縁物の中の小さな放電）を考えた設計と検査が要る。パワー半導体はSiCへの移行で動作温度が上がるため、はんだから焼結銀接合への置き換え、銅ワイヤや銅クリップ、両面から冷やす構造が広がっている。

車の制御は、多数のECUを少数の高性能な統合ECUにまとめる方向へ進んでいる。部品はピン数が多く電極の間隔が細かいBGAが増え、外から見えない接合部を確かめるX線検査や、基板の2次元コードに部品ロット・温度プロファイル・検査結果を結び付けるトレーサビリティの重要性が高まっている。

## 参考

- JIS C 5603 プリント回路用語
- JIS Z 3282 はんだ—化学成分及び形状
- JIS Z 3284-1 ソルダペースト—第1部：種類及び品質分類

## 電子部品の実装（基板実装・SMT・はんだ付け）で使う設備

[チップマウンタ8](https://ygms3208.github.io/equipment/pick-and-place-machine/)[リフロー炉5](https://ygms3208.github.io/equipment/reflow-oven/)[機能試験装置3](https://ygms3208.github.io/equipment/functional-tester/)[導通検査装置3](https://ygms3208.github.io/equipment/continuity-tester/)[AOI（自動光学検査装置）3](https://ygms3208.github.io/equipment/automated-optical-inspection/)[ナットランナー2](https://ygms3208.github.io/equipment/nutrunner/)[電線切断圧着機2](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)[インサーキットテスタ2](https://ygms3208.github.io/equipment/in-circuit-tester/)[レーザ加工機1](https://ygms3208.github.io/equipment/laser-processing-machine/)[圧入機1](https://ygms3208.github.io/equipment/press-fit-machine/)[着磁装置1](https://ygms3208.github.io/equipment/magnetizer/)[はんだ印刷機1](https://ygms3208.github.io/equipment/solder-paste-printer/)[選択はんだ付け装置1](https://ygms3208.github.io/equipment/selective-soldering-machine/)[ディスペンサ（コーティング・ポッティング）1](https://ygms3208.github.io/equipment/resin-dispensing-system/)[ダイシングソー1](https://ygms3208.github.io/equipment/dicing-saw/)[ダイボンダ1](https://ygms3208.github.io/equipment/die-bonder/)[ワイヤボンダ1](https://ygms3208.github.io/equipment/wire-bonder/)[X線透過検査装置1](https://ygms3208.github.io/equipment/x-ray-inspection-system/)[超音波探傷装置1](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)[着磁検査装置1](https://ygms3208.github.io/equipment/magnetization-inspection-system/)[絶縁・耐圧試験器1](https://ygms3208.github.io/equipment/insulation-hipot-tester/)[SPI（はんだ印刷検査装置）1](https://ygms3208.github.io/equipment/solder-paste-inspection/)

## この図鑑での電子部品の実装（基板実装・SMT・はんだ付け）の工程

### 電動化ユニット5

[**駆動モータ ロータ**OP50着磁・検査磁石を着磁し、磁束を確認する。着磁装置](https://ygms3208.github.io/parts/traction-motor-rotor/#op50)[**パワーモジュール（SiC・IGBT）**OP10ダイシングウェハをチップに切り分ける。ダイシングソー](https://ygms3208.github.io/parts/power-module/#op10)[**パワーモジュール（SiC・IGBT）**OP20ダイボンドチップを絶縁基板に焼結銀やはんだで接合する。ダイボンダ](https://ygms3208.github.io/parts/power-module/#op20)[**パワーモジュール（SiC・IGBT）**OP30ワイヤボンド・クリップ接合アルミ太線や銅ワイヤ、銅クリップで電極をつなぐ。ワイヤボンダ](https://ygms3208.github.io/parts/power-module/#op30)[**インバータ（組立）**OP10制御基板実装制御・ドライバ基板を表面実装する（工程の詳細は電装系のECUを参照）。チップマウンタ、リフロー炉](https://ygms3208.github.io/parts/inverter/#op10)

### 電装・電子7

[**ECU（電子制御ユニット）**OP10基板受入・マーキング基板にレーザで2次元コードを刻む。レーザ加工機](https://ygms3208.github.io/parts/ecu/#op10)[**ECU（電子制御ユニット）**OP20はんだ印刷メタルマスクでクリームはんだを印刷する。はんだ印刷機](https://ygms3208.github.io/parts/ecu/#op20)[**ECU（電子制御ユニット）**OP30部品実装チップマウンタで電子部品を高速に載せる。チップマウンタ](https://ygms3208.github.io/parts/ecu/#op30)[**ECU（電子制御ユニット）**OP40リフロー炉ではんだを溶かして接合する。リフロー炉](https://ygms3208.github.io/parts/ecu/#op40)[**ECU（電子制御ユニット）**OP60挿入部品・プレスフィット大型部品を選択はんだで付け、コネクタをプレスフィットで圧入する。選択はんだ付け装置、圧入機](https://ygms3208.github.io/parts/ecu/#op60)[**ヘッドランプ**OP50LEDモジュール実装LEDを基板に実装する。チップマウンタ、リフロー炉](https://ygms3208.github.io/parts/headlamp/#op50)[**ADASカメラ（前方センシング）**OP20イメージャ基板実装イメージセンサを基板に実装する。チップマウンタ](https://ygms3208.github.io/parts/adas-camera/#op20)

### データセンター向け発電機セット2

[**発電機セット用高速ディーゼル機関（組立・試運転）**OP70機関制御装置・センサ・配線電子調速機（ガバナ）を兼ねた機関制御装置、回転・温度・圧力センサ、始動電動機、配線を取り付ける。電線切断圧着機](https://ygms3208.github.io/parts/genset-high-speed-diesel-engine/#op70)[**発電機セット組立（芯出し・連結）**OP70電気配線・制御盤取付け発電機の出力端子から発電機盤への主回路ケーブル、セット制御盤、始動用蓄電池、冷却水ヒータ、プレルーブポンプを配線する。電線切断圧着機](https://ygms3208.github.io/parts/genset-assembly-alignment/#op70)

### 同期発電機2

[**同期発電機 ブラシレス励磁機・AVR**OP50回転整流器の組立ハブにダイオードとサージを吸収するバリスタを取り付け、決まったトルクで締めて配線する。遠心力でずれないよう配線を固定する。ナットランナー](https://ygms3208.github.io/parts/generator-brushless-exciter-avr/#op50)[**同期発電機 ブラシレス励磁機・AVR**OP80AVRの基板実装AVRの制御基板に部品を実装してはんだ付けし、振動と湿気に耐えるよう防湿コーティングを施す。チップマウンタ、リフロー炉、ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/parts/generator-brushless-exciter-avr/#op80)

### データセンター向け電気・制御系5

[**データセンター用気中遮断器（ACB）**OP50引外し装置の製作電流を測る変流器と電子回路で、長限時・短限時・瞬時・地絡の引外し特性を持つ電子式の引外し装置をつくる。チップマウンタ](https://ygms3208.github.io/parts/air-circuit-breaker/#op50)[**データセンター用自動切替開閉器（ATS）**OP50制御器の製作両電源の電圧・周波数を監視し、停電判定、発電機への起動指令、切替・復帰までの待ち時間を受け持つ制御器をつくる。チップマウンタ](https://ygms3208.github.io/parts/automatic-transfer-switch/#op50)[**データセンター用発電機並列盤（同期・負荷分担）**OP50PLCプログラムの書込み・入出力確認PLCに制御プログラムを書き込み、入力・出力を1点ずつ動かして割付けを確かめる。—](https://ygms3208.github.io/parts/generator-paralleling-switchgear/#op50)[**データセンター用発電機並列盤（同期・負荷分担）**OP90監視システムとの通信試験中央監視装置へ運転状態・計測値・警報を送る通信を確かめる。—](https://ygms3208.github.io/parts/generator-paralleling-switchgear/#op90)[**データセンター用大容量UPS（インバータ盤・蓄電池盤）**OP20制御基板の製作制御基板とゲート駆動基板を表面実装でつくる（工程の詳細は電装系のECUを参照）。チップマウンタ、リフロー炉](https://ygms3208.github.io/parts/data-center-ups/#op20)

### ガスタービン・ガスエンジン発電2

[**ガスエンジン発電設備 組立・試験**OP30点火系の組付け各気筒に点火プラグと点火コイルを付け、点火時期を制御する点火制御装置と配線する。プラグは高温・高圧で電極が減るため、イリジウムや白金の電極を使う産業用を定期的に交換する。ナットランナー](https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/#op30)[**ガスエンジン発電設備 組立・試験**OP40ノッキング・燃焼監視の組付け気筒ごとにノッキングセンサ（加速度センサ）や燃焼圧センサを付ける。制御装置が気筒ごとに点火時期や燃料量を調整し、ノッキング（異常燃焼）と失火の間の範囲で運転できるようにする。—](https://ygms3208.github.io/parts/gas-engine-genset-assembly-testing/#op40)

---
出典：製造工程図鑑「電子部品の実装（基板実装・SMT・はんだ付け）」https://ygms3208.github.io/methods/electronics-assembly/（更新 2026-10-19、CC BY-NC 4.0）
