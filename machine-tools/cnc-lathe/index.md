---
title: "NC旋盤とは｜構造・仕組み・種類を図解｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/cnc-lathe/
description: "NC旋盤とは、チャックでつかんだ工作物を主軸で回転させ、刃物台の工具をNC装置の指令で径方向と軸方向に動かして、外径・内径・端面・溝・ねじなどを削る工作機械である。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-02
updated: 2026-12-24
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# NC旋盤

NC旋盤とは、チャックでつかんだ工作物を主軸で回転させ、刃物台の工具をNC装置の指令で径方向と軸方向に動かして、外径・内径・端面・溝・ねじなどを削る工作機械である。

仕様の打ち合わせ・使い方・知っておくべきこと

（図：NC旋盤の主な部位（模式図））

1. 1
**タレット**工具を円周に並べ、割り出して使い分ける
2. 2
**主軸**工作物をつかんで回す。主軸台に軸受とモータが入る
3. 3
**工具**バイトで外径・端面・溝・ねじを削る
4. 4
**チャック**爪で工作物を保持する
5. 5
**ベッド**機械の土台。傾斜させて切りくずを落とす
6. 6
**リニアガイド**刃物台を案内するレール
7. 7
**サーボモータ**NCの指令どおりに送り軸を動かす
8. 8
**ボールねじ**モータの回転を直線の送りに変える
9. 9
**心押台**長い工作物の先端をセンタで支える
10. 10
**往復台（サドル）**刃物台を載せて、主軸と平行（Z）に動く台。[サドルの役割](https://ygms3208.github.io/machine-tools/guide/saddle/)

## 軸の動きを3Dで見る

工作物が回り、往復台が軸方向（Z）、刃物台が径方向（X）に動きます。タレットが回って工具を割り出します。

[**NC旋盤の段取りと1個目の加工**操作を1ステップずつ体験する。間違えると起きるトラブル23件と、その原因・対策も読めますトレーニングを始める](https://ygms3208.github.io/machine-tools/cnc-lathe/training/)

[ほかの機械も含めたトラブル事例集を見る](https://ygms3208.github.io/machine-tools/troubles/)

## 構造と仕組み

NC旋盤は、[ベッド](https://ygms3208.github.io/machine-tools/components/bed/)の上に[主軸](https://ygms3208.github.io/machine-tools/components/spindle/)台・刃物台・心押し台を載せた構造である。主軸台には主軸と[主軸軸受](https://ygms3208.github.io/machine-tools/components/spindle/)が組み込まれ、先端の[チャック](https://ygms3208.github.io/machine-tools/components/chuck/)で工作物をつかんで回転させる。横形のNC旋盤では主軸が水平に置かれ、切りくずが下に落ちやすいようにベッドを傾けたスラントベッド形が多い。

刃物台は、複数の工具を円周上に取り付けた[タレット](https://ygms3208.github.io/machine-tools/components/turret/)が基本で、工具を割り出して次々に持ち替える。基本となる2軸機では、タレットが主軸と直角の方向（X軸、直径を決める）と主軸と平行な方向（Z軸、長さを決める）に動く。各軸は[サーボモータ](https://ygms3208.github.io/machine-tools/components/servo-motor/)が[ボールねじ](https://ygms3208.github.io/machine-tools/components/ball-screw/)を回して送り、[リニアガイド](https://ygms3208.github.io/machine-tools/components/linear-guide/)または[すべり案内面](https://ygms3208.github.io/machine-tools/components/slideway/)で案内される。X軸とZ軸を同時に動かせば、テーパや円弧も削れる。

長い軸物は、反対側から心押し台のセンタ（先のとがった支え）で支えてたわみを抑える。ねじ切りは、主軸の回転角とZ軸の送りを同期させて行う。旋盤は工作物を回して固定した工具で削り、マシニングセンタは工具を回して止まった工作物を削る、という点が基本的な違いである。

## 主な種類

| 種類 | 特徴 | 向いている加工 |
|---|---|---|
| 2軸タレット形 | X・Z軸の基本構成。構造が簡素で扱いやすい | フランジ・軸物などの一般的な旋削 |
| ミーリング機能付き | 主軸の回転角を割り出すC軸と、タレット上で回る回転工具を持つ | 旋削後の穴あけ・キー溝・平面の追加工 |
| 2主軸形（対向主軸形） | 第2主軸に工作物を受け渡し、表と裏を1台で削る | 両端を加工する部品の工程集約 |
| 2タレット形 | 2つのタレットを持ち、同時に削る | 加工時間を短くしたい量産部品 |
| くし刃形 | タレットの代わりに工具を一列に並べる。工具の持ち替えが速い | 小径部品の短サイクル加工 |

## 仕様の見方

| 項目 | 意味 | 見るポイント |
|---|---|---|
| 振り | ベッド上で干渉せずに回せる工作物の最大直径 | 工作物の外径に加えて、チャックの爪の張出しも入るか |
| 最大加工径・最大加工長さ | 実際に削れる直径と長さの範囲 | 振りより小さいことが多い。工具の突出しも含めて確認する |
| チャックサイズ | 取り付けるチャックの呼び径（インチ表示が一般的） | 工作物の径と必要な把持力に合うか |
| 主軸回転速度 | 主軸の最高回転速度（min⁻¹） | 小径部品は高速、大径部品は低速域のトルクを重視する |
| 主軸端形状 | チャックを取り付ける主軸先端の規格形状 | 手持ちのチャックや治具を流用できるか |
| 刃物台の工具本数 | タレットに取り付けられる工具の数 | 1工程で使う工具に予備工具を加えて足りるか |
| 早送り速度 | 削らないときに軸が移動する最高速度 | サイクルタイムに効く。加減速の性能もあわせて見る |

## 得意な加工と自動車部品での例

NC旋盤は、回転対称な形状の外径・内径・端面・溝・ねじを、中心をそろえて仕上げるのが得意である。1回のつかみで外径と内径を続けて削れば、両者の中心のずれ（同軸度）を小さく抑えられる。

自動車部品では、[変速機ギヤ](https://ygms3208.github.io/parts/transmission-gear/)の歯を切る前の素形材（ブランク）の内外径と端面、[変速機シャフト](https://ygms3208.github.io/parts/transmission-shaft/)の段付き外径、ハブベアリングの内輪・外輪、[ブレーキディスクロータ](https://ygms3208.github.io/parts/brake-rotor/)の摺動面（[ブレーキパッド](https://ygms3208.github.io/parts/brake-pad/)が当たる面）の旋削に使われる。[クランクシャフト](https://ygms3208.github.io/parts/crankshaft/)の端面やフランジ、[ピストン](https://ygms3208.github.io/parts/piston/)の外径やリング溝の加工にも用いられる。焼入れで硬くなった面をCBN（立方晶窒化ホウ素）工具で削るハードターニングは、研削の一部を置き換える方法として、変速機ギヤの内径や端面などに使われる。

## 選ぶときのポイント

- 工作物の最大径・長さ・質量から、振り・最大加工長さ・チャックサイズを決める。長い軸物は心押し台の有無と推力も確認する。
- 材料と加工内容に合わせて、主軸の最高回転速度と低速域のトルクのバランスを見る。重切削が多い場合は、主軸軸受とベッドの剛性も重視する。
- 穴あけや平面の追加工が多いなら、ミーリング機能付きや[複合加工機](https://ygms3208.github.io/machine-tools/turn-mill/)を検討する。
- 表裏の両面加工が必要な部品は、2主軸形にするか、2台を並べて[ロボット](https://ygms3208.github.io/machine-tools/automation/robot-loading/)で反転させるかを比較する。
- 寸法を長時間安定させるため、主軸や送り軸の[熱変位](https://ygms3208.github.io/machine-tools/components/thermal-displacement/)への対策（冷却や補正の機能）を確認する。
- 切りくずの形と量に合った[チップコンベヤ](https://ygms3208.github.io/machine-tools/automation/chip-conveyor/)と[クーラント](https://ygms3208.github.io/machine-tools/components/coolant/)装置を選ぶ。切りくずの詰まりは無人運転が止まる原因になりやすい。

## 自動化との組み合わせ

量産ラインでは、機械の上を走る[ガントリーローダ](https://ygms3208.github.io/machine-tools/automation/gantry-loader/)で複数台のNC旋盤をつなぎ、工作物の投入・取出し・反転を自動で行う構成が一般的である。少量多品種では、機械の前に多関節ロボットを置き、ストッカから素材を供給する形も多い。棒材から削る場合は、主軸の後ろから[バーフィーダ](https://ygms3208.github.io/machine-tools/automation/bar-feeder/)で材料を送り込み、加工後に突切って次の部品に移る。

寸法の管理には、刃先の位置を測るツールセッタや、加工後の寸法を測る[機上計測](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)・機外の自動測定器を使う。測定結果を[NC装置](https://ygms3208.github.io/machine-tools/components/cnc/)に戻して工具の摩耗を補正すれば、無人運転中の寸法変化を抑えられる。

## 参考

- JIS B 0105:2012 工作機械―名称に関する用語
- JIS B 6331-1:2022 数値制御旋盤及びターニングセンタ―試験条件―第1部：水平主軸をもつ機械の幾何精度

## 導入と運用の実務

NC旋盤を入れるときの打ち合わせから、毎日の使い方、現場で押さえておくべき勘どころ、お客様からよく聞かれる質問の答え方まで。

カタログの線図の読み方：[主軸のトルク線図の見方](https://ygms3208.github.io/machine-tools/guide/spindle-torque-chart/)／[干渉図・動作範囲図の見方](https://ygms3208.github.io/machine-tools/guide/interference-diagram/)

実務ハンドブック：[切削条件の計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)／[切削工具](https://ygms3208.github.io/machine-tools/guide/cutting-tools/)／[ツールホルダ](https://ygms3208.github.io/machine-tools/guide/tool-holders/)／[ワーク保持](https://ygms3208.github.io/machine-tools/guide/workholding/)／[NCプログラム](https://ygms3208.github.io/machine-tools/guide/nc-programming/)／[仕様書の読み方](https://ygms3208.github.io/machine-tools/guide/spec-lathe-grinder/)／[仕様の決め方](https://ygms3208.github.io/machine-tools/guide/meeting-lathe/)／[はめあいと公差](https://ygms3208.github.io/machine-tools/guide/fits-tolerances/)／[表面粗さ](https://ygms3208.github.io/machine-tools/guide/surface-roughness/)／[ねじの下穴](https://ygms3208.github.io/machine-tools/guide/threads-tap-drill/)／[取付・加工可否の確認](https://ygms3208.github.io/machine-tools/guide/workpiece-feasibility/)／[選定ナビ](https://ygms3208.github.io/machine-tools/guide/machine-selection/)／[見積りナビ](https://ygms3208.github.io/machine-tools/guide/quote-estimator/)／[要求仕様書の書き方](https://ygms3208.github.io/machine-tools/guide/equipment-specification/)／[精度検査](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/)／[保全](https://ygms3208.github.io/machine-tools/guide/maintenance-basics/)／[油圧・空圧](https://ygms3208.github.io/machine-tools/guide/hydraulics/)／[安全](https://ygms3208.github.io/machine-tools/guide/safety/)／[据付け](https://ygms3208.github.io/machine-tools/guide/installation/)／[商談の細かい質問](https://ygms3208.github.io/machine-tools/guide/sales-qa/)

ITEMDECIDEPREPARE**加工範囲**最大の工作物を、チャックと爪を付けた状態で回せるか。振り・最大加工径・最大加工長を決める図面の最大径と全長、素材の形（棒材・鍛造品・鋳物）**主軸とチャック**チャックの大きさ（6・8・10インチなど）、棒材を通すなら主軸の貫通穴径、最高回転数と出力・トルク最大径を荒削りするのに必要なトルクと、小径を仕上げる周速**刃物台**工具本数、回転工具（ミーリング）とY軸の要否キー溝・横穴・平取りを旋盤で済ませるか、別の機械に回すか**2工程目の扱い**第2主軸で裏側まで1台で仕上げるか、2台に分けるか両端を削る部品の割合と、裏返しで基準が変わる精度項目**長い工作物の支え**心押台・振れ止めの要否長さと径の比が大きい軸（目安で4倍を超える）が多いか**自動化**バーフィーダ、ガントリーローダ、ロボットのどれで材料を入れ替えるか、無人で何時間回すか1日の生産数、夜間運転の有無**切りくずとクーラント**チップコンベヤの形式、高圧クーラントの要否材質（鋼は長い切りくず、鋳鉄は粉状）と切りくずの量

1. **暖機運転**
主軸と送り軸を低い回転・速度から動かし、機械の温度を安定させる。冷えたまま削ると、温まるにつれて寸法が動く。
2. **爪の成形とチャック圧**
生爪をワークの径に合わせて機上で削り、つかむ形をつくる。薄肉のワークはチャック圧を下げて変形を抑える。
3. **工具の取付けと補正**
工具を刃物台に付け、ツールセッタで刃先の位置を測って工具補正に入れる。刃先の丸み（ノーズR）の値も設定する。
4. **ワーク座標の設定**
端面を基準にZ方向の原点を決める。
5. **プログラムの確認**
画面の軌跡表示で動きを確かめ、1行ずつ進めるシングルブロックと早送りを落とした状態で試運転する。
6. **1個目の加工と測定**
削った1個目を測り、狙い寸法とのずれを摩耗補正で直してから量産に入る。
7. **量産中の管理**
決めた個数ごとに寸法を測り、工具の摩耗に合わせて補正し、寿命が来た工具を交換する。
8. **終業時**
切りくずを取り除き、潤滑油・クーラントの量を確認する。

#### チャックの把握力は回すと落ちる

爪には遠心力がかかるため、回転数を上げるほど把握力は下がる。チャックごとの最高回転数を守り、生爪を成形したときと加工するときのつかみ方（圧力・位置）をそろえないと振れが出る。

#### 切りくずの処理

長くつながった切りくずはワークや工具に巻き付き、傷や工具の欠けを招く。チップブレーカの形、送り、切込みを調整して短く分断させる。

#### 工具補正の考え方

形状補正（刃先の位置）と摩耗補正（使ううちに減る分）を分けて管理する。ノーズRの補正を入れないと、テーパや円弧で寸法がずれる。

#### 干渉

タレットが回るとき、長い工具や大径のワークに当たることがある。心押台や第2主軸が近づく工程は特に注意する。

#### びびり

工具の突出しが長い、ワークが細い、回転数が合わないときに起きる。突出しを短くする、回転数を少し変えるなどで抑える。

**Q. Q今の機械より、サイクルタイムはどれだけ短くなりますか。**

A御社の図面と現在の加工条件・工程をいただければ、工具経路と切削条件、刃物台の割出し・早送りの時間を積み上げて試算します。必要ならテストカットで実測した値をお出しします。

**確認のポイント**削っている時間より、工具交換・早送り・ワークの出し入れの時間が縮むことが多い。現状の内訳（切削時間とそれ以外）を先に聞いておくと、効果を正しく示せる。

**Q. Qこの材料・この径を、この精度で削れますか。**

A材質・硬さ・素材の形状と、寸法公差・真円度・面粗さの要求を確認したうえで、機械の剛性・主軸出力・熱変位補正の観点からお答えします。厳しい公差はテストカットで確認するのが確実です。

**確認のポイント**カタログの精度は機械単体の値で、ワークの保持方法・工具・クーラント温度で結果は変わる。どの条件で保証するかを明確にする。

**Q. Qチャックの大きさや、主軸の最高回転数はどれを選べばいいですか。**

A最大の素材径をつかめて、小径を仕上げるときに必要な周速が出る組合せを選びます。チャックが大きいほど最高回転数の制限が下がるため、ワークの径の範囲をお聞きして決めます。

**確認のポイント**大きいほど良いわけではない。大きいチャックは遠心力で把握力が落ちやすく、小径の高速加工に不利になる。

**Q. Qミーリング（回転工具）やY軸は付けたほうがいいですか。**

Aキー溝・横穴・平取りがどのくらいの部品にあるかで判断します。別の機械で加工している工程を取り込めるなら、段取りと運搬が減り、精度も上がります。

**確認のポイント**付けると機械価格が上がり、刃物台の剛性や工具本数に影響する。取り込める工程の数と時間で費用対効果を示す。

**Q. Q切りくずが絡んで止まるのを何とかしたいのですが。**

A材質と切りくずの形を見せていただき、チップブレーカと切削条件、高圧クーラント、コンベヤの形式を組み合わせてご提案します。

**確認のポイント**機械だけで解決しないことが多い。工具メーカーも交えて条件を決めると、無人運転の時間が延びる。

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

[ベッド・コラムと機械構造](https://ygms3208.github.io/machine-tools/components/bed/)[主軸（スピンドル）](https://ygms3208.github.io/machine-tools/components/spindle/)[チャックとワーク保持](https://ygms3208.github.io/machine-tools/components/chuck/)[タレット](https://ygms3208.github.io/machine-tools/components/turret/)[サーボモータとリニアモータ](https://ygms3208.github.io/machine-tools/components/servo-motor/)[ボールねじ](https://ygms3208.github.io/machine-tools/components/ball-screw/)[リニアガイド](https://ygms3208.github.io/machine-tools/components/linear-guide/)[すべり案内面](https://ygms3208.github.io/machine-tools/components/slideway/)[熱変位](https://ygms3208.github.io/machine-tools/components/thermal-displacement/)[クーラント（切削油剤）](https://ygms3208.github.io/machine-tools/components/coolant/)[NC装置](https://ygms3208.github.io/machine-tools/components/cnc/)

## 組み合わせる自動化・周辺機器

[ロボットによるワーク着脱](https://ygms3208.github.io/machine-tools/automation/robot-loading/)[切りくず処理（チップコンベヤ・クーラントろ過）](https://ygms3208.github.io/machine-tools/automation/chip-conveyor/)[ガントリーローダ](https://ygms3208.github.io/machine-tools/automation/gantry-loader/)[バーフィーダ](https://ygms3208.github.io/machine-tools/automation/bar-feeder/)[機上計測・インプロセス計測](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)

## ほかの機種との違い

[旋盤とマシニングセンタの違い](https://ygms3208.github.io/machine-tools/guide/lathe-vs-machining-center/)[汎用工作機械とNC工作機械の違い](https://ygms3208.github.io/machine-tools/guide/nc-vs-conventional/)

## 部品工場での使われ方

製造工程図鑑では、NC旋盤が自動車・舶用エンジン・DC向け非常用発電の44の工程・34の部品で使われています。

- [エンジン クランクシャフト 炭素鋼（S45C・S50C）・非調質鋼／ダクタイル鋳鉄（FCD700） 16 OPS DRAWINGS](https://ygms3208.github.io/parts/crankshaft/)

- [エンジン カムシャフト 組立式（鋼管＋鍛造・焼結カム）／チルド鋳鉄 7 OPS DRAWINGS](https://ygms3208.github.io/parts/camshaft/)

- [エンジン ピストン 高Siアルミ合金（AC8A・AC9B系） 8 OPS DRAWINGS](https://ygms3208.github.io/parts/piston/)

- [エンジン 吸排気バルブ 耐熱鋼（SUH35・SUH11）・Ni基合金（NCF751） 8 OPS DRAWINGS](https://ygms3208.github.io/parts/engine-valve/)

- [駆動系 変速機ギヤ 肌焼鋼（SCr420H・SCM420H・SNCM系） 12 OPS DRAWINGS](https://ygms3208.github.io/parts/transmission-gear/)

- [駆動系 変速機シャフト 肌焼鋼・機械構造用鋼（SCM420H・S45C） 7 OPS DRAWINGS](https://ygms3208.github.io/parts/transmission-shaft/)

[NC旋盤が使われる工程をすべて見る](https://ygms3208.github.io/equipment/cnc-lathe/)

## 旋盤のほかの機種

- [立形旋盤 立形旋盤とは、主軸を垂直に置き、水平に回転するテーブル上に工作物を載せて回し、上方の刃物台の工具で外径・内径・端面を削る工作機械である。大径…](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)

- [複合加工機 複合加工機とは、工作物を回して削る旋削と、工具を回して削るミーリング・穴あけを1台で行える工作機械である。旋削主体の機種では、旋削主軸に加え…](https://ygms3208.github.io/machine-tools/turn-mill/)

- [主軸移動形自動旋盤 主軸移動形自動旋盤とは、棒材をつかんだ主軸が軸方向に動いて材料を送り出し、ガイドブッシュで支えたすぐ近くの位置で工具が削っていく自動旋盤であ…](https://ygms3208.github.io/machine-tools/swiss-type-lathe/)

---
出典：製造工程図鑑「NC旋盤」https://ygms3208.github.io/machine-tools/cnc-lathe/（更新 2026-12-24、CC BY-NC 4.0）
