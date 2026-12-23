---
title: "複合加工機とは｜構造・仕組み・種類を図解｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/turn-mill/
description: "複合加工機とは、工作物を回して削る旋削と、工具を回して削るミーリング・穴あけを1台で行える工作機械である。旋削主体の機種では、旋削主軸に加えてB軸で傾くミーリング主軸を持つ。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-02
updated: 2026-12-24
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 複合加工機

複合加工機とは、工作物を回して削る旋削と、工具を回して削るミーリング・穴あけを1台で行える工作機械である。旋削主体の機種では、旋削主軸に加えてB軸で傾くミーリング主軸を持つ。

仕様の打ち合わせ・使い方・知っておくべきこと

（図：複合加工機の主な部位（模式図））

1. 1
**主軸（第1主軸）**工作物を回して旋削する
2. 2
**ミーリング主軸**回転工具で穴あけ・フライス加工をする
3. 3
**工作物**1台で旋削とミーリングを済ませる
4. 4
**ベッド**主軸台とコラムを支える土台
5. 5
**B軸**主軸頭を傾けて斜めの穴や面を加工する
6. 6
**第2主軸**工作物を持ち替えて裏側も加工する

## 軸の動きを3Dで見る

旋盤の X・Z に、工具主軸の Y と B（傾き）、第2主軸が加わります。動いている軸の名前が濃くなります。

[**複合加工機で旋削・キー溝・斜め穴を加工**操作を1ステップずつ体験する。間違えると起きるトラブル23件と、その原因・対策も読めますトレーニングを始める](https://ygms3208.github.io/machine-tools/turn-mill/training/)

[ほかの機械も含めたトラブル事例集を見る](https://ygms3208.github.io/machine-tools/troubles/)

## 構造と仕組み

旋削主体の複合加工機は、横形の[NC旋盤](https://ygms3208.github.io/machine-tools/cnc-lathe/)と同じく水平の旋削[主軸](https://ygms3208.github.io/machine-tools/components/spindle/)と[チャック](https://ygms3208.github.io/machine-tools/components/chuck/)を持ち、そこに工具を回転させるミーリング主軸を組み合わせた構造である。ミーリング主軸は[ATC](https://ygms3208.github.io/machine-tools/components/atc/)で工具を交換でき、マシニングセンタと同じ形式の[ツールホルダ](https://ygms3208.github.io/machine-tools/components/tool-holder/)を使う機種が多い。下側に[タレット](https://ygms3208.github.io/machine-tools/components/turret/)を追加し、2つの工具で同時に削る構成もある。

軸構成は、ミーリング主軸が動くX軸（径方向）・Y軸（上下方向）・Z軸（軸方向）の直線3軸に、ミーリング主軸を傾けるB軸と、旋削主軸の回転角を割り出すC軸を加えたものが基本である。旋削のときは旋削主軸で工作物を回し、ミーリング主軸を固定してバイトで削る。ミーリングのときはC軸で工作物の角度を決め、ミーリング主軸でエンドミルやドリルを回して削る。B軸を傾ければ斜め穴や傾斜面も削れ、5軸の同時制御で曲面を削れる機種もある。

多くの機種は第2主軸を持ち、加工の途中で工作物を受け渡して裏側も削る。素材を入れてから完成品を取り出すまでを1台で済ませる「工程集約」が最大の狙いである。C軸と回転工具を持つNC旋盤もミーリングはできるが、Y軸がないかストロークが小さく、B軸も持たないため、斜め方向の加工や重いミーリングには限界がある。

## 主な種類

| 種類 | 特徴 | 向いている加工 |
|---|---|---|
| 1主軸形 | 旋削主軸1本とB軸付きのミーリング主軸を持つ | 片側から削れる部品の工程集約 |
| 2主軸形 | 第2主軸で受け渡し、表裏を1台で完結させる | 両端に加工のある軸物・フランジ部品 |
| 下タレット付き | ミーリング主軸と下側のタレットで同時に削る | 旋削時間の長い部品の短サイクル化 |
| 長尺対応形 | 長い[ベッド](https://ygms3208.github.io/machine-tools/components/bed/)と心押し台・振止め（軸のたわみを抑える支え）を持つ | 長い軸物の旋削と溝・穴加工 |
| 立形の複合加工機 | [立形旋盤](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)にミーリング主軸やATCを組み合わせる | 大径で重いリング・円盤状の部品 |

## 仕様の見方

| 項目 | 意味 | 見るポイント |
|---|---|---|
| 振り・最大加工径・最大加工長さ | 旋削で扱える工作物の大きさ | ミーリング主軸やB軸を傾けたときの干渉で、実際の範囲が狭くなることがある |
| 旋削主軸の回転速度・出力 | 工作物を回す主軸の能力 | 第2主軸がある場合は、その能力も別に確認する |
| ミーリング主軸の回転速度・出力 | 回転工具を回す主軸の能力 | 旋削主軸より小さいことが多い。重いミーリングの比率で判断する |
| B軸の旋回範囲・割出し単位 | ミーリング主軸が傾く角度の範囲と細かさ | 斜め穴の角度に届くか。旋削にも使う場合は固定の方式も見る |
| Y軸ストローク | 中心から外れた位置での加工範囲 | 中心からずれた穴や平面が範囲に入るか |
| ATCの工具本数 | 工具マガジンに収納できる工具の数 | 旋削工具とミーリング工具を合わせて足りるか。工程を集めるほど多く要る |

## 得意な加工と自動車部品での例

複合加工機は、旋削した形状の上に穴・溝・平面・斜め穴が加わった部品を、つかみ替えなしで仕上げるのが得意である。つかみ替えによる位置ずれが生じないため、旋削面と穴の位置関係の精度を保ちやすい。

自動車分野では、量産の主力というより、試作品・少量品・生産設備の補修部品で使われることが多い。例えば、[変速機シャフト](https://ygms3208.github.io/parts/transmission-shaft/)の試作品で、外径の旋削、キー溝や平面のミーリング、油穴の斜め穴あけを1台で行う。[e-Axle減速機ギヤ](https://ygms3208.github.io/parts/e-axle-reduction-gear/)のブランクの試作や、[ターボチャージャー](https://ygms3208.github.io/parts/turbocharger/)のハウジングの試作、プレス金型に組み込むパンチなど円筒形の部品にも使われる。量産では、工程を分けた専用のラインと、品種の変更に強い複合加工機を、生産量に応じて使い分ける。

## 選ぶときのポイント

- まず何工程を1台にまとめるかを決め、その部品で使う工具本数、ミーリングの比率、両端加工の有無から機種の構成を絞る。
- B軸を傾けたときの工具とチャック・心押し台の干渉を、CAMや加工シミュレーションで事前に確かめる。
- 軸数が多いほどプログラムが複雑になるため、CAMの対応状況と作業者の教育期間も見込む。
- 1台に工程を集めるほど、故障したときの影響が大きくなる。量産に使う場合は代替の手段も考えておく。
- 旋削とミーリングでは発熱の仕方が違い、[熱変位](https://ygms3208.github.io/machine-tools/components/thermal-displacement/)の出方も変わる。補正の機能と、[機上計測](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)で確かめる方法を見ておく。

## 自動化との組み合わせ

複合加工機は1台で完成品まで仕上げるため、素材を入れて完成品を取り出すだけの単純な自動化と相性がよい。機械の横に多関節[ロボット](https://ygms3208.github.io/machine-tools/automation/robot-loading/)とワークストッカ（工作物の置き台）を置き、夜間に無人で多数の工作物を加工する構成が多い。軸物を棒材から削る場合は、[バーフィーダ](https://ygms3208.github.io/machine-tools/automation/bar-feeder/)を組み合わせる。

使う工具が多く工具寿命の管理が重要なため、工具の折損検知や、刃先の位置を自動で測るツールセッタを併用する。機上計測で基準位置や仕上がり寸法を確かめ、補正値を[NC装置](https://ygms3208.github.io/machine-tools/components/cnc/)に戻せば、無人運転中の寸法のばらつきを抑えられる。

## 参考

- JIS B 0105:2012 工作機械―名称に関する用語
- JIS B 6331-1:2022 数値制御旋盤及びターニングセンタ―試験条件―第1部：水平主軸をもつ機械の幾何精度

## 導入と運用の実務

複合加工機を入れるときの打ち合わせから、毎日の使い方、現場で押さえておくべき勘どころ、お客様からよく聞かれる質問の答え方まで。

カタログの線図の読み方：[主軸のトルク線図の見方](https://ygms3208.github.io/machine-tools/guide/spindle-torque-chart/)／[干渉図・動作範囲図の見方](https://ygms3208.github.io/machine-tools/guide/interference-diagram/)

実務ハンドブック：[切削条件の計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)／[切削工具](https://ygms3208.github.io/machine-tools/guide/cutting-tools/)／[ツールホルダ](https://ygms3208.github.io/machine-tools/guide/tool-holders/)／[ワーク保持](https://ygms3208.github.io/machine-tools/guide/workholding/)／[NCプログラム](https://ygms3208.github.io/machine-tools/guide/nc-programming/)／[仕様書の読み方](https://ygms3208.github.io/machine-tools/guide/spec-lathe-grinder/)／[仕様の決め方](https://ygms3208.github.io/machine-tools/guide/meeting-lathe/)／[はめあいと公差](https://ygms3208.github.io/machine-tools/guide/fits-tolerances/)／[表面粗さ](https://ygms3208.github.io/machine-tools/guide/surface-roughness/)／[ねじの下穴](https://ygms3208.github.io/machine-tools/guide/threads-tap-drill/)／[取付・加工可否の確認](https://ygms3208.github.io/machine-tools/guide/workpiece-feasibility/)／[選定ナビ](https://ygms3208.github.io/machine-tools/guide/machine-selection/)／[見積りナビ](https://ygms3208.github.io/machine-tools/guide/quote-estimator/)／[要求仕様書の書き方](https://ygms3208.github.io/machine-tools/guide/equipment-specification/)／[精度検査](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/)／[保全](https://ygms3208.github.io/machine-tools/guide/maintenance-basics/)／[油圧・空圧](https://ygms3208.github.io/machine-tools/guide/hydraulics/)／[安全](https://ygms3208.github.io/machine-tools/guide/safety/)／[据付け](https://ygms3208.github.io/machine-tools/guide/installation/)／[商談の細かい質問](https://ygms3208.github.io/machine-tools/guide/sales-qa/)

ITEMDECIDEPREPARE**旋削の能力**チャックの大きさ、最大加工径と長さ最大ワークの寸法**ミーリング主軸**回転数と出力、B軸（主軸を傾ける軸）の角度範囲キー溝・斜め穴・曲面の加工の有無**構成**第2主軸と下側の刃物台の要否両端の加工、工程の同時進行で短縮したい時間**工具マガジン**工具の本数1つのワークで使う工具の数と品種の数**CAMとシミュレーション**ポストプロセッサと機械シミュレーションの準備社内のCAM担当の有無**自動化**ローダやロボットでの材料の入れ替え1日の生産数

1. **暖機運転**
旋削主軸、ミーリング主軸、各軸を動かして温度を安定させる。
2. **チャックと爪の準備**
ワークに合わせて爪を準備する。
3. **工具の取付けと補正**
旋削工具とミーリング工具の両方を準備し、長さを測る。
4. **ワーク座標の設定**
旋削とミーリングで共通の基準を決める。
5. **シミュレーション**
主軸・刃物台・工具が当たらないかを、機械モデル込みで確認する。
6. **試運転**
第2主軸への受け渡しやB軸の旋回を、早送りを落として確かめる。
7. **加工と測定**
結果を補正値に反映する。

#### 干渉の危険が最も高い

主軸と刃物台が複数あり、互いに近づく。シミュレーションを省くと高額な衝突事故につながる。

#### B軸を傾けたときの工具長

主軸を傾けると、工具の長さが座標のどこに効くかが変わる。工具先端の補正の考え方を理解しておく。

#### ミーリングの剛性

ミーリング主軸は専用のマシニングセンタより剛性が低いことが多い。重い切削は条件を控えめにする。

#### 受け渡しのタイミング

第2主軸がワークをつかむ前に第1主軸が放すと落下する。プログラムで順番を確実にする。

#### 1台に集約するリスク

工程をまとめると段取りが減る一方、この機械が止まると全工程が止まる。保全と予備の計画を立てる。

**Q. Q旋盤とマシニングセンタの2台より、本当に得ですか。**

A工程を1台にまとめると、掴み替えによる精度のばらつき、運搬、待ち時間、仕掛品がなくなります。一方で1台が止まると全工程が止まります。部品と生産量をお聞きして、2台の場合と比較します。

**確認のポイント**得になるのは多品種・少量〜中量の複雑な部品が多い。量産の単純部品は専用機の組合せが有利なこともある。

**Q. Qミーリングの能力はマシニングセンタと同じですか。**

Aミーリング主軸の出力・剛性は専用のマシニングセンタより控えめな機種が多いです。重い切削が多い場合は、条件の目安をお出しして確認していただきます。

**確認のポイント**過大な期待を持たせない。テストカットが有効。

**Q. QプログラムやCAMはどうすればいいですか。**

A旋削とミーリングを組み合わせるため、CAMとシミュレーションの利用をおすすめします。ポストプロセッサの準備と、機械モデルの提供範囲を確認します。

**確認のポイント**干渉事故のリスクが高い機械。シミュレーションの準備は必須として話す。

**Q. Q衝突が怖いのですが。**

A機械モデルを使ったシミュレーション、NCの干渉チェック機能、試運転の手順を組み合わせて防ぎます。立上げ時の教育で、安全な試運転のやり方もお伝えします。

**確認のポイント**衝突したときの修理費の大きさも正直に伝える。

**Q. Q第2主軸や下刃物台は必要ですか。**

A両端の加工が必要な部品が多いなら第2主軸、上下の刃物台で同時に削ってサイクルタイムを縮めたいなら下刃物台が効きます。部品の工程を当てはめて判断します。

**確認のポイント**構成が複雑になるほど価格と習熟の負担が増える。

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

[主軸（スピンドル）](https://ygms3208.github.io/machine-tools/components/spindle/)[チャックとワーク保持](https://ygms3208.github.io/machine-tools/components/chuck/)[ATC（自動工具交換装置）](https://ygms3208.github.io/machine-tools/components/atc/)[ツールホルダと主軸テーパ](https://ygms3208.github.io/machine-tools/components/tool-holder/)[タレット](https://ygms3208.github.io/machine-tools/components/turret/)[ベッド・コラムと機械構造](https://ygms3208.github.io/machine-tools/components/bed/)[熱変位](https://ygms3208.github.io/machine-tools/components/thermal-displacement/)[NC装置](https://ygms3208.github.io/machine-tools/components/cnc/)

## 組み合わせる自動化・周辺機器

[機上計測・インプロセス計測](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)[ロボットによるワーク着脱](https://ygms3208.github.io/machine-tools/automation/robot-loading/)[バーフィーダ](https://ygms3208.github.io/machine-tools/automation/bar-feeder/)

## 旋盤のほかの機種

- [NC旋盤 NC旋盤とは、チャックでつかんだ工作物を主軸で回転させ、刃物台の工具をNC装置の指令で径方向と軸方向に動かして、外径・内径・端面・溝・ねじな…](https://ygms3208.github.io/machine-tools/cnc-lathe/)

- [立形旋盤 立形旋盤とは、主軸を垂直に置き、水平に回転するテーブル上に工作物を載せて回し、上方の刃物台の工具で外径・内径・端面を削る工作機械である。大径…](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)

- [主軸移動形自動旋盤 主軸移動形自動旋盤とは、棒材をつかんだ主軸が軸方向に動いて材料を送り出し、ガイドブッシュで支えたすぐ近くの位置で工具が削っていく自動旋盤であ…](https://ygms3208.github.io/machine-tools/swiss-type-lathe/)

---
出典：製造工程図鑑「複合加工機」https://ygms3208.github.io/machine-tools/turn-mill/（更新 2026-12-24、CC BY-NC 4.0）
