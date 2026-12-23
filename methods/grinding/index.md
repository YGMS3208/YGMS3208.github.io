---
title: "研削加工とは｜種類・工程と部品の例を図解｜製造工程図鑑"
url: https://ygms3208.github.io/methods/grinding/
description: "研削加工とは、高速で回転する砥石（といし）の無数の硬い粒（砥粒）で工作物の表面をわずかずつ削り、μm単位の寸法精度と滑らかな面に仕上げる加工法である。焼入れで硬くなった軸受部や歯面など、精度が性能を左右する部分の最終仕上げに使われる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 研削加工

研削加工とは、高速で回転する砥石（といし）の無数の硬い粒（砥粒）で工作物の表面をわずかずつ削り、μm単位の寸法精度と滑らかな面に仕上げる加工法である。焼入れで硬くなった軸受部や歯面など、精度が性能を左右する部分の最終仕上げに使われる。

- 工程：53
- 部品：38
- 設備：32

## 仕組み

砥石は、砥粒（刃の役割をする硬い粒）、結合剤（砥粒をつなぎとめる材料）、気孔（すき間）の3要素でできている。1つ1つの砥粒が小さな刃として働き、微細な切りくずを出しながら削る。1回に削る量が小さいため、切削より高い精度と滑らかな面が得られ、焼入れした硬い鋼も加工できる。

砥粒には、アルミナ系や炭化ケイ素系の一般砥粒と、非常に硬いCBN（立方晶窒化ホウ素）やダイヤモンドの超砥粒がある。自動車部品の量産では、摩耗が少なく寸法が安定するCBN砥石が焼入れ鋼に広く使われる。砥石の形や切れ味は使ううちに崩れるため、ツルーイング（形直し）とドレッシング（目直し）で整える。

研削は熱が出やすいため、研削油剤で冷却しながら行う。この図鑑では、ホーニング・超仕上げ・ラッピングも研削に含める。

## 主な種類と違い

| 種類 | 原理・型 | 向いている部品 | 特徴 |
|---|---|---|---|
| 円筒研削 | 工作物を回し、砥石で外径・端面を研削する | [クランクシャフト](https://ygms3208.github.io/parts/crankshaft/)、[カムシャフト](https://ygms3208.github.io/parts/camshaft/)、[変速機シャフト](https://ygms3208.github.io/parts/transmission-shaft/)、[モータシャフト（中空）・レゾルバ](https://ygms3208.github.io/parts/motor-shaft-resolver/) | 軸受部の径を数μmの精度で仕上げる。外径と端面を同時に削るアンギュラ研削も多い |
| 内面研削 | 小径の砥石を高速回転させ、穴の内面を研削する | [変速機ギヤ](https://ygms3208.github.io/parts/transmission-gear/)、[ハブベアリング（第3世代）](https://ygms3208.github.io/parts/hub-bearing/)、[燃料噴射インジェクタ（直噴）](https://ygms3208.github.io/parts/fuel-injector/) | 穴の径と真円度を仕上げる |
| センタレス研削 | センタで支えず、調整車と支持刃で工作物を支えて外径を研削する | [吸排気バルブ](https://ygms3208.github.io/parts/engine-valve/)、[ショックアブソーバ](https://ygms3208.github.io/parts/shock-absorber/)（[ピストン](https://ygms3208.github.io/parts/piston/)ロッド） | 細長い軸を連続して高能率に研削できる |
| 両頭平面研削 | 向かい合う2つの砥石で両面を同時に研削する | [コネクティングロッド](https://ygms3208.github.io/parts/connecting-rod/)、[転がり軸受（深溝玉軸受）](https://ygms3208.github.io/parts/ball-bearing/)の幅面 | 厚さと平行度を高能率に出せる |
| ホーニング | 拡張する砥石を回転・往復させて穴を仕上げる | [シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)（ボア）、コネクティングロッド（大端・小端穴） | 真円度・円筒度を整え、ボアには油を保持する交差した細かい溝（クロスハッチ）を付ける |
| 超仕上げ・ラッピング | 細かい砥石やテープを低い圧力で押し当てて揺動させる、または砥粒を介してすり合わせる | 転がり軸受（深溝玉軸受）、クランクシャフト、[CVTプーリ](https://ygms3208.github.io/parts/cvt-pulley/) | 面粗さを大きく下げ、転がり寿命や油膜の安定性を高める |

## 自動車部品での使われ方

研削は、焼入れで生じたひずみを取り除いて最終寸法を出す工程として、回転したり滑ったりする部分に使われる。

- エンジン：クランクシャフトのピン・ジャーナルは、ジャーナルを回転中心にしたまま砥石台をピンに追従させて研削する。カムシャフトは主軸の回転に砥石台の送りを同期させてカム形状を削る。シリンダーブロックのボアはホーニングで仕上げる。
- 駆動系：変速機ギヤは歯面を基準に内径と端面を研削する。[ドライブシャフト（等速ジョイント）](https://ygms3208.github.io/parts/driveshaft-cv-joint/)のボール溝、CVTプーリのシーブ面も研削で仕上げる。歯面研削は「歯切り・歯車加工」で扱う。
- シャシー：ハブベアリング（第3世代）の軌道面、[電動パワーステアリング（ラック＆ピニオン）](https://ygms3208.github.io/parts/electric-power-steering/)のボールねじ溝、[タイロッド・ボールジョイント](https://ygms3208.github.io/parts/tie-rod-ball-joint/)のボール部。
- その他：転がり軸受（深溝玉軸受）のリングと鋼球。[フロントウインドシールド（合わせガラス）](https://ygms3208.github.io/parts/windshield/)の縁もダイヤモンドホイールで研削する。

## 管理ポイントと典型的な不良

- 研削焼け：研削熱で表面が軟らかくなったり、再び焼きが入ったりする不良。外観でわからないこともあり、疲労強度を下げる。切込み量、砥石の切れ味、研削油剤の供給で防ぎ、腐食液で組織変化を浮き上がらせるエッチングなどで確認する。
- 研削割れ：急な加熱と冷却で表面に細かい割れが生じる不良。研削焼けと同じ対策で防ぐ。
- びびりマーク：砥石や工作物の振動で表面に周期的な模様が出る。砥石のバランスと機械の剛性を管理する。
- 寸法ばらつき：砥石の摩耗や熱変位で径が変わる。加工中に径を測って砥石の送りを制御するインプロセス計測で管理する。
- 真円度・うねり・面粗さ：わずかなうねりが騒音や軸受寿命に影響するため、真円度測定機で確認する。面は表面粗さのパラメータ（Ra、Rzなど）で管理する。

## EV・電動化で変わること

クランクシャフトやカムシャフトの研削、ボアのホーニングといったエンジン部品の仕上げは減る。一方で、駆動モータは最高回転数が毎分1万回転を超えるものが多く、モータシャフト（中空）・レゾルバの軸受部・ロータ圧入部を数μmの径と振れに仕上げる研削の重要性が増している。

エンジン音がないEVでは、歯車や軸受の小さな音も目立ちやすい。[e-Axle減速機ギヤ](https://ygms3208.github.io/parts/e-axle-reduction-gear/)の内径・端面や軸受の軌道面では、寸法に加えて真円度やうねりまで含めた管理が求められる。

## 参考

- JIS R 6004 研削研磨材，といし及び研磨布紙―用語及び記号
- JIS B 0601 製品の幾何特性仕様（GPS）―表面性状：輪郭曲線方式―用語，定義及び表面性状パラメータ

## 研削加工で使う設備

[円筒研削盤17](https://ygms3208.github.io/equipment/cylindrical-grinder/)[表面粗さ・輪郭形状測定機11](https://ygms3208.github.io/equipment/surface-profilometer/)[超仕上げ盤9](https://ygms3208.github.io/equipment/superfinishing-machine/)[真円度・円筒形状測定機9](https://ygms3208.github.io/equipment/roundness-measuring-machine/)[内面研削盤8](https://ygms3208.github.io/equipment/internal-grinder/)[インプロセス計測装置7](https://ygms3208.github.io/equipment/in-process-gauge/)[センタレス研削盤6](https://ygms3208.github.io/equipment/centerless-grinder/)[ホーニング盤6](https://ygms3208.github.io/equipment/honing-machine/)[バリ取り装置4](https://ygms3208.github.io/equipment/deburring-machine/)[平面研削盤3](https://ygms3208.github.io/equipment/surface-grinder/)[ラップ盤3](https://ygms3208.github.io/equipment/lapping-machine/)[高周波焼入れ装置3](https://ygms3208.github.io/equipment/induction-hardening-machine/)[自動計測機（エア・電気マイクロ）3](https://ygms3208.github.io/equipment/automatic-gauging-system/)[両頭平面研削盤2](https://ygms3208.github.io/equipment/double-disc-grinder/)[クランクシャフト研削盤2](https://ygms3208.github.io/equipment/crankshaft-grinder/)[カム研削盤2](https://ygms3208.github.io/equipment/camshaft-grinder/)[ボール研削盤2](https://ygms3208.github.io/equipment/steel-ball-grinder/)[パーツフォーマ（冷間圧造機）2](https://ygms3208.github.io/equipment/cold-former/)[シャフト形状測定機2](https://ygms3208.github.io/equipment/shaft-measuring-machine/)[NC旋盤1](https://ygms3208.github.io/equipment/cnc-lathe/)[5軸マシニングセンタ1](https://ygms3208.github.io/equipment/5-axis-machining-center/)[ねじ研削盤1](https://ygms3208.github.io/equipment/thread-grinder/)[ボール溝研削盤1](https://ygms3208.github.io/equipment/ball-track-grinder/)[歯車研削盤1](https://ygms3208.github.io/equipment/gear-grinding-machine/)[矯正機1](https://ygms3208.github.io/equipment/straightening-machine/)[洗浄機1](https://ygms3208.github.io/equipment/parts-washer/)[めっき設備1](https://ygms3208.github.io/equipment/plating-line/)[ガラス切断・研磨機1](https://ygms3208.github.io/equipment/glass-cutting-edging-machine/)[ナットランナー1](https://ygms3208.github.io/equipment/nutrunner/)[三次元測定機1](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)[清浄度分析装置1](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)[流量試験装置1](https://ygms3208.github.io/equipment/flow-test-bench/)

## この図鑑での研削加工の工程

### エンジン12

[**シリンダーブロック**OP110ボアホーニング砥石を回転・往復させてボアを仕上げ、油を保持するクロスハッチを付ける。荒→中→仕上げの3段が一般的。ホーニング盤](https://ygms3208.github.io/parts/cylinder-block/#op110)[**クランクシャフト**OP120ピン・ジャーナル研削CBN砥石でジャーナルとピンを研削する。ジャーナルを回転中心にしたまま、砥石台を追従させてピンを研削する。クランクシャフト研削盤](https://ygms3208.github.io/parts/crankshaft/#op120)[**クランクシャフト**OP140ラッピング（マイクロフィニッシュ）テープや砥石でジャーナル・ピンの表面を仕上げ、軸受との油膜を安定させる。超仕上げ盤](https://ygms3208.github.io/parts/crankshaft/#op140)[**カムシャフト**OP40ジャーナル研削ジャーナルを円筒研削する。円筒研削盤](https://ygms3208.github.io/parts/camshaft/#op40)[**カムシャフト**OP50カム研削主軸回転に砥石台の送りを同期させ、カム形状を研削する。カム研削盤](https://ygms3208.github.io/parts/camshaft/#op50)[**カムシャフト**OP60超仕上げ・洗浄カム・ジャーナル面を仕上げて洗浄する。超仕上げ盤、洗浄機](https://ygms3208.github.io/parts/camshaft/#op60)[**コネクティングロッド**OP30両面研削大端・小端の両面を同時研削し、厚さと平行度を出す。両頭平面研削盤](https://ygms3208.github.io/parts/connecting-rod/#op30)[**コネクティングロッド**OP60ボルト締結・大端仕上げキャップをボルトで締結し、大端・小端穴をホーニングで仕上げる。ナットランナー、ホーニング盤](https://ygms3208.github.io/parts/connecting-rod/#op60)[**吸排気バルブ**OP60軸部・シート面研削軸部をセンタレス研削し、シート面（45°）をアンギュラ研削する。軸端は焼き入れる。センタレス研削盤、円筒研削盤、高周波焼入れ装置](https://ygms3208.github.io/parts/engine-valve/#op60)[**燃料噴射インジェクタ（直噴）**OP40シート・ニードル精密研削シート部を内面研削し、ニードルを外径研削・ラッピングする。内面研削盤、円筒研削盤、ラップ盤](https://ygms3208.github.io/parts/fuel-injector/#op40)[**コモンレール・高圧燃料ポンプ（ディーゼル）**OP40交差穴のバリ取り穴が交差する角のバリを除き、丸みをつける。電解バリ取りや砥粒流動加工を使う。バリ取り装置](https://ygms3208.github.io/parts/diesel-common-rail/#op40)[**コモンレール・高圧燃料ポンプ（ディーゼル）**OP60ポンプ部品の精密研削ポンプのプランジャとシリンダを、すき間数μmで組み合うように研削・ホーニングする。センタレス研削盤、内面研削盤、ホーニング盤](https://ygms3208.github.io/parts/diesel-common-rail/#op60)

### 駆動系6

[**変速機ギヤ**OP100内径・端面研削歯面を基準（ピッチ円チャック）にして内径と端面を研削する。内面研削盤](https://ygms3208.github.io/parts/transmission-gear/#op100)[**変速機シャフト**OP60研削軸受部・端面をアンギュラ研削し、歯面を研削する。円筒研削盤、歯車研削盤](https://ygms3208.github.io/parts/transmission-shaft/#op60)[**CVTプーリ**OP50シーブ面・軸研削シーブ面をアンギュラ研削し、軸部を仕上げる。円筒研削盤](https://ygms3208.github.io/parts/cvt-pulley/#op50)[**CVTプーリ**OP60超仕上げベルトとの接触面を仕上げ、表面粗さを制御する。超仕上げ盤](https://ygms3208.github.io/parts/cvt-pulley/#op60)[**ドライブシャフト（等速ジョイント）**OP40ボール溝仕上げボール溝を研削または焼入れ鋼切削（ハードミーリング）で仕上げる。ボール溝研削盤](https://ygms3208.github.io/parts/driveshaft-cv-joint/#op40)[**ドライブシャフト（等速ジョイント）**OP60ボール製造線材を冷間圧造で球にし、熱処理後に研削・ラッピングで真球にする。パーツフォーマ（冷間圧造機）、ボール研削盤](https://ygms3208.github.io/parts/driveshaft-cv-joint/#op60)

### シャシー7

[**ショックアブソーバ**OP20ピストンロッド研削→高周波焼入れ→研削→硬質クロムめっき→研磨でつくる。センタレス研削盤、高周波焼入れ装置、めっき設備](https://ygms3208.github.io/parts/shock-absorber/#op20)[**ハブベアリング（第3世代）**OP40軌道面研削外輪は内面研削、ハブ輪は外径アンギュラ研削で軌道面を仕上げる。内面研削盤、円筒研削盤](https://ygms3208.github.io/parts/hub-bearing/#op40)[**ハブベアリング（第3世代）**OP50超仕上げ砥石を揺動させて軌道面を鏡面近くまで仕上げる。超仕上げ盤](https://ygms3208.github.io/parts/hub-bearing/#op50)[**ブレーキパッド**OP50研磨・スリット加工摩擦面を研磨し、スリットと面取りを加工する。平面研削盤](https://ygms3208.github.io/parts/brake-pad/#op50)[**電動パワーステアリング（ラック＆ピニオン）**OP30ボールねじ溝加工ラックアシスト式では、ラック軸にボールねじ溝を研削で加工する。ねじ研削盤、NC旋盤](https://ygms3208.github.io/parts/electric-power-steering/#op30)[**電動パワーステアリング（ラック＆ピニオン）**OP50矯正・外径研削焼入れの曲がりを矯正し、外径を研削する。矯正機、センタレス研削盤](https://ygms3208.github.io/parts/electric-power-steering/#op50)[**タイロッド・ボールジョイント**OP20ボール部研削・焼入れボール部を高周波焼入れし、研削する。高周波焼入れ装置、円筒研削盤](https://ygms3208.github.io/parts/tie-rod-ball-joint/#op20)

### 電動化ユニット2

[**モータシャフト（中空）・レゾルバ**OP50軸受部・圧入部の研削軸受部・ロータ圧入部・レゾルバ取付部を研削し、数μmの径と振れに仕上げる。円筒研削盤](https://ygms3208.github.io/parts/motor-shaft-resolver/#op50)[**e-Axle減速機ギヤ**OP50内径・端面研削基準部を研削する。内面研削盤](https://ygms3208.github.io/parts/e-axle-reduction-gear/#op50)

### 外装・ガラス1

[**フロントウインドシールド（合わせガラス）**OP20エッジ研削ダイヤモンドホイールで縁を研削する。ガラス切断・研磨機](https://ygms3208.github.io/parts/windshield/#op20)

### 締結・共通部品3

[**転がり軸受（深溝玉軸受）**OP30研削幅面、外径、軌道面、内径を研削する。両頭平面研削盤、センタレス研削盤、内面研削盤](https://ygms3208.github.io/parts/ball-bearing/#op30)[**転がり軸受（深溝玉軸受）**OP40超仕上げ軌道面を超仕上げする。超仕上げ盤](https://ygms3208.github.io/parts/ball-bearing/#op40)[**転がり軸受（深溝玉軸受）**OP50鋼球冷間圧造→フラッシング→熱処理→研削→ラッピングでつくる。パーツフォーマ（冷間圧造機）、ボール研削盤](https://ygms3208.github.io/parts/ball-bearing/#op50)

### 舶用2ストローク低速主機6

[**舶用クランク軸（組立式）**OP100主軸・ピンの研磨研磨ベルトや砥石を押し当てる装置で主軸とピンの表面を磨き、軸受の油膜に合った粗さにする。超仕上げ盤](https://ygms3208.github.io/parts/marine-crankshaft-semi-built/#op100)[**低速機関シリンダライナ**OP90内面ホーニング大型のホーニング盤で内面を仕上げ、油を保持する適度な粗さと交差した条痕（クロスハッチ）を付ける。ホーニング盤](https://ygms3208.github.io/parts/low-speed-engine-cylinder-liner/#op90)[**低速機関ピストン（クラウン・ピストン棒）**OP100ピストン棒の研削・仕上げピストン棒が貫通するシール部（スタフィングボックス）を滑る外周を、表面硬化したうえで円筒研削と超仕上げで仕上げる（硬化の方法は設計による）。円筒研削盤、超仕上げ盤](https://ygms3208.github.io/parts/low-speed-engine-piston/#op100)[**クロスヘッド（ピン・シュー）**OP40軸受面の研削大型の円筒研削盤で軸受面を研削し、真円度と円筒度を出す。円筒研削盤](https://ygms3208.github.io/parts/low-speed-engine-crosshead/#op40)[**クロスヘッド（ピン・シュー）**OP50超仕上げ砥石やテープを当てて軸受面をさらに滑らかにし、薄い油膜でも金属同士が触れないようにする。超仕上げ盤](https://ygms3208.github.io/parts/low-speed-engine-crosshead/#op50)[**低速機関排気弁（油圧駆動）**OP60弁座面・弁棒の研削傘の弁座面を決められた角度で研削し、弁棒の外径を円筒研削で仕上げる。円筒研削盤](https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/#op60)

### 舶用4ストローク中速機関4

[**中速機関クランク軸（一体鍛造）**OP110ピン・ジャーナルの研削・研磨大型のクランクシャフト研削盤でジャーナルとピンを研削し、ベルトや砥石で研磨して油膜が安定するなめらかな面にする（表面硬化しないものは、仕上げ旋削の後に研磨だけで仕上げる工場もある）。クランクシャフト研削盤、超仕上げ盤](https://ygms3208.github.io/parts/medium-speed-engine-crankshaft/#op110)[**中速機関シリンダライナ**OP90ホーニング拡張式の砥石を回転・往復させて内面を仕上げ、潤滑油をためる細かな交差の条痕と、平らな頂部（プラトー面）をつくる。ホーニング盤](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-liner/#op90)[**中速機関カム軸**OP70ジャーナル・フランジの研削軸受ジャーナルとフランジの合わせ面・はめあい部を研削する。円筒研削盤](https://ygms3208.github.io/parts/medium-speed-engine-camshaft/#op70)[**中速機関カム軸**OP80カム研削主軸の回転角に砥石台の送りを同期させ、カムの輪郭を研削する。カム研削盤](https://ygms3208.github.io/parts/medium-speed-engine-camshaft/#op80)

### 大型過給機・燃料噴射・排ガス処理5

[**舶用過給機タービン翼車・ロータ**OP100ロータの仕上げ研削軸の軸受部とシール部を研削し、翼車と軸の振れをそろえる。円筒研削盤](https://ygms3208.github.io/parts/marine-turbocharger-turbine-rotor/#op100)[**中速機関燃料噴射ポンプ（プランジャ・バレル）**OP40精密研削プランジャの外径をセンタレス研削や円筒研削で、バレルの穴を内面研削で仕上げる。センタレス研削盤、内面研削盤](https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/#op40)[**中速機関燃料噴射ポンプ（プランジャ・バレル）**OP50ラップ仕上げバレルの穴とプランジャの外径を細かい砥粒でラップし、真円度・円筒度を1μm前後以下にそろえる。ラップ盤、ホーニング盤](https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/#op50)[**中速機関燃料弁（ノズル・電子制御噴射弁）**OP40案内穴・座の研削ニードルの案内穴と円すい形の座を内面研削し、ニードルの外径と先端の円すい面を研削する。内面研削盤、円筒研削盤](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/#op40)[**中速機関燃料弁（ノズル・電子制御噴射弁）**OP60噴孔の流体研磨砥粒を混ぜた液を噴孔に流して入口の角を丸め、流量が決めた値になるまで仕上げる。バリ取り装置](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/#op60)

### 舶用推進系2

[**舶用減速機歯車**OP60軸受部・基準面の仕上げ焼入れ後に軸受部・はめあい部を研削し、歯面研削の基準をつくる。円筒研削盤](https://ygms3208.github.io/parts/marine-reduction-gear/#op60)[**固定ピッチプロペラ**OP70研削・研磨加工の跡を手持ちグラインダやロボットで研削・研磨し、翼面の粗さを整える。バリ取り装置](https://ygms3208.github.io/parts/fixed-pitch-propeller/#op70)

### 同期発電機1

[**同期発電機 回転子軸**OP50軸受部の研削転がり軸受がはまる部分やシール面を研削で仕上げる。旋削仕上げのままとすることも多い。円筒研削盤](https://ygms3208.github.io/parts/generator-rotor-shaft/#op50)

### ガスタービン・ガスエンジン発電4

[**ガスタービン 圧縮機翼（動翼・静翼）**OP50翼面の研磨前縁・後縁の丸みを整え、切削の跡をベルトや砥石で磨いて表面を滑らかにする。ロボットや専用のベルト研磨機を使うことが多い。バリ取り装置](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/#op50)[**ガスタービン タービン動翼（一方向凝固・単結晶）**OP80根元（ファーツリー）の研削ディスクにはまるクリスマスツリー形の根元を、総形砥石のクリープフィード研削で深く一気に削る。翼形を基準に保持するため、翼を低融点合金で包んで治具に固定することもある。平面研削盤、5軸マシニングセンタ](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/#op80)[**ガスタービン ロータ組立・試運転**OP50翼端の研削ロータを回しながら動翼の先端を研削し、ケーシングとのすき間（翼端すき間）を決まった値にそろえる。円筒研削盤](https://ygms3208.github.io/parts/gas-turbine-rotor-assembly-testing/#op50)[**ガスエンジン 副室・ガス供給弁**OP60弁座・弁板の研削・ラップガスを止める弁座と弁板（ディスク）の当たり面を平面研削とラッピングで仕上げ、漏れを防ぐ。平面研削盤、ラップ盤](https://ygms3208.github.io/parts/gas-engine-prechamber-gas-valve/#op60)

---
出典：製造工程図鑑「研削加工」https://ygms3208.github.io/methods/grinding/（更新 2026-10-19、CC BY-NC 4.0）
