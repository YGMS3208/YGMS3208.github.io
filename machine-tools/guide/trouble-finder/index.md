---
title: "困りごとから探す｜びびり・寸法のばらつき・工具の欠け・段取りの長さなどの逆引き｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/trouble-finder/
description: "工作機械の現場の困りごとから、原因の候補と読むべきページを引ける逆引き一覧。びびり、面粗さ、寸法のばらつき、熱、穴の位置、研削焼け、工具の欠けと抜け、切りくず、送り軸のアラーム、主軸の異音、チャックの把握力、段取りの長さ、稼働の低さ、衝突、安全。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-28
updated: 2026-12-24
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 困りごとから探す

びびる、寸法がばらつく、工具がすぐ欠ける、段取りが長い。現場の困りごとから、まず見ることと、読むべきページを引ける逆引きの一覧。機種ごとの実際の事例は、トラブル事例集でさらに探せる。

症状から、まず見ることと、詳しく読むページを並べた。同じ症状でも原因は複数あることが多いので、「まず見ること」を順に確かめる。機種ごとの実際の事例は[トラブル事例集](https://ygms3208.github.io/machine-tools/troubles/)に381件ある。

## 品質の困りごと

| 困りごと | まず見ること | 読むページ |
|---|---|---|
| びびる・面に模様が出る | 突出し、回転数、工具の刃数、保持 | [びびりを避ける](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/#c-chatter) |
| 面が粗い | 送りとノーズR（理論粗さ）、工具の摩耗、振れ | [理論粗さの計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/#c-basic) |
| 寸法がばらつく | 繰返し精度、熱、保持、工具の摩耗 | [熱変位](https://ygms3208.github.io/machine-tools/guide/rigidity-thermal/#r-thermal) |
| ねじゲージが入らない・タップが折れる | 下穴径（ひっかかり率）、タップの種類、止まり穴の深さ | [ねじの下穴径](https://ygms3208.github.io/machine-tools/guide/threads-tap-drill/#td-rate) |
| はめあいがきつい・ゆるい | 公差の記号の読み違い、測る温度、めっきの厚さ | [はめあいと寸法公差](https://ygms3208.github.io/machine-tools/guide/fits-tolerances/#ft-shop) |
| 図面の粗さ（Ra・Rz・▽）が分からない | Ra と Rz の違い、古い三角記号、カットオフ | [表面粗さ](https://ygms3208.github.io/machine-tools/guide/surface-roughness/#sr-old) |
| 朝と昼で寸法が違う | 暖機、室温、クーラントの温度 | [熱変位の見積り](https://ygms3208.github.io/machine-tools/guide/rigidity-thermal/#r-thermal) |
| 穴の位置がずれる | データムと治具の基準、位置決め精度 | [幾何公差](https://ygms3208.github.io/machine-tools/guide/gdt/#g-shop) |
| 真円度が悪い（研削） | センタ穴、速度比、砥石のバランス | [研削の症状と原因](https://ygms3208.github.io/machine-tools/guide/grinding-conditions/#g-trouble) |
| 研削焼けが出る | ドレス、比研削量、研削液 | [研削焼けの検査](https://ygms3208.github.io/machine-tools/guide/grinding-conditions/#g-burn) |
| クランプで工作物が変形する | クランプ力、受け方、締める順番 | [クランプ力の計算](https://ygms3208.github.io/machine-tools/guide/workholding/#w-force) |
| テーパの当たりが片寄る | 旋回角（半角か全角か）、モールステーパの比、中心高さ | [テーパの当たり](https://ygms3208.github.io/machine-tools/guide/taper-angles/#t-check) |
| 旋削でテーパになる・寸法が少しずつ動く | 工作物のたわみと心押し、刃先の摩耗、熱 | [旋削の加工不良](https://ygms3208.github.io/machine-tools/guide/defects-turning/#t-size) |
| エンドミルで壁が倒れる・段差が出る | 工具のたわみ（突出し）、補正値、熱 | [エンドミル加工の不良](https://ygms3208.github.io/machine-tools/guide/defects-milling/#m-size) |
| 穴が大きい・曲がる・タップが折れる | ドリルの振れ、食い付き、下穴、同期 | [穴あけ・タップの不良](https://ygms3208.github.io/machine-tools/guide/defects-drilling/) |
| 測るたびに寸法が違う | 温度（20℃）、測り方、測定器の校正 | [寸法と測定のトラブル](https://ygms3208.github.io/machine-tools/guide/defects-measurement/) |
| 夜の無人運転で寸法が外れる | 削った順に並べて、動き方の形を見る（摩耗・温度・載せ方） | [寸法のずれの読み方](https://ygms3208.github.io/machine-tools/guide/unattended-accuracy/#a-five) |
| 深く削ると寸法や面が変わる（門形・立旋盤） | ラムの突出し、サドルの姿勢。突出しを短く、または深さごとに補正 | [サドルとラムの役割](https://ygms3208.github.io/machine-tools/guide/saddle/) |
| 歯車の歯厚がそろわない | ホブの切込み・シフト・取付けの振れ。測る方法と温度 | [歯厚の測り方](https://ygms3208.github.io/machine-tools/guide/gear-measurement/) |

## 工具の困りごと

| 困りごと | まず見ること | 読むページ |
|---|---|---|
| 工具がすぐ摩耗する・欠ける | 傷み方を見る（逃げ面・欠け・溶着） | [工具の傷み方](https://ygms3208.github.io/machine-tools/guide/cutting-tools/#t-damage) |
| 工具がホルダから抜ける・滑る | 伝達トルク、脱脂、差込み長さ | [伝達トルク](https://ygms3208.github.io/machine-tools/guide/tool-holders/#h-torque) |
| 振れが大きい | 清掃、ホルダの種類、締付けトルク | [振れと寿命](https://ygms3208.github.io/machine-tools/guide/tool-holders/#h-runout) |
| 切りくずが絡む・詰まる | ブレーカの範囲、送り、クーラント | [切りくずの形](https://ygms3208.github.io/machine-tools/guide/cutting-tools/#t-chip) |
| ステンレス・チタンで工具がすぐ傷む | 加工硬化と熱。送りを小さくしすぎない、速度を下げる、クーラント | [被削材の削りやすさ](https://ygms3208.github.io/machine-tools/guide/work-materials/#w-why) |
| クーラントがにおう・泡が出る・さびる | 濃度・pH・混入油の管理 | [クーラントのトラブル](https://ygms3208.github.io/machine-tools/guide/defects-coolant/) |
| クーラントが泡立つ・タンクからあふれる | 濃度・液の高さ・吸い込みの空気・洗剤の混入 | [クーラントの濃度の管理](https://ygms3208.github.io/machine-tools/guide/unattended-maintenance/#u-coolant) |
| 工具の長さが合わない | 工具長の方式、機内との差、温度 | [プリセッタの注意](https://ygms3208.github.io/machine-tools/guide/tool-presetter/#p-care) |

## 機械の困りごと

| 困りごと | まず見ること | 読むページ |
|---|---|---|
| 送り軸の過負荷アラーム | 負荷%の比較、カバー、潤滑、ボールねじ | [故障の診断表](https://ygms3208.github.io/machine-tools/guide/maintenance-basics/#m-diag) |
| 主軸の異音・発熱 | 潤滑、軸受、工具のバランス | [主軸の保全](https://ygms3208.github.io/machine-tools/guide/maintenance-basics/#m-spindle) |
| チャックの把握力が不安定 | 油圧、アキュムレータ、チャックの潤滑 | [チャックの圧力](https://ygms3208.github.io/machine-tools/guide/hydraulics/#y-pressure) |
| ボールバーの円がゆがむ | 反転の段差・45°の楕円・突起 | [円の読み方](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/#a-bb) |
| 検収で精度の値が合わない | 規格・測り方・不確かさ | [合否判定](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/#a-unc) |
| パレット交換の後に位置がずれる | 座面の切粉・乾いたクーラント、洗浄とエアブロー | [パレットの座面を守る](https://ygms3208.github.io/machine-tools/guide/unattended-maintenance/#u-seat) |
| リニアスケールの異常・主軸の錆が続く | 圧縮空気の水・油・錆（ドライヤ・フィルタ・配管） | [圧縮空気の管理](https://ygms3208.github.io/machine-tools/guide/unattended-maintenance/#u-air) |

## 段取り・運用の困りごと

| 困りごと | まず見ること | 読むページ |
|---|---|---|
| 段取りに時間がかかる | 内段取りと外段取り、調整 | [段取り替えの短縮](https://ygms3208.github.io/machine-tools/guide/setup-reduction/) |
| 品種が多く、治具の載せ替えばかりしている | つかむ足の寸法を部品どうしでそろえる | [素材の足の共通化](https://ygms3208.github.io/machine-tools/guide/five-axis-utilization/#f-common) |
| 素材費が高い（チタン・インコネル） | つかみ代を減らす方式 | [つかみ代の素材費の計算](https://ygms3208.github.io/machine-tools/guide/stock-grip/#g-calc) |
| 機械が止まりがち・稼働が低い | 停止の理由、可動率、OEE | [OEE](https://ygms3208.github.io/machine-tools/guide/line-planning/#l-oee) |
| プログラムで衝突しそう | シミュレーション、エアカット | [動かす前の確かめ方](https://ygms3208.github.io/machine-tools/guide/nc-programming/#n-check) |
| 段取り中が危ない | 運転モード、インタロック | [運転モードと扉](https://ygms3208.github.io/machine-tools/guide/safety/#s-mode) |
| 大きいワークが「載らない」と言われた | 爪や治具の端まで含めた円の大きさ、傾けたときの干渉 | [カバーの内径と載せられる外径](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/#i-swing) |
| 薄いリングの穴が三角形にゆがむ | 締めた形のまま仕上がっている。締めずに支える方法へ | [薄いリングの支え方](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/#i-thin) |
| 長い工具・大径工具が入らない | 最大工具長さ・隣接工具なしの径、テーブル上面〜主軸端面 | [ATC の仕様](https://ygms3208.github.io/machine-tools/guide/spec-machining-center/#m-atc) |
| 据え付けたら精度が出ない | レベル、基礎、輸送金具、温度 | [レベル出しと再調整](https://ygms3208.github.io/machine-tools/guide/installation/#i-level) |

## 図面と見積りの困りごと

| 困りごと | まず見ること | 読むページ |
|---|---|---|
| 図面の問い合わせが何往復もかかる | 図面で答えられることはその場で。決められないことだけをまとめて1回で | [図面の問い合わせの仕方](https://ygms3208.github.io/machine-tools/guide/drawing-inquiry/#di-flow) |
| 見積りの前に何を確かめればよいか分からない | 版・数量・材料・普通公差・基準・めっきの前後など20項目 | [確かめる20の項目](https://ygms3208.github.io/machine-tools/guide/drawing-inquiry/#di-20) |
| 公差が書いていない寸法をどうするか | 表題欄の普通公差（JIS B 0405 の f・m・c・v） | [普通公差の表](https://ygms3208.github.io/machine-tools/guide/drawing-dimensions/#dd-general) |
| キリ・ザグリ・深さの指示が読めない | 直径→種類→深さの順に読む | [穴の指示の読み方](https://ygms3208.github.io/machine-tools/guide/drawing-dimensions/#dd-holes) |
| 加工の値段が高い・会社で倍ちがう | 公差・内側の角R・つかみ直しの回数・数量 | [値段を上げる10の指示](https://ygms3208.github.io/machine-tools/guide/drawing-cost/#dc-ten) |
| 図面からどの機械でつくるか分からない | 形が機械を、公差が仕上げを、熱処理が順番を決める | [形と機械の対応](https://ygms3208.github.io/machine-tools/guide/drawing-to-process/#dp-map) |
| 背の高い工作物が立旋盤に入るか分からない | 敷き板＋工作物＋逃げ＋工具の足し算 | [高さの足し算](https://ygms3208.github.io/machine-tools/guide/meeting-vertical-lathe/#v-long) |
| 見積りの金額が会社ごとに大きく違う | 依頼の条件がそろっていない。範囲と対象外、検収の条件を同じ紙で渡す | [要求仕様書の書き方](https://ygms3208.github.io/machine-tools/guide/equipment-specification/) |
| 短い問い合わせの文から見積りを早く出したい | 工程を決め、1個の時間×時間単価＋段取り÷ロット数＋材料で出す。書いていないことを確かめる | [加工の見積りナビ](https://ygms3208.github.io/machine-tools/guide/quote-estimator/#qn-nav) |

## ほかのガイド

- [旋削の加工不良と対策：寸法ばらつき・テーパ・面粗さ・びびり・切りくず DEFECTS: TURNING](https://ygms3208.github.io/machine-tools/guide/defects-turning/)

- [フライス・エンドミル加工の不良と対策：びびり・段差・壁の倒れ・平面度・工具折損 DEFECTS: MILLING](https://ygms3208.github.io/machine-tools/guide/defects-milling/)

- [穴あけ・タップの不良と対策：穴径・曲がり・位置ずれ・ドリル折損・タップ折れ DEFECTS: DRILLING & TAPPING](https://ygms3208.github.io/machine-tools/guide/defects-drilling/)

- [研削の不良と対策：研削焼け・びびり模様・真円度・テーパ・面粗さ DEFECTS: GRINDING](https://ygms3208.github.io/machine-tools/guide/defects-grinding/)

- [寸法と測定のトラブル：測るたびに違う・機上と測定室の差・朝と昼の差 DEFECTS: MEASUREMENT](https://ygms3208.github.io/machine-tools/guide/defects-measurement/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「困りごとから探す」https://ygms3208.github.io/machine-tools/guide/trouble-finder/（更新 2026-12-24、CC BY-NC 4.0）
