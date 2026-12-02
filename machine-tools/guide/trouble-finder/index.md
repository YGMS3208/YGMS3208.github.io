---
title: "困りごとから探す｜びびり・寸法のばらつき・工具の欠け・段取りの長さなどの逆引き｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/trouble-finder/
description: "工作機械の現場の困りごとから、原因の候補と読むべきページを引ける逆引き一覧。びびり、面粗さ、寸法のばらつき、熱、穴の位置、研削焼け、工具の欠けと抜け、切りくず、送り軸のアラーム、主軸の異音、チャックの把握力、段取りの長さ、稼働の低さ、衝突、安全。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-28
updated: 2026-12-01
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
| 朝と昼で寸法が違う | 暖機、室温、クーラントの温度 | [熱変位の見積り](https://ygms3208.github.io/machine-tools/guide/rigidity-thermal/#r-thermal) |
| 穴の位置がずれる | データムと治具の基準、位置決め精度 | [幾何公差](https://ygms3208.github.io/machine-tools/guide/gdt/#g-shop) |
| 真円度が悪い（研削） | センタ穴、速度比、砥石のバランス | [研削の症状と原因](https://ygms3208.github.io/machine-tools/guide/grinding-conditions/#g-trouble) |
| 研削焼けが出る | ドレス、比研削量、研削液 | [研削焼けの検査](https://ygms3208.github.io/machine-tools/guide/grinding-conditions/#g-burn) |
| クランプで工作物が変形する | クランプ力、受け方、締める順番 | [クランプ力の計算](https://ygms3208.github.io/machine-tools/guide/workholding/#w-force) |
| テーパの当たりが片寄る | 旋回角（半角か全角か）、モールステーパの比、中心高さ | [テーパの当たり](https://ygms3208.github.io/machine-tools/guide/taper-angles/#t-check) |

## 工具の困りごと

| 困りごと | まず見ること | 読むページ |
|---|---|---|
| 工具がすぐ摩耗する・欠ける | 傷み方を見る（逃げ面・欠け・溶着） | [工具の傷み方](https://ygms3208.github.io/machine-tools/guide/cutting-tools/#t-damage) |
| 工具がホルダから抜ける・滑る | 伝達トルク、脱脂、差込み長さ | [伝達トルク](https://ygms3208.github.io/machine-tools/guide/tool-holders/#h-torque) |
| 振れが大きい | 清掃、ホルダの種類、締付けトルク | [振れと寿命](https://ygms3208.github.io/machine-tools/guide/tool-holders/#h-runout) |
| 切りくずが絡む・詰まる | ブレーカの範囲、送り、クーラント | [切りくずの形](https://ygms3208.github.io/machine-tools/guide/cutting-tools/#t-chip) |
| 工具の長さが合わない | 工具長の方式、機内との差、温度 | [プリセッタの注意](https://ygms3208.github.io/machine-tools/guide/tool-presetter/#p-care) |

## 機械の困りごと

| 困りごと | まず見ること | 読むページ |
|---|---|---|
| 送り軸の過負荷アラーム | 負荷%の比較、カバー、潤滑、ボールねじ | [故障の診断表](https://ygms3208.github.io/machine-tools/guide/maintenance-basics/#m-diag) |
| 主軸の異音・発熱 | 潤滑、軸受、工具のバランス | [主軸の保全](https://ygms3208.github.io/machine-tools/guide/maintenance-basics/#m-spindle) |
| チャックの把握力が不安定 | 油圧、アキュムレータ、チャックの潤滑 | [チャックの圧力](https://ygms3208.github.io/machine-tools/guide/hydraulics/#y-pressure) |
| ボールバーの円がゆがむ | 反転の段差・45°の楕円・突起 | [円の読み方](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/#a-bb) |
| 検収で精度の値が合わない | 規格・測り方・不確かさ | [合否判定](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/#a-unc) |

## 段取り・運用の困りごと

| 困りごと | まず見ること | 読むページ |
|---|---|---|
| 段取りに時間がかかる | 内段取りと外段取り、調整 | [段取り替えの短縮](https://ygms3208.github.io/machine-tools/guide/setup-reduction/) |
| 機械が止まりがち・稼働が低い | 停止の理由、可動率、OEE | [OEE](https://ygms3208.github.io/machine-tools/guide/line-planning/#l-oee) |
| プログラムで衝突しそう | シミュレーション、エアカット | [動かす前の確かめ方](https://ygms3208.github.io/machine-tools/guide/nc-programming/#n-check) |
| 段取り中が危ない | 運転モード、インタロック | [運転モードと扉](https://ygms3208.github.io/machine-tools/guide/safety/#s-mode) |
| 大きいワークが「載らない」と言われた | 振り（カバー）と爪の張出し、旋回・割出しのときの干渉 | [カバー振りとワーク最大外径](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/#i-swing) |
| 薄いリングの穴が三角形にゆがむ | 外周の締めすぎ。端面押さえ・治具・爪の数 | [薄物ワークの取り付け](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/#i-thin) |
| 長い工具・大径工具が入らない | 最大工具長さ・隣接工具なしの径、テーブル上面〜主軸端面 | [ATC の仕様](https://ygms3208.github.io/machine-tools/guide/spec-machining-center/#m-atc) |
| 据え付けたら精度が出ない | レベル、基礎、輸送金具、温度 | [レベル出しと再調整](https://ygms3208.github.io/machine-tools/guide/installation/#i-level) |

## ほかのガイド

- [工作機械の保全：点検表・状態監視・故障の診断 MAINTENANCE](https://ygms3208.github.io/machine-tools/guide/maintenance-basics/)

- [油圧・空圧ユニット：工作機械を支える力の源 HYDRAULICS](https://ygms3208.github.io/machine-tools/guide/hydraulics/)

- [工作機械の安全：運転モード・インターロック・法令と規格 SAFETY](https://ygms3208.github.io/machine-tools/guide/safety/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「困りごとから探す」https://ygms3208.github.io/machine-tools/guide/trouble-finder/（更新 2026-12-01、CC BY-NC 4.0）
