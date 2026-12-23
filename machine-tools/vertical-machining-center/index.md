---
title: "立形マシニングセンタとは｜構造・仕組み・種類を図解｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/vertical-machining-center/
description: "立形マシニングセンタとは、主軸を垂直に置き、ATCで工具を自動で交換しながら、テーブルに固定した工作物を上から回転工具で削る工作機械である。平面・穴・ねじ・輪郭の加工を1台で行える。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-02
updated: 2026-12-24
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 立形マシニングセンタ

立形マシニングセンタとは、主軸を垂直に置き、ATCで工具を自動で交換しながら、テーブルに固定した工作物を上から回転工具で削る工作機械である。平面・穴・ねじ・輪郭の加工を1台で行える。

仕様の打ち合わせ・使い方・知っておくべきこと

（図：立形マシニングセンタの主な部位（模式図））

1. 1
**コラム**主軸頭を支え、Z方向に案内する
2. 2
**主軸**工具を回転させる。ビルトインモータ主軸が多い
3. 3
**工具**ツールホルダで主軸テーパに取り付ける
4. 4
**テーブル**工作物を載せてX方向に動く
5. 5
**サドル**テーブルを載せてY方向に動く
6. 6
**ベッド**機械全体の土台
7. 7
**ATC**工具マガジンと交換アームで工具を自動交換
8. 8
**リニアガイド**各軸を案内するレール
9. 9
**NC装置**加工プログラムで全軸を制御する

## ストロークを3Dで見る

X・Y・Zの3軸が順に動きます。点線の箱が、工具の届く範囲（ストローク）です。

[**立形マシニングセンタの段取りとねじ穴加工**操作を1ステップずつ体験する。間違えると起きるトラブル24件と、その原因・対策も読めますトレーニングを始める](https://ygms3208.github.io/machine-tools/vertical-machining-center/training/)

[ほかの機械も含めたトラブル事例集を見る](https://ygms3208.github.io/machine-tools/troubles/)

## 構造と仕組み

立形マシニングセンタは、[ベッド](https://ygms3208.github.io/machine-tools/components/bed/)の上にテーブルとコラム（柱）を置き、コラムに取り付けた[主軸](https://ygms3208.github.io/machine-tools/components/spindle/)頭の主軸が下向きに工具を回す構造である。主軸の先端には[ツールホルダ](https://ygms3208.github.io/machine-tools/components/tool-holder/)を差し込むテーパ穴があり、[ATC](https://ygms3208.github.io/machine-tools/components/atc/)（自動工具交換装置）が工具マガジンからツールホルダを取り出して交換する。正面フライス（多数の刃を持つ平面削りの工具）、エンドミル、ドリル、タップなどを順に使い分け、平面削り・穴あけ・ねじ立て・輪郭加工を1回の段取りで進める。

一般的な構成では、テーブルが左右（X軸）と前後（Y軸）に動き、主軸頭が上下（Z軸）に動く。各軸は[サーボモータ](https://ygms3208.github.io/machine-tools/components/servo-motor/)が[ボールねじ](https://ygms3208.github.io/machine-tools/components/ball-screw/)を回して送り、[リニアガイド](https://ygms3208.github.io/machine-tools/components/linear-guide/)または[すべり案内面](https://ygms3208.github.io/machine-tools/components/slideway/)で案内される。リニアガイドは摩擦が小さく速い送りに向き、すべり案内面は減衰性（振動を抑える性質）が高く重切削に向く傾向がある。

[横形マシニングセンタ](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)との違いは主軸の向きである。立形は工作物の上面を見ながら段取りでき、設置面積が小さい。一方、1回の取付けで削れるのは基本的に上面だけで、切りくずが工作物の上にたまりやすい。多くの面を削るには、回転テーブルを追加するか、横形マシニングセンタや[5軸マシニングセンタ](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)を使う。

## 主な種類

| 種類 | 特徴 | 向いている加工 |
|---|---|---|
| テーブル移動形 | テーブルがX・Y軸に動く一般的な構成 | 中小物の汎用的な加工 |
| コラム移動形 | テーブルは固定し、コラムや主軸頭がX・Y軸に動く | 長い工作物や重い工作物 |
| 小形・高速形 | 主軸テーパが小さく、軽快な送りと短い工具交換時間を持つ | アルミ部品の穴あけ・タップの量産 |
| 金型向け高速・高精度形 | 高速の主軸と滑らかな送りの制御を持つ | 曲面の仕上げ、焼入れ鋼の切削 |
| 回転テーブル付き（4軸） | テーブルに回転軸を追加して工作物を割り出す | 複数の面の割出し加工 |

## 仕様の見方

| 項目 | 意味 | 見るポイント |
|---|---|---|
| ストローク（X・Y・Z） | 各軸の移動量 | 工作物の大きさに、治具の高さや工具の長さを加えて足りるか |
| テーブル寸法・テーブル積載質量 | 工作物を載せる面の大きさと許容質量 | 治具や回転テーブルの質量も含めて確認する |
| 主軸テーパ | ツールホルダを取り付ける主軸の穴の規格と大きさ | 一般に番手30・40・50などがあり、大きいほど重切削向き。手持ちの工具との互換性も見る |
| 主軸回転速度・主軸出力 | 主軸の最高回転速度とモータ出力 | アルミや小径工具は高速、鋳鉄・鋼の重切削は低速域のトルクを重視する |
| 工具収納本数・工具交換時間 | マガジンに入る工具の数と交換にかかる時間 | 必要な工具と予備工具が入るか。量産では交換時間が効く |
| 早送り速度 | 削らないときの最高移動速度 | 穴あけの多い部品ではサイクルタイムに大きく影響する |

## 得意な加工と自動車部品での例

立形マシニングセンタは、ある1つの面を中心に、平面・穴・ねじ・ポケット（くぼみ）・輪郭を削る部品が得意である。上から見下ろして段取りできるため、試作や少量品のように段取り替えの多い現場でも使いやすい。

自動車部品では、[ブレーキディスクロータ](https://ygms3208.github.io/parts/brake-rotor/)や[アルミホイール](https://ygms3208.github.io/parts/aluminum-wheel/)のボルト穴・中心穴まわりの穴加工、[ステアリングナックル](https://ygms3208.github.io/parts/steering-knuckle/)や[デフケース](https://ygms3208.github.io/parts/differential-case/)の一部の工程などに使われる。プレス金型の加工でも主力の機械で、型の曲面を荒加工から仕上げまで削る。量産では、小形・高速形を並べてアルミ鋳物部品の穴あけやタップを分担させる例もある。

## 選ぶときのポイント

- 工作物の大きさと質量から、ストローク・テーブル寸法・積載質量を決める。治具が高いと、Z軸で使える範囲が減る点に注意する。
- 加工する材料に合わせて、主軸テーパと主軸の回転速度・トルクを選ぶ。アルミの軽切削と、鋳鉄・鋼の重切削では適した主軸が違う。
- 削る面が複数ある場合は、回転テーブルを追加するか、横形マシニングセンタや5軸マシニングセンタにするかを比較する。
- 精度の厳しい部品では、主軸や構造の[熱変位](https://ygms3208.github.io/machine-tools/components/thermal-displacement/)への対策と補正の機能を確認する。
- 切りくずが工作物の上にたまりやすいため、[クーラント](https://ygms3208.github.io/machine-tools/components/coolant/)の量と吐出位置、切りくずの排出装置を確認する。

## 自動化との組み合わせ

立形マシニングセンタでは、機械の横に多関節[ロボット](https://ygms3208.github.io/machine-tools/automation/robot-loading/)を置いて工作物を出し入れする構成が広く使われる。テーブル上の油圧・空圧クランプと組み合わせれば、工作物の固定まで自動で行える。パレットを2枚持つ[パレットチェンジャ](https://ygms3208.github.io/machine-tools/automation/pallet-changer/)付きの機種では、加工中に機外のパレットで次の段取りを進められる。

[タッチプローブ](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)（工作物に触れて位置を検出するセンサ）による[機上計測](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)で工作物の位置のずれを測り、座標を補正してから加工する。工具の長さや折損を測るツールセッタも組み合わせ、無人運転中の不良を減らす。

## 参考

- JIS B 0105:2012 工作機械―名称に関する用語
- JIS B 6336-2:2025 マシニングセンタ―試験条件―第2部：垂直主軸をもつ機械の幾何精度（垂直Z軸）
- JIS B 6339-1:2011 自動工具交換用7/24テーパシャンク―第1部：A，AD，AF，U，UD及びUF形ツールシャンクの形状・寸法

## 導入と運用の実務

立形マシニングセンタを入れるときの打ち合わせから、毎日の使い方、現場で押さえておくべき勘どころ、お客様からよく聞かれる質問の答え方まで。

カタログの線図の読み方：[主軸のトルク線図の見方](https://ygms3208.github.io/machine-tools/guide/spindle-torque-chart/)／[干渉図・動作範囲図の見方](https://ygms3208.github.io/machine-tools/guide/interference-diagram/)

実務ハンドブック：[切削条件の計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)／[切削工具](https://ygms3208.github.io/machine-tools/guide/cutting-tools/)／[ツールホルダ](https://ygms3208.github.io/machine-tools/guide/tool-holders/)／[ワーク保持](https://ygms3208.github.io/machine-tools/guide/workholding/)／[NCプログラム](https://ygms3208.github.io/machine-tools/guide/nc-programming/)／[仕様書の読み方](https://ygms3208.github.io/machine-tools/guide/spec-machining-center/)／[仕様の決め方](https://ygms3208.github.io/machine-tools/guide/meeting-machining-center/)／[機械の更新の考え方](https://ygms3208.github.io/machine-tools/guide/meeting-machine-renewal/)／[5軸の使いどころ](https://ygms3208.github.io/machine-tools/guide/five-axis-utilization/)／[つかみ代の決め方](https://ygms3208.github.io/machine-tools/guide/stock-grip/)／[無人運転の準備](https://ygms3208.github.io/machine-tools/guide/unattended-maintenance/)／[はめあいと公差](https://ygms3208.github.io/machine-tools/guide/fits-tolerances/)／[表面粗さ](https://ygms3208.github.io/machine-tools/guide/surface-roughness/)／[ねじの下穴](https://ygms3208.github.io/machine-tools/guide/threads-tap-drill/)／[取付・加工可否の確認](https://ygms3208.github.io/machine-tools/guide/workpiece-feasibility/)／[選定ナビ](https://ygms3208.github.io/machine-tools/guide/machine-selection/)／[見積りナビ](https://ygms3208.github.io/machine-tools/guide/quote-estimator/)／[要求仕様書の書き方](https://ygms3208.github.io/machine-tools/guide/equipment-specification/)／[精度検査](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/)／[保全](https://ygms3208.github.io/machine-tools/guide/maintenance-basics/)／[油圧・空圧](https://ygms3208.github.io/machine-tools/guide/hydraulics/)／[安全](https://ygms3208.github.io/machine-tools/guide/safety/)／[据付け](https://ygms3208.github.io/machine-tools/guide/installation/)／[商談の細かい質問](https://ygms3208.github.io/machine-tools/guide/sales-qa/)

ITEMDECIDEPREPARE**ストロークとテーブル**テーブルの大きさと積載質量、X・Y・Zの移動量ワーク＋治具の寸法と質量。Zは「治具高さ＋ワーク高さ＋最長工具の長さ」で考える**主軸**主軸テーパ（BT40・HSKなど）、最高回転数、出力とトルク鋼を重く削るのか、アルミを高速で削るのか**工具マガジン**工具の本数と、使える最大の工具径・長さ・質量1つのワークで使う工具数＋予備工具＋将来の品種**能率**早送り速度、工具交換時間目標サイクルタイムと、その内訳（削る時間と移動・交換の時間）**回転軸の追加**ロータリテーブル（第4軸）の要否1回の取付けで削りたい面の数**クーラントと切りくず**主軸の中を通して刃先に出すクーラント（スルースピンドル）の圧力、コンベヤの形式深穴加工の有無、材質**治具と計測**治具の方式（手動・油圧）、タッチプローブやツールセッタの要否段取り替えの頻度、ワーク座標を自動で測りたいか

1. **暖機運転**
主軸を段階的に回し、各軸を動かして温度を安定させる。
2. **治具・バイスの取付け**
テーブルに取り付け、ダイヤルゲージで基準面の平行を出す。
3. **ワークの取付け**
座面の切りくずをきれいに払い、決めた基準面に当ててクランプする。
4. **ワーク座標の設定**
タッチプローブやエッジファインダでワークの基準位置を測り、ワーク座標（G54など）に入れる。
5. **工具長・工具径の補正**
ツールセッタで工具の長さを測り、工具番号ごとの補正値に入れる。
6. **プログラムの確認**
Z方向を浮かせて空中で動かす、早送りを落とすなどして、動きと工具の順番を確かめる。
7. **1個目の加工と測定**
測った結果を補正値に反映し、寸法が入ったら量産に移る。
8. **量産中の管理**
工具の寿命（使用時間・穴数）を管理し、交換後は寸法を確認する。

#### 工具長補正とワーク原点の取り違え

衝突事故の多くは、補正番号の入れ間違いや原点の設定ミスから起きる。工具を替えたら補正値を測り直し、最初の1回は早送りを落として動かす。

#### 工具の保持と振れ

工具の突出しはできるだけ短くする。ホルダの種類（ミーリングチャック、焼きばめなど）で振れと剛性が変わり、仕上げ面と工具寿命に直結する。

#### 座面の切りくず

治具やワークの座面に残った小さな切りくずは、傾きや寸法不良の原因になる。取付け前のエアブローと清掃を習慣にする。

#### タップ加工

下穴の径と深さが合っていないと、タップが折れたりねじが浅くなったりする。主軸の回転と送りを同期させる同期タップが一般的である。

#### 主軸を守る

工具ごとの最高回転数と、バランスの悪い工具の高速回転に注意する。衝突は主軸の軸受を傷め、高額な修理につながる。

**Q. Qこのワークは、この機械で一度に何面削れますか。**

A立形では上面の加工が基本で、側面はバイスの掴み替えか、ロータリテーブル（第4軸）で割り出して加工します。図面をいただければ、取付け回数と治具の案をお出しします。

**確認のポイント**面の数が多い部品は、横形や5軸のほうが段取りが少なくなることもある。機種の比較も示すと信頼される。

**Q. QBT40とBT50、HSKのどれがいいですか。**

A鋼の重切削が多ければ大きいテーパ、アルミや小径工具での高速加工が中心なら小さいテーパや二面拘束形が向きます。今お持ちのツールホルダの資産も考えて決めましょう。

**確認のポイント**既存のホルダが使えるかどうかは、工具費に大きく効く。プルスタッドの形式まで確認する。

**Q. Q工具は何本入ればいいですか。**

A1つのワークで使う工具の数に、予備工具（同じ工具の2本目）と今後の品種の分を足して決めます。段取り替えのたびに工具を入れ替えている場合は、その時間も減らせます。

**確認のポイント**本数が多いほど工具交換の時間が延びるマガジン形式もある。工具交換時間と本数をセットで比べる。

**Q. Q位置精度はどのくらい出ますか。**

Aカタログの位置決め精度・繰返し位置決め精度は規格の測定条件での値です。御社が必要とする穴位置の公差に対して、温度環境とワークの取付けを含めて余裕があるかを一緒に確認します。

**確認のポイント**規格（JIS B 6190-2やISO 230-2など）の違いで数値が変わる。比較するときは同じ規格の値で比べる。

**Q. Q夜間に無人で回したいのですが、何が必要ですか。**

Aワークの自動交換（パレットチェンジャやロボット）、工具寿命管理と予備工具、折損検知、切りくずの自動排出、異常時の停止と通報の仕組みが必要です。どこまで無人にするかで構成が変わります。

**確認のポイント**無人運転は機械だけでは完成しない。工具・治具・切りくず・計測の全部がそろって初めて回る。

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

[ベッド・コラムと機械構造](https://ygms3208.github.io/machine-tools/components/bed/)[主軸（スピンドル）](https://ygms3208.github.io/machine-tools/components/spindle/)[ツールホルダと主軸テーパ](https://ygms3208.github.io/machine-tools/components/tool-holder/)[ATC（自動工具交換装置）](https://ygms3208.github.io/machine-tools/components/atc/)[サーボモータとリニアモータ](https://ygms3208.github.io/machine-tools/components/servo-motor/)[ボールねじ](https://ygms3208.github.io/machine-tools/components/ball-screw/)[リニアガイド](https://ygms3208.github.io/machine-tools/components/linear-guide/)[すべり案内面](https://ygms3208.github.io/machine-tools/components/slideway/)[熱変位](https://ygms3208.github.io/machine-tools/components/thermal-displacement/)[クーラント（切削油剤）](https://ygms3208.github.io/machine-tools/components/coolant/)

## 組み合わせる自動化・周辺機器

[ロボットによるワーク着脱](https://ygms3208.github.io/machine-tools/automation/robot-loading/)[パレットチェンジャ（APC）とパレットストッカ](https://ygms3208.github.io/machine-tools/automation/pallet-changer/)[機上計測・インプロセス計測](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)

## ほかの機種との違い

[旋盤とマシニングセンタの違い](https://ygms3208.github.io/machine-tools/guide/lathe-vs-machining-center/)[立形と横形マシニングセンタの違い](https://ygms3208.github.io/machine-tools/guide/vertical-vs-horizontal-mc/)[3軸と5軸マシニングセンタの違い](https://ygms3208.github.io/machine-tools/guide/3-axis-vs-5-axis/)

## 部品工場での使われ方

製造工程図鑑では、立形マシニングセンタが自動車・舶用エンジン・DC向け非常用発電の10の工程・9の部品で使われています。

- [駆動系 バルブボディ（AT油圧制御） アルミ合金（ADC12） 7 OPS DRAWINGS](https://ygms3208.github.io/parts/valve-body/)

- [駆動系 CVTプーリ 肌焼鋼（SCM420H等） 7 OPS DRAWINGS](https://ygms3208.github.io/parts/cvt-pulley/)

- [シャシー ブレーキディスクロータ ねずみ鋳鉄（FC250・高炭素鋳鉄） 6 OPS DRAWINGS](https://ygms3208.github.io/parts/brake-rotor/)

- [タイヤ・ホイール アルミホイール アルミ合金（AC4CH） 9 OPS DRAWINGS](https://ygms3208.github.io/parts/aluminum-wheel/)

- [熱マネジメント 電動コンプレッサ（スクロール） アルミ合金（スクロール・ハウジング） 5 OPS DRAWINGS](https://ygms3208.github.io/parts/electric-compressor/)

- [舶用4ストローク中速機関 中速機関主軸受メタル 鋼裏金＋アルミ-すず合金（2層）／鋼裏金＋銅-鉛系合金＋めっき層（3層） 7 OPS](https://ygms3208.github.io/parts/medium-speed-engine-main-bearing/)

[立形マシニングセンタが使われる工程をすべて見る](https://ygms3208.github.io/equipment/vertical-machining-center/)

## マシニングセンタのほかの機種

- [横形マシニングセンタ 横形マシニングセンタとは、主軸を水平に置き、工作物を載せたテーブルを回して割り出しながら、ATCで持ち替えた回転工具で複数の側面を削る工作機…](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)

- [5軸マシニングセンタ 5軸マシニングセンタとは、X・Y・Zの直線3軸に2つの回転軸を加え、工具と工作物の向きを変えながら回転工具で削る工作機械である。曲面や多くの…](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

- [門形マシニングセンタ 門形マシニングセンタとは、ベッドの両側に立てた2本のコラムに横けた（クロスレール）を渡した門形の構造を持ち、大きく重い工作物を上から回転工具…](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

---
出典：製造工程図鑑「立形マシニングセンタ」https://ygms3208.github.io/machine-tools/vertical-machining-center/（更新 2026-12-24、CC BY-NC 4.0）
