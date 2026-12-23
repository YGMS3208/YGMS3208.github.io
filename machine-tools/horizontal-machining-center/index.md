---
title: "横形マシニングセンタとは｜構造・仕組み・種類を図解｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/horizontal-machining-center/
description: "横形マシニングセンタとは、主軸を水平に置き、工作物を載せたテーブルを回して割り出しながら、ATCで持ち替えた回転工具で複数の側面を削る工作機械である。箱形部品の量産に広く使われる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-02
updated: 2026-12-24
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 横形マシニングセンタ

横形マシニングセンタとは、主軸を水平に置き、工作物を載せたテーブルを回して割り出しながら、ATCで持ち替えた回転工具で複数の側面を削る工作機械である。箱形部品の量産に広く使われる。

仕様の打ち合わせ・使い方・知っておくべきこと

（図：横形マシニングセンタの主な部位（模式図））

1. 1
**コラム**主軸頭を上下（Y）に案内する
2. 2
**イケール（治具）**複数の工作物を立てて固定する
3. 3
**回転テーブル（B軸）**割り出して4面を順に加工する
4. 4
**パレットチェンジャ**加工中に次のパレットを段取りする
5. 5
**工具マガジン**チェーン式で多数の工具を収納する
6. 6
**主軸（水平）**工具を水平に向けて回す。切りくずが下に落ちる
7. 7
**ベッド**コラムとテーブルを支える土台

## 軸の動きを3Dで見る

コラムが左右（X）、主軸頭が上下（Y）、テーブルが前後（Z）に動き、B軸でテーブルが回ります。動いている軸の名前が濃くなります。

[**横形マシニングセンタのパレット段取りと夜間運転**操作を1ステップずつ体験する。間違えると起きるトラブル17件と、その原因・対策も読めますトレーニングを始める](https://ygms3208.github.io/machine-tools/horizontal-machining-center/training/)

[ほかの機械も含めたトラブル事例集を見る](https://ygms3208.github.io/machine-tools/troubles/)

## 構造と仕組み

横形マシニングセンタは、[ベッド](https://ygms3208.github.io/machine-tools/components/bed/)の上にコラム（柱）と回転テーブルを置き、コラムに取り付けた[主軸](https://ygms3208.github.io/machine-tools/components/spindle/)が水平方向に工具を回す構造である。一般的な構成では、主軸頭がコラムに沿って上下（Y軸）に動き、左右（X軸）と前後（Z軸）はコラムまたはテーブルが動く。各軸は[サーボモータ](https://ygms3208.github.io/machine-tools/components/servo-motor/)と[ボールねじ](https://ygms3208.github.io/machine-tools/components/ball-screw/)で送られる。

テーブルにはB軸と呼ばれる垂直軸まわりの回転軸があり、工作物を90度ごと、または細かい角度で割り出す。これにより、1回の取付けで工作物の4つの側面と、角度のついた面を続けて削れる。工作物はパレットと呼ばれる台に固定し、[APC](https://ygms3208.github.io/machine-tools/automation/pallet-changer/)（自動パレット交換装置）で機械の中と外のパレットを入れ替える。加工中に機外で次の工作物を段取りできるため、機械が止まる時間が短い。

[立形マシニングセンタ](https://ygms3208.github.io/machine-tools/vertical-machining-center/)と比べると、切りくずが重力で下に落ち、加工面にたまりにくい。多面加工と段取りの効率に優れる一方、機械が大きく、設置面積や導入費用も大きくなりやすい。

## 主な種類

| 種類 | 特徴 | 向いている加工 |
|---|---|---|
| 割出しテーブル形 | B軸を一定の角度ごとに割り出して固定する | 4側面の穴・平面加工 |
| NC回転テーブル形 | B軸を任意の角度に割り出し、削りながら回すこともできる | 斜め穴、円弧状の面の加工 |
| 2パレット形 | APCで2枚のパレットを交換する基本構成 | 多品種の中量生産 |
| パレットストッカ付き | 多数のパレットを収納し、自動で順番に加工する | 多品種の長時間無人運転 |
| 高速量産形 | 速い送りと短い工具交換時間を持ち、ラインに並べて使う | アルミ部品の大量生産 |
| 大形・重切削形 | 剛性の高い構造と高トルクの主軸を持つ | 大形の鋳鉄・鋼部品 |

## 仕様の見方

| 項目 | 意味 | 見るポイント |
|---|---|---|
| パレット寸法 | 工作物を固定する台の大きさ | 目安として一辺400〜800mm程度の機種が多い。治具を含めて収まるか |
| 最大工作物寸法（直径・高さ） | テーブルを回しても干渉しない工作物の大きさ | 回したときの外周がカバーや主軸に当たらないか |
| テーブル積載質量 | パレットに載せられる工作物と治具の質量 | 治具込みで余裕をもって選ぶ |
| ストローク（X・Y・Z） | 各軸の移動量 | 長い工具を使う奥の穴まで届くか |
| 主軸テーパ・主軸回転速度 | [ツールホルダ](https://ygms3208.github.io/machine-tools/components/tool-holder/)の規格と主軸の能力 | アルミの高速加工か、鋳鉄・鋼の重切削かで選ぶ |
| 割出し単位・割出し時間 | B軸の最小割出し角度と旋回の速さ | 割出しの多い部品ではサイクルタイムに影響する |
| 工具収納本数 | マガジンに入る工具の数 | 多品種を流すほど多く必要になる |

## 得意な加工と自動車部品での例

横形マシニングセンタは、箱形や複雑な形の部品で、複数の側面に平面・穴・ねじを持つものを、少ない取付け回数で仕上げるのが得意である。1回の取付けで複数の面を削るため、面や穴どうしの位置精度を保ちやすい。

自動車部品では、[シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)や[シリンダーヘッド](https://ygms3208.github.io/parts/cylinder-head/)の面削り・穴加工、[トランスミッションケース](https://ygms3208.github.io/parts/transmission-case/)の軸受穴、[デフケース](https://ygms3208.github.io/parts/differential-case/)、[ステアリングナックル](https://ygms3208.github.io/parts/steering-knuckle/)などが代表例である。電動車では、[モータ・e-Axleハウジング](https://ygms3208.github.io/parts/e-axle-housing/)の多面加工にも使われる。量産では、同じ機械を複数台並べて[ガントリーローダ](https://ygms3208.github.io/machine-tools/automation/gantry-loader/)などでつなぎ、工程を分担させるラインを組む。品種が変わってもプログラムと治具の変更で対応しやすい点が、[専用機・トランスファーマシン](https://ygms3208.github.io/machine-tools/transfer-machine/)との違いである。

## 選ぶときのポイント

- 工作物と治具の大きさ・質量から、パレット寸法・最大工作物寸法・積載質量を決める。テーブルを回したときの干渉に注意する。
- 削る面の数と角度から、割出しテーブル形かNC回転テーブル形かを選ぶ。
- 生産量と品種の数から、2パレット形で足りるか、パレットストッカ付きで長時間運転するかを決める。
- 量産ラインに入れる場合は、工具交換時間・早送り速度・割出し時間を合わせたサイクルタイムで比べる。
- 深い穴や遠い面を削るには長い工具が要る。主軸と工具の剛性、Z軸の移動量を確認する。
- 鋳物部品では切りくずと[クーラント](https://ygms3208.github.io/machine-tools/components/coolant/)の量が多いため、切りくずの排出装置とクーラントのろ過装置を確認する。

## 自動化との組み合わせ

横形マシニングセンタはAPCを標準的に備え、パレットを使った自動化と相性がよい。多段のパレットストッカを付けた構成や、搬送台車で複数台の機械にパレットを配る構成では、品種の違う工作物を順番に流して長時間の無人運転ができる。量産ラインでは、ガントリーローダや[ロボット](https://ygms3208.github.io/machine-tools/automation/robot-loading/)が工作物を直接治具に載せる方式も多い。

パレットへの工作物の取付け（段取り）は人手で行うことが多いが、ロボットで行う例もある。[機上計測](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)で工作物の位置や穴の仕上がり寸法を測って補正するしくみと組み合わせ、品質を保ちながら連続運転する。

## 参考

- JIS B 0105:2012 工作機械―名称に関する用語
- JIS B 6336-1:2018 マシニングセンタ―試験条件―第1部：水平主軸をもつ機械の幾何精度（水平Z軸）
- JIS B 6336-5:2000 マシニングセンタ―検査条件―第5部：パレットの位置決め精度

## 導入と運用の実務

横形マシニングセンタを入れるときの打ち合わせから、毎日の使い方、現場で押さえておくべき勘どころ、お客様からよく聞かれる質問の答え方まで。

カタログの線図の読み方：[主軸のトルク線図の見方](https://ygms3208.github.io/machine-tools/guide/spindle-torque-chart/)／[干渉図・動作範囲図の見方](https://ygms3208.github.io/machine-tools/guide/interference-diagram/)

実務ハンドブック：[切削条件の計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)／[切削工具](https://ygms3208.github.io/machine-tools/guide/cutting-tools/)／[ツールホルダ](https://ygms3208.github.io/machine-tools/guide/tool-holders/)／[ワーク保持](https://ygms3208.github.io/machine-tools/guide/workholding/)／[NCプログラム](https://ygms3208.github.io/machine-tools/guide/nc-programming/)／[仕様書の読み方](https://ygms3208.github.io/machine-tools/guide/spec-machining-center/)／[仕様の決め方](https://ygms3208.github.io/machine-tools/guide/meeting-machining-center/)／[機械の更新の考え方](https://ygms3208.github.io/machine-tools/guide/meeting-machine-renewal/)／[5軸の使いどころ](https://ygms3208.github.io/machine-tools/guide/five-axis-utilization/)／[つかみ代の決め方](https://ygms3208.github.io/machine-tools/guide/stock-grip/)／[無人運転の準備](https://ygms3208.github.io/machine-tools/guide/unattended-maintenance/)／[はめあいと公差](https://ygms3208.github.io/machine-tools/guide/fits-tolerances/)／[表面粗さ](https://ygms3208.github.io/machine-tools/guide/surface-roughness/)／[ねじの下穴](https://ygms3208.github.io/machine-tools/guide/threads-tap-drill/)／[取付・加工可否の確認](https://ygms3208.github.io/machine-tools/guide/workpiece-feasibility/)／[選定ナビ](https://ygms3208.github.io/machine-tools/guide/machine-selection/)／[見積りナビ](https://ygms3208.github.io/machine-tools/guide/quote-estimator/)／[要求仕様書の書き方](https://ygms3208.github.io/machine-tools/guide/equipment-specification/)／[精度検査](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/)／[保全](https://ygms3208.github.io/machine-tools/guide/maintenance-basics/)／[油圧・空圧](https://ygms3208.github.io/machine-tools/guide/hydraulics/)／[安全](https://ygms3208.github.io/machine-tools/guide/safety/)／[据付け](https://ygms3208.github.io/machine-tools/guide/installation/)／[商談の細かい質問](https://ygms3208.github.io/machine-tools/guide/sales-qa/)

ITEMDECIDEPREPARE**パレットと積載**パレットの大きさ、積載質量、パレットの枚数（2枚交換か多段パレットラインか）ワーク＋治具の寸法と質量、夜間に流したい個数**回転テーブル**決まった角度で止める割出し式か、細かく回せる連続回転（B軸）か斜めの穴・面の有無**振り（回せる大きさ）**テーブルを回したときにワーク・治具が当たらない最大の円治具を付けた状態の外形寸法**主軸と工具**主軸テーパ、トルク、マガジンの工具本数使う工具の本数×予備、品種の数**治具**油圧治具の要否、着座確認（エアで座面への密着を確かめる）取付け精度の要求、段取り替えの頻度**無人運転**工具寿命管理、工具折損検知、計測の要否夜間・休日に無人で何時間回すか**切りくず処理**機内の切りくずの流し方、コンベヤの形式材質（アルミ・鋳鉄・鋼）と切りくずの量

1. **機外段取り**
加工中に、もう1枚のパレット上で治具へワークを取り付ける。
2. **着座確認**
クランプ後に座面への密着を確認する。浮いていると寸法がずれる。
3. **工具の準備**
機外のツールプリセッタで工具長と径を測り、データをNCに送る。
4. **ワーク座標の確認**
テーブルの回転中心を基準にした座標と補正値を確認する。
5. **プログラムの確認**
テーブルが回るときの干渉と工具の順番を確かめる。
6. **1個目の加工と測定**
結果を補正し、寸法が入ったら連続運転に入る。
7. **夜間運転の準備**
予備工具、工具寿命の残り、クーラントの量、コンベヤの切りくずを確認する。

#### 回転中心と座標の関係

テーブルを回すと、ワーク座標は回転中心からの距離で計算される。回転中心の補正値がずれると、面ごとに位置がずれる。

#### 治具の着座

座面に切りくずがかむと浮いたままクランプされる。エアブローと着座確認で防ぐ。

#### 無人運転の工具管理

工具が折れたまま次のワークを削ると不良が続く。寿命管理と折損検知、予備工具（同じ工具を2本入れる）を組み合わせる。

#### 切りくずの堆積

治具のすき間にたまった切りくずは、熱や噛み込みの原因になる。クーラントの流れとエアブローで落とす。

#### パレット交換時の安全

パレットが動く範囲に手や体を入れない。段取り場の扉とインターロックを無効にしない。

**Q. Q立形ではなく横形にするメリットは何ですか。**

Aテーブルを割り出して4面以上を1回の取付けで削れること、切りくずが下に落ちて加工面に残りにくいこと、パレット交換で段取りを機外で行えることです。箱物の量産で特に効果が大きくなります。

**確認のポイント**機械価格・設置面積は大きくなる。部品の形と生産量で、立形との総コストを比べて示す。

**Q. Qパレットは何枚あればいいですか。**

A段取りに必要な時間と加工時間の比、無人で回したい時間で決めます。2枚交換で足りるのか、多段のパレットラインにするのかを、1日の生産計画から試算します。

**確認のポイント**パレットごとに治具が必要になる。治具の費用も含めて比較する。

**Q. QB軸は割出しでいいですか、連続回転が必要ですか。**

A斜めの穴や面が決まった角度だけなら割出しで十分です。任意の角度や、回しながら削る加工があれば連続回転のB軸を選びます。

**確認のポイント**連続回転にすると価格が上がり、割出し後のクランプ剛性にも違いが出る。図面の角度を確認して決める。

**Q. Q治具は誰がつくるのですか。**

A当社で治具メーカーと一緒に設計・製作するか、御社の手配かを最初に決めます。治具は加工精度と段取り時間を左右するので、機械と一緒に検討するのがおすすめです。

**確認のポイント**治具の責任範囲が曖昧だと、精度が出ないときに原因の切り分けでもめる。見積りの範囲を明記する。

**Q. Q熱で寸法が変わるのが心配です。**

A主軸・送り軸の冷却、温度センサによる補正、機械の構造の対称性を確認したうえで、御社の工場の温度変化に対してどれくらいの変化が見込まれるかをお伝えします。

**確認のポイント**工場の空調や、機械に直射日光が当たらないかなど、設置環境も精度に効く。事前に確認する。

どの機械でも聞かれること

大手客先の設備規格と立会いの指摘事項は[こちらにまとめた](https://ygms3208.github.io/machine-tools/guide/maintenance-standards/)。

**Q. Q納期と、立ち上がるまでの期間はどのくらいですか。**

A機械本体の納期に加えて、据付け・試運転・初品確認・量産立上げまでを工程表にしてお出しします。御社のワーク・治具・自動化を含めた形でお約束できる日程を、仕様が固まった時点で確定させてください。

**確認のポイント**機械単体の納期だけを答えると、治具・ローダ・プログラムの準備で立上げが遅れたときに食い違う。検収条件（何個連続で、どの寸法がCpk何以上か）を同時に決めておく。

**Q. Q故障したとき、どのくらいで来てもらえますか。部品はありますか。**

Aサービス拠点からの出動の目安と、主軸・NC・サーボなど止まると困る部品の在庫・取り寄せ期間をメーカーに確認してお答えします。止められない設備でしたら、予備品として持っておくべき部品の一覧もご提案します。

**確認のポイント**「すぐ行きます」とは言わない。夜間・休日の対応範囲、リモート診断の有無、保証期間と保証の対象外（消耗品・誤操作）を文書で示す。

**Q. Qオペレータや保全の教育はしてもらえますか。**

A操作・プログラム・日常点検・定期保全の教育内容と日数、場所（メーカーの研修施設か御社か）をご提示します。立上げ時に誰が何を担当するかも一緒に決めましょう。

**確認のポイント**教育の範囲が曖昧だと、引き渡し後の問い合わせが増える。操作説明書・保全マニュアル・電気図面の提出範囲も確認する。

## この機種を構成する主な部品

[ベッド・コラムと機械構造](https://ygms3208.github.io/machine-tools/components/bed/)[主軸（スピンドル）](https://ygms3208.github.io/machine-tools/components/spindle/)[サーボモータとリニアモータ](https://ygms3208.github.io/machine-tools/components/servo-motor/)[ボールねじ](https://ygms3208.github.io/machine-tools/components/ball-screw/)[ツールホルダと主軸テーパ](https://ygms3208.github.io/machine-tools/components/tool-holder/)[クーラント（切削油剤）](https://ygms3208.github.io/machine-tools/components/coolant/)

## 組み合わせる自動化・周辺機器

[パレットチェンジャ（APC）とパレットストッカ](https://ygms3208.github.io/machine-tools/automation/pallet-changer/)[ガントリーローダ](https://ygms3208.github.io/machine-tools/automation/gantry-loader/)[ロボットによるワーク着脱](https://ygms3208.github.io/machine-tools/automation/robot-loading/)[機上計測・インプロセス計測](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)

## ほかの機種との違い

[立形と横形マシニングセンタの違い](https://ygms3208.github.io/machine-tools/guide/vertical-vs-horizontal-mc/)

## 部品工場での使われ方

製造工程図鑑では、横形マシニングセンタが自動車・舶用エンジン・DC向け非常用発電の38の工程・26の部品で使われています。

- [エンジン シリンダーブロック アルミ合金（ADC12・AC2B等）／ねずみ鋳鉄（FC250） 14 OPS DRAWINGS](https://ygms3208.github.io/parts/cylinder-block/)

- [エンジン シリンダーヘッド アルミ合金（AC4B・AC2B等） 11 OPS DRAWINGS](https://ygms3208.github.io/parts/cylinder-head/)

- [エンジン コネクティングロッド 炭素鋼・非調質鋼（C70S6等）／焼結鍛造 7 OPS DRAWINGS](https://ygms3208.github.io/parts/connecting-rod/)

- [エンジン ターボチャージャー タービン：Ni基超合金（713C相当の鋳造合金）／コンプレッサ：アルミ合金／ハウジング：耐熱鋳鋼・高Si-Mo鋳鉄 7 OPS DRAWINGS](https://ygms3208.github.io/parts/turbocharger/)

- [エンジン コモンレール・高圧燃料ポンプ（ディーゼル） 高強度鋼（鍛造）・焼入れ鋼 8 OPS](https://ygms3208.github.io/parts/diesel-common-rail/)

- [駆動系 トランスミッションケース アルミ合金（ADC12） 7 OPS DRAWINGS](https://ygms3208.github.io/parts/transmission-case/)

[横形マシニングセンタが使われる工程をすべて見る](https://ygms3208.github.io/equipment/horizontal-machining-center/)

## マシニングセンタのほかの機種

- [立形マシニングセンタ 立形マシニングセンタとは、主軸を垂直に置き、ATCで工具を自動で交換しながら、テーブルに固定した工作物を上から回転工具で削る工作機械である。…](https://ygms3208.github.io/machine-tools/vertical-machining-center/)

- [5軸マシニングセンタ 5軸マシニングセンタとは、X・Y・Zの直線3軸に2つの回転軸を加え、工具と工作物の向きを変えながら回転工具で削る工作機械である。曲面や多くの…](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

- [門形マシニングセンタ 門形マシニングセンタとは、ベッドの両側に立てた2本のコラムに横けた（クロスレール）を渡した門形の構造を持ち、大きく重い工作物を上から回転工具…](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

---
出典：製造工程図鑑「横形マシニングセンタ」https://ygms3208.github.io/machine-tools/horizontal-machining-center/（更新 2026-12-24、CC BY-NC 4.0）
