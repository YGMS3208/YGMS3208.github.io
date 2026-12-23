---
title: "プレス加工とは｜種類・工程と部品の例を図解｜製造工程図鑑"
url: https://ygms3208.github.io/methods/stamping/
description: "プレス加工とは、プレス機械で上下一対の金型を押し付け、鋼板やアルミ板などの板材を打ち抜き・曲げ・絞りによって目的の形にする加工法である。同じ形を短い時間で大量につくれるため、車体パネルや骨格部品の多くがこの方法でつくられる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# プレス加工

プレス加工とは、プレス機械で上下一対の金型を押し付け、鋼板やアルミ板などの板材を打ち抜き・曲げ・絞りによって目的の形にする加工法である。同じ形を短い時間で大量につくれるため、車体パネルや骨格部品の多くがこの方法でつくられる。

- 工程：42
- 部品：31
- 設備：22

## 仕組み

プレス加工は、上型と下型の間に板をはさみ、板を切ったり変形させたりする。基本は3つで、「せん断（打抜き・穴抜き）」は刃の役割をする型で板を切り離し、「曲げ」は板を折り曲げ、「絞り」は平らな板を型に引き込んで車体パネルのような立体形状にする。

車体パネルは、1枚の板を複数の工程で順に成形する。この図鑑の[プレス工場](https://ygms3208.github.io/parts/press-shop/)の例では、ブランキング（コイル材から外形を打ち抜く）→絞り成形→トリム・ピアス（余肉の切り落としと穴抜き）→フランジ・リストライク（縁曲げと形状修正）と進む。絞りでは、しわ押さえで板の周囲を拘束し、しわと割れが出ないように板の流れ込みを調整する。

板は型から外すと、弾性によって少し元に戻る（スプリングバック）。強度の高い鋼板ほど戻りが大きいため、戻る量を見込んで金型の形を補正する。

## 主な種類と違い

| 種類 | 原理・型 | 向いている部品 | 特徴 |
|---|---|---|---|
| [タンデムプレスライン](https://ygms3208.github.io/equipment/tandem-press-line/) | 複数台のプレスを並べ、工程ごとに1台で成形し、ロボットなどで次へ運ぶ | [アルミ外板（フード・ドア）](https://ygms3208.github.io/parts/aluminum-closure-panels/)、車体の大物外板 | 大きな部品に向き、工程ごとに型を調整しやすい |
| [トランスファープレス](https://ygms3208.github.io/equipment/transfer-press/) | 1台の大型プレスに複数工程の型を並べ、部品を送りながら連続成形する | [超ハイテン骨格部品（冷間プレス）](https://ygms3208.github.io/parts/cold-stamped-uhss-parts/)、[ロアアーム（鋼板プレス）](https://ygms3208.github.io/parts/stamped-lower-control-arm/)、[サスペンションメンバ（サブフレーム）](https://ygms3208.github.io/parts/subframe/) | 中型部品を高い生産性で成形できる |
| [順送プレス](https://ygms3208.github.io/equipment/progressive-die-press/)（[高速プレス](https://ygms3208.github.io/equipment/high-speed-press/)） | コイル材を送りながら、1つの型の中で打抜き・曲げを順に行う | [駆動モータ ステータ](https://ygms3208.github.io/parts/traction-motor-stator/)、[駆動モータ ロータ](https://ygms3208.github.io/parts/traction-motor-rotor/)、[コネクタ（端子・ハウジング）](https://ygms3208.github.io/parts/connector/) | 小物を目安として毎分数百回の速さで連続生産できる |
| ファインブランキング | 板を強く押さえ、上下の刃のすき間を極めて小さくして打ち抜く | [CVTスチールベルト](https://ygms3208.github.io/parts/cvt-steel-belt/)（エレメント）、[シート](https://ygms3208.github.io/parts/seat/)（リクライナ部品） | 切り口がほぼ全面平滑になり、打ち抜いたまま機能面に使える |
| ホットスタンプ | 加熱した鋼板を水冷した金型で成形し、同時に焼入れする | [ホットスタンプ部品（Bピラー等）](https://ygms3208.github.io/parts/hot-stamped-parts/) | 焼入れ後に1,500MPa級の強度が得られ、スプリングバックも小さい。加熱炉が必要で、成形時間は冷間プレスより長い |

## 自動車部品での使われ方

- 車体：プレス工場でドアやフードなどの外板と、内側のインナーパネルを成形する。衝突安全を担う骨格には、ホットスタンプ部品（Bピラー等）や超ハイテン骨格部品（冷間プレス）を使う（ハイテンは引張強さを高めた高張力鋼板）。軽量化のためにアルミ外板（フード・ドア）も使われる。
- シャシー：ロアアーム（鋼板プレス）やサスペンションメンバ（サブフレーム）は、熱延ハイテンをプレス成形して溶接で組み立てる。[ブレーキパッド](https://ygms3208.github.io/parts/brake-pad/)のバックプレートも打抜き部品である。
- 駆動系：CVTスチールベルトのエレメントをファインブランキングで打ち抜く。[トルクコンバータ](https://ygms3208.github.io/parts/torque-converter/)のシェルとブレードもプレス成形品である。
- 電動化ユニット・電装：駆動モータ ステータと駆動モータ ロータの電磁鋼板コア、コネクタ（端子・ハウジング）の端子を高速プレスでつくる。
- 内装：シートのフレームやリクライナ部品、[シートベルト](https://ygms3208.github.io/parts/seat-belt/)のリトラクタ部品。
- [焼結部品](https://ygms3208.github.io/parts/sintered-parts/)：焼結後に再び圧縮して寸法を整えるサイジングにもプレスを使う。

## 管理ポイントと典型的な不良

- 割れ：絞りで板が伸びきって破断する不良。しわ押さえ力、潤滑、ブランク形状で調整する。
- しわ：板が余って波打つ不良。しわ押さえ力が低いと出やすく、割れとは相反する関係にある。
- スプリングバック・面ひずみ：型から外した後の形状の戻りと、外板のわずかなへこみやうねり。外板では見た目の品質に直結するため、専用の検査で確認する。
- バリ・かえり：せん断の切り口にできる突起や反り。刃先の摩耗と、上下の刃のすき間（クリアランス）を管理する。
- 打痕：型と板の間に入った異物が押し付けられてできるへこみ。アルミ板ではアルミ粉が原因になりやすく、洗浄と型の清掃が重要である。
- 寸法・穴位置のずれ：型の位置決めとリストライクで寸法を出し、[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)や測定で確認する。

## EV・電動化で変わること

駆動モータ ステータと駆動モータ ロータのコアは、厚さが目安として0.2〜0.3mm程度の電磁鋼板を高速プレスの順送金型で打ち抜き、型の中でかしめて積み重ねるか、接着して積層する。打抜きによるひずみやバリはモータの鉄損（鉄心で熱として失われるエネルギー）を増やすため、型の精度と刃先の管理が重要になる。

車体では、重い電池を守る骨格の強化と軽量化が同時に求められ、ホットスタンプや超ハイテンの冷間プレスの重要性が増している。一方で、[一体鋳造アンダーボディ（ギガキャスト）](https://ygms3208.github.io/parts/gigacast-underbody/)のように、複数のプレス部品を1つの鋳物に置き換える動きもある。

## 参考

- JIS B 0111 プレス機械―用語
- JIS G 3135 自動車用加工性冷間圧延高張力鋼板及び鋼帯

## プレス加工で使う設備

[プレスブレーキ（曲げ加工機）8](https://ygms3208.github.io/equipment/press-brake/)[レーザ加工機7](https://ygms3208.github.io/equipment/laser-processing-machine/)[プレス金型7](https://ygms3208.github.io/equipment/stamping-die/)[トランスファープレス6](https://ygms3208.github.io/equipment/transfer-press/)[ベンディングロール（板曲げロール）6](https://ygms3208.github.io/equipment/plate-bending-roll/)[高速プレス5](https://ygms3208.github.io/equipment/high-speed-press/)[画像検査装置5](https://ygms3208.github.io/equipment/vision-inspection-system/)[タレットパンチプレス5](https://ygms3208.github.io/equipment/turret-punch-press/)[ブランキングライン4](https://ygms3208.github.io/equipment/blanking-line/)[タンデムプレスライン4](https://ygms3208.github.io/equipment/tandem-press-line/)[順送プレス4](https://ygms3208.github.io/equipment/progressive-die-press/)[ファインブランキングプレス3](https://ygms3208.github.io/equipment/fine-blanking-press/)[粉体塗装設備3](https://ygms3208.github.io/equipment/powder-coating-line/)[サーボプレス2](https://ygms3208.github.io/equipment/servo-press/)[洗浄機2](https://ygms3208.github.io/equipment/parts-washer/)[ブスバー加工機2](https://ygms3208.github.io/equipment/busbar-processing-machine/)[プラズマ・ガス切断機2](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)[フィン成形機1](https://ygms3208.github.io/equipment/fin-forming-machine/)[ホットスタンプライン1](https://ygms3208.github.io/equipment/hot-stamping-line/)[粉末成形プレス1](https://ygms3208.github.io/equipment/powder-compacting-press/)[レーザ溶接機1](https://ygms3208.github.io/equipment/laser-welding-machine/)[非接触3D測定機1](https://ygms3208.github.io/equipment/optical-3d-scanner/)

## この図鑑でのプレス加工の工程

### 完成車工場4

[**プレス工場**OP20ブランキングコイルをアンコイラで巻き戻し、レベラで平坦化して所定形状のブランクに打ち抜く。金型レスのレーザブランキングも普及している。ブランキングライン、レーザ加工機、洗浄機](https://ygms3208.github.io/parts/press-shop/#op20)[**プレス工場**OP30絞り成形（ドロー）第1工程。ブランクをしわ押さえ（クッション）で拘束しながら立体形状に絞る。成形性の9割がこの工程で決まる。タンデムプレスライン、トランスファープレス、プレス金型](https://ygms3208.github.io/parts/press-shop/#op30)[**プレス工場**OP40トリム・ピアス第2〜3工程。余肉を切り落とし、穴を抜く。斜め方向の穴はカム機構付き金型で加工する。タンデムプレスライン](https://ygms3208.github.io/parts/press-shop/#op40)[**プレス工場**OP50フランジ・リストライク最終工程。縁を曲げてフランジを立て、形状を修正（リストライク）して寸法を出す。スプリングバックを金型で見込む。タンデムプレスライン](https://ygms3208.github.io/parts/press-shop/#op50)

### ボディ部品6

[**ホットスタンプ部品（Bピラー等）**OP10ブランキングコイルから外形ブランクを打ち抜く。部位ごとに板厚・強度を変えたテーラードブランクを使う場合もある。ブランキングライン、レーザ溶接機](https://ygms3208.github.io/parts/hot-stamped-parts/#op10)[**ホットスタンプ部品（Bピラー等）**OP30成形・型内焼入れ（ダイクエンチ）炉から数秒で搬送し、水冷金型で成形しながら保持してマルテンサイト化させる。ホットスタンプライン](https://ygms3208.github.io/parts/hot-stamped-parts/#op30)[**超ハイテン骨格部品（冷間プレス）**OP10ブランキングコイルからブランクを打ち抜く。ブランキングライン](https://ygms3208.github.io/parts/cold-stamped-uhss-parts/#op10)[**超ハイテン骨格部品（冷間プレス）**OP20トランスファ成形絞り・曲げ・トリム・ピアス・リストライクを1台のプレスで連続成形する。トランスファープレス、サーボプレス](https://ygms3208.github.io/parts/cold-stamped-uhss-parts/#op20)[**アルミ外板（フード・ドア）**OP10ブランキング・洗浄アルミコイルからブランクを打ち抜き、洗浄する。アルミ粉は打痕の原因になるため管理が厳しい。ブランキングライン、洗浄機](https://ygms3208.github.io/parts/aluminum-closure-panels/#op10)[**アルミ外板（フード・ドア）**OP20プレス成形（アウター・インナー）タンデムラインでアウターとインナーを成形する。タンデムプレスライン](https://ygms3208.github.io/parts/aluminum-closure-panels/#op20)

### 駆動系2

[**CVTスチールベルト**OP10エレメント打抜き板厚1.5〜2mmの鋼板からエレメントを精密打抜きする。せん断面が破断面なしで全面平滑になる。ファインブランキングプレス](https://ygms3208.github.io/parts/cvt-steel-belt/#op10)[**トルクコンバータ**OP10シェル・ブレードのプレスインペラ・タービンのシェルとブレードをプレス成形する。トランスファープレス、順送プレス](https://ygms3208.github.io/parts/torque-converter/#op10)

### シャシー3

[**ロアアーム（鋼板プレス）**OP10ブランキング・プレス成形熱延ハイテンを打ち抜き、トランスファプレスで成形する。トランスファープレス](https://ygms3208.github.io/parts/stamped-lower-control-arm/#op10)[**サスペンションメンバ（サブフレーム）**OP10プレス成形構成部品をトランスファ・タンデムでプレスする。トランスファープレス](https://ygms3208.github.io/parts/subframe/#op10)[**ブレーキパッド**OP10バックプレート打抜き鋼板からバックプレートを打ち抜く。順送プレス、ファインブランキングプレス](https://ygms3208.github.io/parts/brake-pad/#op10)

### 電動化ユニット2

[**駆動モータ ステータ**OP10電磁鋼板打抜き・積層高速プレスの順送金型で薄い電磁鋼板を打ち抜き、型内でかしめ積層または接着積層する。高速プレス、プレス金型](https://ygms3208.github.io/parts/traction-motor-stator/#op10)[**駆動モータ ロータ**OP10コア打抜き・積層高速プレスで打ち抜き、積層する。高速プレス、プレス金型](https://ygms3208.github.io/parts/traction-motor-rotor/#op10)

### 電装・電子1

[**コネクタ（端子・ハウジング）**OP10端子プレス高速順送プレスで端子を打ち抜き・曲げる。高速プレス、プレス金型](https://ygms3208.github.io/parts/connector/#op10)

### 内装・安全部品3

[**シート**OP10フレーム部品プレスサイドフレーム・ブラケットをプレスで成形する。順送プレス、トランスファープレス](https://ygms3208.github.io/parts/seat/#op10)[**シート**OP40リクライナ・スライドレール歯を持つリクライナ部品をファインブランキングで打ち抜く。ファインブランキングプレス](https://ygms3208.github.io/parts/seat/#op40)[**シートベルト**OP30リトラクタ部品フレームやロック部品をプレスでつくり、ぜんまいばねを成形する。順送プレス](https://ygms3208.github.io/parts/seat-belt/#op30)

### 締結・共通部品1

[**焼結部品**OP40サイジング再圧縮して寸法を整える。粉末成形プレス](https://ygms3208.github.io/parts/sintered-parts/#op40)

### 舶用4ストローク中速機関1

[**中速機関主軸受メタル**OP30半円形への曲げ成形帯板を所定の長さに切り、型で半円形に曲げる。サーボプレス](https://ygms3208.github.io/parts/medium-speed-engine-main-bearing/#op30)

### 大型過給機・燃料噴射・排ガス処理2

[**舶用SCR脱硝装置（反応器・触媒）**OP40鋼板の切断・曲げ反応器の外板、補強材、フランジを鋼板から切り出し、曲げ加工する。プラズマ・ガス切断機、レーザ加工機、プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/parts/marine-scr-denox-system/#op40)[**舶用排ガススクラバ（SOx洗浄塔）**OP20切断・板曲げ板を切断し、ベンディングロールで円筒や円すいに曲げる。プラズマ・ガス切断機、レーザ加工機、ベンディングロール（板曲げロール）](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/#op20)

### データセンター向け発電機セット5

[**発電機セット用大型ラジエータ**OP10フィン成形薄い銅・アルミの帯板をロールで波形（コルゲート）に成形してルーバを切り起こす。丸管を使う形では、薄板に穴とカラー（つば）をプレスで付けたプレートフィンを使う。フィン成形機、高速プレス](https://ygms3208.github.io/parts/genset-radiator/#op10)[**発電機セット防音パッケージ（エンクロージャ）**OP10板金の切断・穴あけ鋼板をタレットパンチやレーザで切り抜き、ルーバ、点検口、配管・配線の穴をあける。タレットパンチプレス、レーザ加工機](https://ygms3208.github.io/parts/genset-acoustic-enclosure/#op10)[**発電機セット防音パッケージ（エンクロージャ）**OP20曲げパネルの縁、補強リブ、扉枠をプレスブレーキで曲げる。プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/parts/genset-acoustic-enclosure/#op20)[**発電機セット燃料デイタンク（小出槽）**OP20曲げ胴板をプレスブレーキで曲げて箱形にする。円筒形のタンクはベンディングロールで巻く。プレスブレーキ（曲げ加工機）、ベンディングロール（板曲げロール）](https://ygms3208.github.io/parts/genset-fuel-day-tank/#op20)[**発電機セット排気系（サイレンサ・伸縮継手）**OP20ロール曲げ胴板をベンディングロールで円筒に巻く。ベンディングロール（板曲げロール）](https://ygms3208.github.io/parts/genset-exhaust-silencer/#op20)

### 同期発電機3

[**同期発電機 固定子フレーム**OP20外板の曲げ円筒形のフレームは外板をロールで丸め、箱形のフレームは外板や端子箱の板をプレスブレーキで折り曲げる。ベンディングロール（板曲げロール）、プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/parts/generator-stator-frame/#op20)[**同期発電機 固定子鉄心**OP20打抜き外径が小さいものは全周を一度に抜く複合型を使い、大きいものは円板を回しながらスロットを1つずつ抜くノッチングを使う。コイル幅を超える大きな鉄心は扇形のセグメントに分けて抜く。プレス金型、高速プレス、レーザ加工機](https://ygms3208.github.io/parts/generator-stator-core/#op20)[**同期発電機 突極形回転子**OP10磁極鉄板の打抜き継鉄と4つの磁極を一体にした十字形に近い鉄板、または磁極だけの鉄板を打ち抜く。磁極の先端にはダンパバーを通す穴も一緒に抜く。プレス金型、レーザ加工機](https://ygms3208.github.io/parts/generator-salient-pole-rotor/#op10)

### データセンター向け電気・制御系8

[**データセンター用低圧配電盤（発電機盤・閉鎖形）**OP10板金の切断・穴あけ鋼板をタレットパンチやレーザで切り抜き、遮断器・計器・換気口・ケーブル引込みの穴をあける。タレットパンチプレス、レーザ加工機](https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/#op10)[**データセンター用低圧配電盤（発電機盤・閉鎖形）**OP20曲げ側板・扉・天板・取付板をプレスブレーキで曲げる。扉は反りを抑えるため縁を折り返す。プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/#op20)[**データセンター用低圧配電盤（発電機盤・閉鎖形）**OP50ブスバー加工銅の帯板を切断・穴あけ・曲げし、角の面取りとバリ取りをする。ブスバー加工機](https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/#op50)[**データセンター用高圧配電盤（メタルクラッド形）**OP10筐体板金隔壁、扉、放圧板を含む多数の板金部品を切断・曲げする。タレットパンチプレス、プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/#op10)[**データセンター用高圧配電盤（メタルクラッド形）**OP40ブスバー加工・絶縁被覆銅ブスバーを切断・穴あけ・曲げし、角を丸めてから、エポキシ粉体の流動浸漬などで絶縁被覆する。ブスバー加工機、粉体塗装設備](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/#op40)[**データセンター用発電機並列盤（同期・負荷分担）**OP10筐体の製作低圧配電盤と同じく、板金の切断・曲げ・溶接・塗装で筐体をつくる。タレットパンチプレス、プレスブレーキ（曲げ加工機）、粉体塗装設備](https://ygms3208.github.io/parts/generator-paralleling-switchgear/#op10)[**データセンター用大容量UPS（インバータ盤・蓄電池盤）**OP50盤筐体の製作低圧配電盤と同じく、板金の切断・曲げ・溶接・塗装で筐体をつくる。冷却風の通り道とフィルタを組み込む。タレットパンチプレス、プレスブレーキ（曲げ加工機）、粉体塗装設備](https://ygms3208.github.io/parts/data-center-ups/#op50)[**データセンター用主燃料タンク・移送ポンプユニット**OP20胴板のロール曲げ胴板をベンディングロールで直径2〜3m級の円筒に巻く。ベンディングロール（板曲げロール）](https://ygms3208.github.io/parts/data-center-main-fuel-tank/#op20)

### ガスタービン・ガスエンジン発電1

[**ガスタービン 燃焼器（ライナ・尾筒）**OP20成形ライナは板を丸めて継ぎ目を溶接し、拡管やへら絞りで円すい部をつくる。尾筒（トランジションピース）は丸から扇形へ形が変わるため、左右2つ割りをプレスで成形して合わせることが多い。ベンディングロール（板曲げロール）、プレス金型](https://ygms3208.github.io/parts/gas-turbine-combustor/#op20)

---
出典：製造工程図鑑「プレス加工」https://ygms3208.github.io/methods/stamping/（更新 2026-10-19、CC BY-NC 4.0）
