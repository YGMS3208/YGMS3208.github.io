---
title: "樹脂成形・成形加工とは｜種類・工程と部品の例を図解｜製造工程図鑑"
url: https://ygms3208.github.io/methods/molding/
description: "樹脂成形・成形加工とは、樹脂・ゴム・ガラス・金属粉末などの材料を熱や圧力で型に沿わせ、その形のまま固めて部品をつくる加工の総称である。自動車ではバンパーや内装部品、ランプ、タイヤ、ガラス、焼結部品などに使われる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 樹脂成形・成形加工

樹脂成形・成形加工とは、樹脂・ゴム・ガラス・金属粉末などの材料を熱や圧力で型に沿わせ、その形のまま固めて部品をつくる加工の総称である。自動車ではバンパーや内装部品、ランプ、タイヤ、ガラス、焼結部品などに使われる。

- 工程：38
- 部品：27
- 設備：27

## 仕組み

成形は、材料を流れる・変形できる状態にして型の形を写し取り、そのまま固める加工である。固め方は材料で異なる。熱可塑性樹脂（加熱すると軟らかくなり、冷やすと固まる樹脂。PPやポリカーボネートなど）は、溶かして型に流し込み、冷やして固める。熱硬化性樹脂（加熱で化学反応が進んで硬くなる樹脂）とゴムは、型の中で加熱して反応させる。ゴムを硫黄などで橋かけして弾性を持たせる反応を加硫という。ウレタンは2液を混ぜて型の中で発泡させ、金属粉末は金型で圧縮した後、融点より低い温度で加熱して粉同士を結合させる（焼結）。ガラスは600℃以上に加熱して軟らかくし、曲げる。

どの方法でも、型の中での材料の流れ方と冷え方、または反応の進み方が品質を決める。流れが合流する部分や、肉厚の差による冷え方の違いが、外観不良や寸法のばらつきの原因になる。

## 主な種類と違い

| 種類 | 原理 | 向いている部品 | 特徴 |
|---|---|---|---|
| 射出成形 | 溶かした樹脂を高圧で金型に射出し、冷やして取り出す | [バンパー](https://ygms3208.github.io/parts/bumper/)、[インストルメントパネル](https://ygms3208.github.io/parts/instrument-panel/)、[ヘッドランプ](https://ygms3208.github.io/parts/headlamp/)、[コネクタ（端子・ハウジング）](https://ygms3208.github.io/parts/connector/) | 複雑な形を短いサイクルで量産できる。金型の費用は大きい |
| 押出成形 | 材料を口金（ダイ）から連続して押し出す | [ウェザーストリップ](https://ygms3208.github.io/parts/weatherstrip/)、[タイヤ](https://ygms3208.github.io/parts/tire/)、[排気系・触媒コンバータ](https://ygms3208.github.io/parts/catalytic-converter/) | 一定断面の長い形に向く |
| ブロー成形 | 筒状の材料（パリソン）を金型で挟み、空気で膨らませる | [樹脂燃料タンク](https://ygms3208.github.io/parts/plastic-fuel-tank/) | 中空品を一体でつくれる。多層化でバリア性を持たせる |
| 発泡・表皮成形 | 2液を型内で発泡させる、または粉末や[シート](https://ygms3208.github.io/parts/seat/)で表皮をつくる | シート、インストルメントパネル、[ドアトリム](https://ygms3208.github.io/parts/door-trim/) | クッション性や触感、意匠を出せる |
| 加硫成形 | ゴムを金型内で加熱・加圧して加硫する | タイヤ、ウェザーストリップ | 形と弾性を同時につくる |
| トランスファ成形・ポッティング | 熱硬化性樹脂を型に押し込む、または流し込んで硬化させる | [パワーモジュール（SiC・IGBT）](https://ygms3208.github.io/parts/power-module/)、[インバータ（組立）](https://ygms3208.github.io/parts/inverter/) | 電子部品を封止し、絶縁と防湿を確保する |
| 圧粉成形・焼結 | 金属粉を金型で圧縮し、融点より低い温度で焼き固める | [焼結部品](https://ygms3208.github.io/parts/sintered-parts/)、[ショックアブソーバ](https://ygms3208.github.io/parts/shock-absorber/) | 材料の無駄と切削を減らせる。内部に空孔が残る |

## 自動車部品での使われ方

- 外装・内装：バンパーは大型[射出成形機](https://ygms3208.github.io/equipment/injection-molding-machine/)で成形し、ホットランナ（金型内で樹脂を溶けたまま保つ流路）の多点ゲートで流れを制御する。インストルメントパネルは、基材の射出成形、パウダースラッシュまたは真空成形による表皮、両者の間のウレタン発泡でつくる。
- 灯火：ヘッドランプのアウターレンズはポリカーボネートを射出成形し、光学面の転写性が重要になる。
- 燃料系：樹脂燃料タンクは6層のパリソンを押し出してブロー成形する。
- ゴム：タイヤは部材を貼り合わせたグリーンタイヤを金型に入れ、ブラダで内側から加圧しながら170℃前後で加硫する。ウェザーストリップは異なるゴムを1つの断面に押し出し、連続で加硫する。
- ガラス：[フロントウインドシールド（合わせガラス）](https://ygms3208.github.io/parts/windshield/)は2枚を重ねて加熱して曲げる。[サイド・リアガラス（強化ガラス）](https://ygms3208.github.io/parts/side-and-rear-glass/)は曲げた後にエアで急冷して強化する。
- 粉末：焼結部品は圧粉成形と焼結でつくる。

## 管理ポイントと典型的な不良

- ショートショット：樹脂が型の隅まで届かず欠ける。樹脂温度、射出速度・圧力、金型温度を管理する。
- ヒケ・ボイド：厚い部分が冷えて縮み、表面がへこむ（ヒケ）か内部に空洞ができる（ボイド）。保圧（射出後も圧力をかけ続けること）と肉厚の設計で防ぐ。
- ウェルドライン：流れの合流部に線状の跡が残り、強度も下がりやすい。ゲート位置を工夫して目立たない場所へ移す。
- そり：冷え方の差や、ガラス繊維の向きによる収縮の差で変形する。金型温度と冷却時間を管理する。
- 乾燥不足：吸湿しやすい樹脂（ポリカーボネートやPAなど）は、乾燥が足りないと銀条（シルバーストリーク）や強度低下が起こる。
- 加硫・発泡の不良：加硫の過不足はゴムの物性を変え、発泡では2液の配合比と温度が密度と硬さを左右する。

## EV・電動化で変わること

電動化ユニットでは、成形が電気の絶縁と熱の管理を担う場面が増える。パワーモジュール（SiC・IGBT）はトランスファモールドまたはゲルで封止し、インバータ（組立）は樹脂のポッティングで絶縁と防水を確保する。高電圧部品の成形品では、絶縁性、耐熱性、熱の逃がしやすさが材料選びの重要な条件になる。一方、樹脂燃料タンクは、電池だけで走る電気自動車では使われない。

## 参考

- JIS K 6900 プラスチック—用語
- JIS K 6200 ゴム—用語
- JIS Z 2500 粉末冶金用語

## 樹脂成形・成形加工で使う設備

[射出成形機10](https://ygms3208.github.io/equipment/injection-molding-machine/)[押出成形機4](https://ygms3208.github.io/equipment/extruder/)[熱成形プレス4](https://ygms3208.github.io/equipment/compression-molding-press/)[ロール成形機2](https://ygms3208.github.io/equipment/roll-forming-machine/)[粉末成形プレス2](https://ygms3208.github.io/equipment/powder-compacting-press/)[加硫装置2](https://ygms3208.github.io/equipment/vulcanizing-equipment/)[ウレタン発泡機2](https://ygms3208.github.io/equipment/polyurethane-foaming-machine/)[表皮成形機（スラッシュ・真空成形）2](https://ygms3208.github.io/equipment/skin-forming-machine/)[ガラス曲げ・強化炉2](https://ygms3208.github.io/equipment/glass-bending-tempering-furnace/)[エポキシ注形設備（真空注形・APG）2](https://ygms3208.github.io/equipment/epoxy-casting-equipment/)[引抜き・造管機1](https://ygms3208.github.io/equipment/tube-drawing-machine/)[熱硬化炉1](https://ygms3208.github.io/equipment/post-curing-oven/)[焼結炉1](https://ygms3208.github.io/equipment/sintering-furnace/)[レーザ溶接機1](https://ygms3208.github.io/equipment/laser-welding-machine/)[ブロー成形機1](https://ygms3208.github.io/equipment/blow-molding-machine/)[カレンダー装置1](https://ygms3208.github.io/equipment/rubber-calender/)[タイヤ成形機1](https://ygms3208.github.io/equipment/tire-building-machine/)[ビード成形機1](https://ygms3208.github.io/equipment/bead-winding-machine/)[タイヤ加硫機1](https://ygms3208.github.io/equipment/tire-curing-press/)[トランスファ成形機1](https://ygms3208.github.io/equipment/transfer-molding-machine/)[超音波カッタ・ウォータジェット1](https://ygms3208.github.io/equipment/ultrasonic-waterjet-cutter/)[ハンドリングロボット1](https://ygms3208.github.io/equipment/material-handling-robot/)[自動裁断機1](https://ygms3208.github.io/equipment/automatic-cutting-machine/)[ディスペンサ（コーティング・ポッティング）1](https://ygms3208.github.io/equipment/resin-dispensing-system/)[画像検査装置1](https://ygms3208.github.io/equipment/vision-inspection-system/)[X線透過検査装置1](https://ygms3208.github.io/equipment/x-ray-inspection-system/)[絶縁・耐圧試験器1](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

## この図鑑での樹脂成形・成形加工の工程

### ボディ部品1

[**樹脂燃料タンク**OP10多層ブロー成形6層パリソンを押し出し、金型で挟んで空気を吹き込み成形する。ブロー成形機](https://ygms3208.github.io/parts/plastic-fuel-tank/#op10)

### エンジン1

[**排気系・触媒コンバータ**OP10担体の押出成形セラミックの坏土をハニカム形状（1平方インチあたり600セル級）に押し出す。押出成形機](https://ygms3208.github.io/parts/catalytic-converter/#op10)

### シャシー2

[**ショックアブソーバ**OP30ピストン・バルブ部品ピストンやバルブシートを粉末冶金（焼結）でつくる。粉末成形プレス、焼結炉](https://ygms3208.github.io/parts/shock-absorber/#op30)[**ブレーキパッド**OP30予備成形・熱成形混合材を予備成形し、バックプレートと合わせて150〜180℃で加圧成形する。熱成形プレス](https://ygms3208.github.io/parts/brake-pad/#op30)

### 電動化ユニット2

[**パワーモジュール（SiC・IGBT）**OP40封止トランスファモールドまたはゲルで封止する。トランスファ成形機](https://ygms3208.github.io/parts/power-module/#op40)[**インバータ（組立）**OP40ポッティング・シール絶縁と防水のため樹脂で充填し、ケースをシールする。ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/parts/inverter/#op40)

### 電装・電子3

[**ヘッドランプ**OP10アウターレンズ成形ポリカーボネートを射出成形する。光学面の転写性が重要。射出成形機](https://ygms3208.github.io/parts/headlamp/#op10)[**ヘッドランプ**OP30ハウジング・エクステンション成形内部部品を射出成形する。射出成形機](https://ygms3208.github.io/parts/headlamp/#op30)[**コネクタ（端子・ハウジング）**OP30ハウジング成形樹脂ハウジングを射出成形する。射出成形機](https://ygms3208.github.io/parts/connector/#op30)

### 内装・安全部品7

[**シート**OP60ウレタン発泡成形2液を混合して金型に注入し、発泡・硬化させてパッドをつくる。ウレタン発泡機](https://ygms3208.github.io/parts/seat/#op60)[**インストルメントパネル**OP10基材成形大型の射出成形機で基材を成形する。射出成形機](https://ygms3208.github.io/parts/instrument-panel/#op10)[**インストルメントパネル**OP20表皮成形パウダースラッシュまたは真空成形で表皮をつくる。表皮成形機（スラッシュ・真空成形）](https://ygms3208.github.io/parts/instrument-panel/#op20)[**インストルメントパネル**OP30発泡表皮と基材の間にウレタンを発泡させて一体化する。ウレタン発泡機](https://ygms3208.github.io/parts/instrument-panel/#op30)[**ドアトリム**OP10基材成形射出成形または木質・繊維ボードのプレス成形でつくる。射出成形機](https://ygms3208.github.io/parts/door-trim/#op10)[**ドアトリム**OP20表皮貼り真空成形や表皮インサート成形で表皮を一体化する。表皮成形機（スラッシュ・真空成形）](https://ygms3208.github.io/parts/door-trim/#op20)[**ドアトリム**OP30巻込み・トリミング表皮の端を巻き込み、余りを切る。超音波カッタ・ウォータジェット](https://ygms3208.github.io/parts/door-trim/#op30)

### 外装・ガラス7

[**バンパー**OP10射出成形大型射出成形機で成形する。ホットランナの多点ゲートで流れを制御する。射出成形機、ハンドリングロボット](https://ygms3208.github.io/parts/bumper/#op10)[**フロントウインドシールド（合わせガラス）**OP40曲げ（ペア曲げ）2枚を重ねて600℃以上に加熱し、自重とプレスで曲げる。ガラス曲げ・強化炉](https://ygms3208.github.io/parts/windshield/#op40)[**サイド・リアガラス（強化ガラス）**OP30加熱・曲げ・急冷強化加熱してプレスで曲げ、エアで急冷して強化する。ガラス曲げ・強化炉](https://ygms3208.github.io/parts/side-and-rear-glass/#op30)[**ウェザーストリップ**OP20押出複数の押出機で異なるゴムを1つの断面に押し出し、芯金を挿入する。押出成形機](https://ygms3208.github.io/parts/weatherstrip/#op20)[**ウェザーストリップ**OP30連続加硫マイクロ波と熱風で連続的に加硫する。加硫装置](https://ygms3208.github.io/parts/weatherstrip/#op30)[**ウェザーストリップ**OP50コーナー型成形角部をゴムやTPVの射出成形でつなぐ。射出成形機](https://ygms3208.github.io/parts/weatherstrip/#op50)[**ラジエータグリル（めっき樹脂）**OP10射出成形めっきグレードの樹脂を成形する。射出成形機](https://ygms3208.github.io/parts/radiator-grille/#op10)

### タイヤ・ホイール5

[**タイヤ**OP20押出トレッドやサイドウォールを押し出す。押出成形機](https://ygms3208.github.io/parts/tire/#op20)[**タイヤ**OP30カレンダースチールコードや有機繊維コードにゴムを被覆してシートにする。カレンダー装置](https://ygms3208.github.io/parts/tire/#op30)[**タイヤ**OP40裁断・ビード成形コード入りシートを角度を付けて裁断し、ビードワイヤをゴムで包んでリング状にする。自動裁断機、ビード成形機](https://ygms3208.github.io/parts/tire/#op40)[**タイヤ**OP50成形（グリーンタイヤ）ドラムの上で部材を貼り合わせ、加硫前のタイヤ（グリーンタイヤ）にする。タイヤ成形機](https://ygms3208.github.io/parts/tire/#op50)[**タイヤ**OP60加硫金型に入れ、内側からブラダで加圧しながら170℃前後で加熱して、トレッドパターンを刻み加硫する。タイヤ加硫機](https://ygms3208.github.io/parts/tire/#op60)

### 締結・共通部品1

[**焼結部品**OP20圧粉成形金型で粉を圧縮して形をつくる。粉末成形プレス](https://ygms3208.github.io/parts/sintered-parts/#op20)

### 大型過給機・燃料噴射・排ガス処理1

[**舶用SCR脱硝装置（反応器・触媒）**OP10触媒の押出成形酸化チタンを主成分にバナジウムやタングステンの酸化物を加えた練り土を、ハニカムの口金から押し出す。押出成形機](https://ygms3208.github.io/parts/marine-scr-denox-system/#op10)

### 舶用推進系1

[**船尾管軸受・シール**OP60シールリングの成形フッ素ゴムなどでリップ形のシールリングを金型で成形・加硫する（専門メーカーでつくることが多い）。加硫装置](https://ygms3208.github.io/parts/stern-tube-bearing-seal/#op60)

### データセンター向け発電機セット2

[**発電機セット用大型ラジエータ**OP20チューブ製作黄銅帯を扁平管に成形して継ぎ目を接合するか、アルミの扁平管や銅の丸管を定寸に切る。ロール成形機、引抜き・造管機](https://ygms3208.github.io/parts/genset-radiator/#op20)[**発電機セット排気系（サイレンサ・伸縮継手）**OP70ベローズ成形（伸縮継手）薄いステンレス板を円筒に溶接し、内側から液圧をかけるか、ロールを押し当てて、蛇腹の山（コンボリューション）を付ける。レーザ溶接機、ロール成形機](https://ygms3208.github.io/parts/genset-exhaust-silencer/#op70)

### 同期発電機1

[**同期発電機 高圧形巻コイル**OP20直線部の加熱プレススロットに入る直線部を樹脂を含ませたテープでまとめて加熱プレスし、素線を固めて幅・高さをそろえる。成形との順番は工場によって異なる。熱成形プレス](https://ygms3208.github.io/parts/generator-form-wound-coil/#op20)

### データセンター向け電気・制御系4

[**データセンター用高圧配電盤（メタルクラッド形）**OP50注形絶縁物の製作・組込み母線を支える支持碍子、盤どうしを貫通するブッシング、変流器などのエポキシ注形品をつくり（または購入し）、取り付ける。エポキシ注形設備（真空注形・APG）](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/#op50)[**データセンター用真空遮断器（VCB）**OP100極柱の注形真空バルブをエポキシ樹脂で包み込んで注形し、一体の極柱（ポール）にする。外側の絶縁と機械的な保護を兼ねる（真空バルブを露出させたまま支える形もある）。エポキシ注形設備（真空注形・APG）、熱硬化炉](https://ygms3208.github.io/parts/vacuum-circuit-breaker/#op100)[**データセンター用気中遮断器（ACB）**OP10ケース・絶縁部品の成形本体の絶縁ケースや消弧室の枠を、ガラス繊維入りの熱硬化性樹脂で圧縮成形や射出成形する。熱成形プレス、射出成形機](https://ygms3208.github.io/parts/air-circuit-breaker/#op10)[**データセンター用自動切替開閉器（ATS）**OP10樹脂部品の成形接点部を支える絶縁ベースや消弧室の枠を、ガラス繊維入りの熱硬化性樹脂で成形する。熱成形プレス、射出成形機](https://ygms3208.github.io/parts/automatic-transfer-switch/#op10)

---
出典：製造工程図鑑「樹脂成形・成形加工」https://ygms3208.github.io/methods/molding/（更新 2026-10-19、CC BY-NC 4.0）
