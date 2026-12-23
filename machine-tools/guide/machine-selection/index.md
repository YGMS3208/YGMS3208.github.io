---
title: "工作機械の選び方｜加工の条件から機種・仕様・台数を出す選定ナビ｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/machine-selection/
description: "工作機械は形・大きさ・精度・数量の4つでほぼ決まる。材料・形・加工・寸法・公差・月産を入れると、工程の流れ、向く機種、仕様の範囲、必要な台数、自動化、打ち合わせで確かめることを出す無料の選定ナビ。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-04
updated: 2026-12-24
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 工作機械の選び方：加工の条件から機種と仕様を決める選定ナビ

材料・形・加工・大きさ・精度・数量を入れると、工程の流れと、各工程に向く機種の種類、メーカーに求める仕様の範囲、必要な台数、自動化の方法、確かめることを出す。メーカーや型式は出さない。機種の種類と仕様の範囲までをしぼり、その先はメーカーの仕様書と試し加工で比べる。

**答え：**工作機械は、**①ワークの形（丸物なら旋盤系、角物ならマシニングセンタ系）**、**②大きさ（機械のクラスと仕様の範囲）**、**③精度（IT6・Ra 0.4 より厳しい、または焼入れ後なら研削）**、**④数量（1個あたりに使える時間から台数と自動化）**の順にしぼると、ほぼ決まる。下の選定ナビに条件を入れると、工程の流れと機種の候補、仕様の範囲、台数の目安を出す。

## 選定ナビ：条件を入れる

分かるところだけ入れればよい。形を選ぶと、よくある加工が先に選ばれる。図面の材料・寸法・公差・めっき・数量の書き込みは、いちばん上の欄にそのまま貼り付けて「読み取る」を押せば、フォームに入る（読み取った内容は下に出るので、違っていればフォームで直す）。結果は条件を変えるたびに変わる。

**結果の扱い**機種と仕様の範囲は、一般的な考え方による目安。同じ部品でも、工場の既存の設備、治具、工程の分け方、メーカーの機種の構成で答えは変わる。最後はメーカーの仕様書、干渉の確認、試し加工（テストカット）で確かめる。

## 選ぶ順番：形・大きさ・精度・数量

（図：機種は、ワークの形・大きさ・精度・数量の順にしぼると、ほぼ決まる。どのメーカーのどの型式かは、その後に仕様書と試し加工で比べる。）

機種の名前やメーカーから入ると、余裕を見すぎて大きい機械を選んだり、研削が要るのに旋盤だけで考えたりしやすい。ワークの条件から順に決めると、機種の種類と仕様の範囲は自然にしぼれる。メーカーを比べるのは、その後でよい。

## 形と加工で決まる機種

| ワークの形 | 主に使う機種 | こんなときは別の機種 |
|---|---|---|
| 軸・ピン | [NC旋盤](https://ygms3208.github.io/machine-tools/cnc-lathe/)（長いものは心押台・振れ止め） | 穴・溝・平面もあり多品種なら[複合加工機](https://ygms3208.github.io/machine-tools/turn-mill/)、φ32以下の細長い量産品は[主軸移動形自動旋盤](https://ygms3208.github.io/machine-tools/swiss-type-lathe/) |
| 円板・フランジ・リング | [NC旋盤](https://ygms3208.github.io/machine-tools/cnc-lathe/) | 外径 φ500 以上で短く重いものは[立形旋盤](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/) |
| 小径の旋削部品 | [主軸移動形自動旋盤](https://ygms3208.github.io/machine-tools/swiss-type-lathe/) | 短く太いものは NC旋盤＋バーフィーダ |
| パイプ・薄肉の筒 | [NC旋盤](https://ygms3208.github.io/machine-tools/cnc-lathe/)（管材をバーフィーダで送り、コレットで軽くつかむ） | 横穴があれば回転工具・Y軸・第2主軸付きのNC旋盤。数万個で形が変わらないなら、管の切断＋プレスの穴抜きのラインも比べる |
| 角物（1〜2面） | [立形マシニングセンタ](https://ygms3208.github.io/machine-tools/vertical-machining-center/) | 量産の多面加工は[横形マシニングセンタ](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)、長さ 1.3m を超える大物は[門形マシニングセンタ](https://ygms3208.github.io/machine-tools/double-column-machining-center/) |
| 曲面・斜めの面と穴 | [5軸マシニングセンタ](https://ygms3208.github.io/machine-tools/5-axis-machining-center/) | 量産で面の向きが決まっているなら横形MC＋治具 |
| 歯車 | NC旋盤（素材）→ [ホブ盤](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/) | 内歯車・段のすぐ近くの歯は[スカイビング盤](https://ygms3208.github.io/machine-tools/gear-skiving-machine/)、焼入れ後の精度は[歯車研削盤](https://ygms3208.github.io/machine-tools/gear-grinding-machine/) |
| 板金 | [レーザ加工機](https://ygms3208.github.io/machine-tools/laser-machine/) | 曲げは[プレスブレーキ](https://ygms3208.github.io/machine-tools/guide/bending/)、量産の打抜きは[プレス](https://ygms3208.github.io/machine-tools/guide/press-machines/) |

図面の形・公差・熱処理から、機械と工程の順番を読む考え方は[図面から加工工程を読む](https://ygms3208.github.io/machine-tools/guide/drawing-to-process/)で、1つの部品を通しで説明している。

## 大きさで決まる仕様の目安

機械の大きさは、ワークの寸法に「工具・治具・つかむ部分」の余裕を足して決める。次の表は仕様を考え始めるときの目安で、実際は干渉図と仕様書で確かめる。

| 機種 | 見る仕様 | ワークからの目安 |
|---|---|---|
| NC旋盤 | 最大加工径・加工長さ・チャック | 加工径はワークの外径の1.1倍以上。チャックは外径をつかむなら φ100 まで 6インチ、φ160 まで 8インチ、φ210 まで 10インチ、φ300 まで 12インチ（目安）。長さが径の4倍を超えたら心押台、10倍を超えたら振れ止め |
| 立形旋盤 | テーブル径・加工高さ・積載 | テーブル径はワークの外径以上。積載は治具を含めて重さの1.5倍 |
| 立形マシニングセンタ | X・Y・Z のストローク、積載 | X は長さ＋100mm、Y は幅＋100mm、主軸端からテーブルまではワークの高さ＋350mm（工具・ホルダ・治具の分） |
| 横形マシニングセンタ | パレットの大きさ・最大ワーク振り | パレットは 400・500・630・800・1000mm の段。振りはワークの対角の長さ（パレットが回るため）以上 |
| 5軸マシニングセンタ | テーブル径・最大ワーク振り・積載 | 振りはワークの対角以上。テーブルが傾く形は積載が数百kgまでのものが多い |
| 円筒研削盤 | 振り・センタ間距離 | 振りは外径の1.1倍以上、センタ間距離は長さ＋50mm 以上 |
| レーザ加工機 | 板の大きさ・出力 | 4×8（1250×2500mm）か 5×10（1525×3050mm）。軟鋼の板厚が 6mm まで 2〜3kW、12mm まで 4〜6kW、20mm まで 6〜12kW（目安） |

## 精度で決まる仕上げ：切削か研削か

| 求める精度 | 仕上げの目安 | 詳しく |
|---|---|---|
| 公差 ±0.02mm 以上、Ra 1.6 以上 | 切削（旋削・フライス）で仕上がる | [切削条件](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/) |
| 公差 ±0.01mm（IT7 前後）、Ra 0.8 | 切削の仕上げで届くことが多い。温度と工具の摩耗を管理する | [熱変位](https://ygms3208.github.io/machine-tools/guide/rigidity-thermal/) |
| 公差 ±0.005mm 以下（IT6 より厳しい）、Ra 0.4 以下 | 研削（円筒・内面・平面）。長い穴はホーニング | [研削条件](https://ygms3208.github.io/machine-tools/guide/grinding-conditions/) |
| 焼入れ後（HRC 45 以上） | 研削。公差と粗さが緩ければ CBN による焼入れ後の旋削、細かい形は放電加工 | [硬さと削り方](https://ygms3208.github.io/machine-tools/guide/hardness-conversion/) |

公差の記号の読み方は[はめあいと寸法公差](https://ygms3208.github.io/machine-tools/guide/fits-tolerances/)、粗さは[表面粗さ](https://ygms3208.github.io/machine-tools/guide/surface-roughness/)を参照。

## 数量で決まる台数と自動化

- 1か月に使える時間 ＝ 1日の稼働時間 × 稼働日 × 60 × 可動率（目安 0.85）（分）
- 1個あたりに使える時間 ＝ 1か月に使える時間 ÷ 月産（タクトタイム）
- 1工程に要る台数 ＝ その工程の1個の時間 ÷ 1個あたりに使える時間（切り上げ）

| 数量と品種 | 向く考え方 |
|---|---|
| 多品種・少量（月に数個〜数十個） | 段取りの短い汎用機。5軸・複合加工機で工程を集める。つかみ直しの多い部品から5軸へ移す（[5軸の使いどころ](https://ygms3208.github.io/machine-tools/guide/five-axis-utilization/)） |
| 中品種・中量（月に数百〜数千個） | 汎用機＋ロボット・ガントリーローダ・パレットチェンジャで無人化（[自動化の進め方](https://ygms3208.github.io/machine-tools/guide/automation-planning/)） |
| 少品種・大量（月に数万個） | 工程を分けてラインにする。1個1分を切るなら専用機・[トランスファーマシン](https://ygms3208.github.io/machine-tools/transfer-machine/)（[ラインの計画](https://ygms3208.github.io/machine-tools/guide/line-planning/)） |

同じ条件から、1個の時間・単価・ロットの金額まで出すなら[加工の見積りナビ](https://ygms3208.github.io/machine-tools/guide/quote-estimator/)に、問い合わせの文を貼り付ける。

## 例題：横穴のある鋼管のブッシュは、どの機械でつくるか

**答え：**外径φ32・肉厚1.5mm・長さ55mmの鋼管に、φ12の横穴を1つあけるブッシュを月8,000個。候補は**管を送って削る、回転工具とY軸と第2主軸の付いたNC旋盤**。1個につかえる時間は約122秒なので、1台で足りる見込みになる（目安）。数が10倍になったら、切断・穴あけ・角取りを分けたラインと比べ直す。

選び方の練習のためにつくった例題である。[例題を選定ナビで開く](?mat=steel&shape=pipe&D=32&L=55&H=32&ID=29&xd=12&tol=0.1&ra=3.2&qty=8000&mix=few&hrs=16&days=20&ct=0&lot=500&plt=8&ops=turn.xhole.plate#sn-nav)と、条件を変えて試せる。

（図：外径φ32・肉厚1.5mm の鋼管に、φ12 の横穴をあけるブッシュの例。寸法は説明のためにつくったもの。）

| 考える順番 | この例題では | ほかの部品で使うときの目安 |
|---|---|---|
| 1 管から始めるか、棒から始めるか | 棒から削ると、材料の約8割が切りくずになる。管から始める | 内径が外径の6割を超えたら、まず管の規格を見る |
| 2 外径と内径を削るか | 公差が±0.1なら、引抜きの管をそのまま使える見込み | 管の会社に、公差・真円度・内面の傷の約束を聞く |
| 3 つかみ方 | 肉厚は外径の約5%。全周からつかむコレットにする | 5%を下回る管は、強く締めるほど変形する（[薄いリングのつかみ方](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/)） |
| 4 横穴のあけ方 | φ6ほどのエンドミルを円に動かす。ばりが小さく、穴の径も直せる | 穴の径が外径の1/4までならドリルでもよい。大きい穴ほど円に動かす方法が向く |
| 5 ばり | 横穴の内側に残る。裏から取る工具か、後の工程のブラシ | 「ばりなし」の程度を、写真か見本で決める |
| 6 めっき | 亜鉛めっき8μmなら、外径は約0.016mm太る | 寸法の約束が、めっきの前か後かを書く |
| 7 台数 | 使える時間 16時間×20日×60×0.85＝16,320分。8,000個で割ると約122秒 | 1個の時間がこの値の8割を超えたら、2台目か工程の分割を考える |

1つの形だけを何年もつくるなら専用のラインが安く、形や長さが入れ替わるならNC旋盤を並べる方が段取りに強い（[ラインの計画](https://ygms3208.github.io/machine-tools/guide/line-planning/)）。

## 機種を決めた後に確かめること

- **仕様書**：[旋盤・研削盤の仕様書](https://ygms3208.github.io/machine-tools/guide/spec-lathe-grinder/)、[マシニングセンタの仕様書](https://ygms3208.github.io/machine-tools/guide/spec-machining-center/)の項目を順に。
- **取付けと干渉**：[取付・加工可否の確認](https://ygms3208.github.io/machine-tools/guide/workpiece-feasibility/)と[干渉図](https://ygms3208.github.io/machine-tools/guide/interference-diagram/)。
- **機種ごとの決め方**：[旋盤の仕様の決め方](https://ygms3208.github.io/machine-tools/guide/meeting-lathe/)ほか、[商談でよく聞かれる質問](https://ygms3208.github.io/machine-tools/guide/sales-qa/)。
- **精度と検収**：[精度検査](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/)と[据付け](https://ygms3208.github.io/machine-tools/guide/installation/)。
- **お金**：投資の回収と1個あたりの設備費は[自動化の進め方](https://ygms3208.github.io/machine-tools/guide/automation-planning/)の計算で。中古も候補なら[中古機の見方](https://ygms3208.github.io/machine-tools/guide/used-machines/)。

## 工作機械の選び方のよくある質問

**Q. NC旋盤と複合加工機、どちらを選ぶ？**

旋削のあとに穴・溝・平面がある部品で、品種が多く数量が少ないなら複合加工機（1回の段取りで終わる）。数量が多いなら、NC旋盤とマシニングセンタに工程を分けたほうが、1台が止まっても流れ、機械の値段も下がることが多い（[旋盤とマシニングセンタの違い](https://ygms3208.github.io/machine-tools/guide/lathe-vs-machining-center/)）。

**Q. 3軸と5軸、どちらが要る？**

曲面や斜めの穴があるなら5軸。角物の4〜5面を1回で削りたいときも5軸（3＋2軸の割出し）が効く。平面と穴が1〜2面なら3軸の立形で足りる（[3軸と5軸の違い](https://ygms3208.github.io/machine-tools/guide/3-axis-vs-5-axis/)）。

**Q. 大きめの機械を買っておけば安心？**

安心とは言えない。大きい機械は、小さい物では回転数や段取りで不利になり、場所と電気も増える。いちばん数の多い物に合わせ、たまに来る大物は外注と比べる（[旋盤の仕様の決め方](https://ygms3208.github.io/machine-tools/guide/meeting-lathe/)）。

**Q. 立形と横形のマシニングセンタはどう選ぶ？**

量産で多面を削るなら横形（切りくずが落ち、パレットで段取りが外に出せる）。1〜2面の少量なら立形。詳しくは[立形と横形の違い](https://ygms3208.github.io/machine-tools/guide/vertical-vs-horizontal-mc/)。

**Q. パイプに横穴がある部品は、旋盤とマシニングセンタのどちらで削る？**

数百個以上なら、回転工具・Y軸・第2主軸付きのNC旋盤で、端面から横穴・突切りまで1台で終えることが多い（移し替えがなく、横穴と端面の位置がずれない）。品種が1つで月に数万個なら、管の切断と、プレスでの穴抜きや専用の穴あけ機に分けるほうが速い。横穴が大きく肉が薄いときは、ドリルよりエンドミルの円弧補間のほうが、ばりと変形が小さい（目安）。

**Q. このナビにメーカーや型式が出ないのはなぜ？**

型式は毎年のように変わり、オプションで仕様も変わるため。このナビは機種の種類と仕様の範囲までをしぼり、その条件でメーカーに仕様書と見積りを求める使い方を想定している（[機種別のメーカーの例](https://ygms3208.github.io/machine-tools/guide/machine-tool-makers/)）。

## ほかのガイド

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [工作機械の歴史と業界：年表・分類・統計・トレンド INDUSTRY](https://ygms3208.github.io/machine-tools/guide/history-industry/)

- [汎用工作機械：汎用旋盤・フライス盤・ボール盤 CONVENTIONAL](https://ygms3208.github.io/machine-tools/guide/conventional-machines/)

- [中ぐり盤・ブローチ盤・ホーニング盤とは：そのほかの工作機械と、加工法の分類 OTHER MACHINE TOOLS](https://ygms3208.github.io/machine-tools/guide/other-machine-tools/)

- [工作機械メーカー一覧：機種別の代表的なメーカーと選び方 MACHINE TOOL MAKERS](https://ygms3208.github.io/machine-tools/guide/machine-tool-makers/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「工作機械の選び方：加工の条件から機種と仕様を決める選定ナビ」https://ygms3208.github.io/machine-tools/guide/machine-selection/（更新 2026-12-24、CC BY-NC 4.0）
