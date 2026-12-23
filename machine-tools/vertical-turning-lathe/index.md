---
title: "立形旋盤とは｜構造・仕組み・種類を図解｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/vertical-turning-lathe/
description: "立形旋盤とは、主軸を垂直に置き、水平に回転するテーブル上に工作物を載せて回し、上方の刃物台の工具で外径・内径・端面を削る工作機械である。大径で重い部品の旋削に使われる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-02
updated: 2026-12-24
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 立形旋盤

立形旋盤とは、主軸を垂直に置き、水平に回転するテーブル上に工作物を載せて回し、上方の刃物台の工具で外径・内径・端面を削る工作機械である。大径で重い部品の旋削に使われる。

仕様の打ち合わせ・使い方・知っておくべきこと

（図：立形旋盤の主な部位（模式図））

1. 1
**クロスレール**刃物台を左右（X）に案内する横けた
2. 2
**ラム**刃物台を上下（Z）に動かす
3. 3
**工具**バイトで端面・内外径を削る
4. 4
**工作物**大径で重い円盤・リング状の部品
5. 5
**テーブル（チャック）**工作物を載せて回す
6. 6
**コラム**クロスレールを支える柱
7. 7
**ベッド**テーブルとコラムを支える土台
8. 8
**サドル**ラムを抱えて、クロスレールの上を左右（X）に動く。[サドルの役割](https://ygms3208.github.io/machine-tools/guide/saddle/)

## 軸の動きを3Dで見る

テーブルが工作物を載せて回り、刃物台が左右（X）、ラムが上下（Z）、クロスレールが上下（W）に動きます。

[**立形旋盤で大径リングを削る**操作を1ステップずつ体験する。間違えると起きるトラブル20件と、その原因・対策も読めますトレーニングを始める](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/training/)

[ほかの機械も含めたトラブル事例集を見る](https://ygms3208.github.io/machine-tools/troubles/)

## 構造と仕組み

立形旋盤は、[ベッド](https://ygms3208.github.io/machine-tools/components/bed/)の上に水平の回転テーブルを置き、その上に[チャック](https://ygms3208.github.io/machine-tools/components/chuck/)や面板（工作物を爪やボルトで固定する円板）を取り付けた構造である。[主軸](https://ygms3208.github.io/machine-tools/components/spindle/)は垂直方向を向き、[主軸軸受](https://ygms3208.github.io/machine-tools/components/spindle/)がテーブルと工作物の重さを下から受け止める。工作物の重さが真下にかかるため、大径で重い部品でも取付けが安定し、回転時の振れも抑えやすい。

刃物台はテーブルの上方にあり、コラム（柱）やクロスレール（横けた）に沿って動く。工具が径方向に動く軸をX軸、上下方向に動く軸をZ軸とし、2軸の同時制御で外径・内径・端面・テーパを削る。小形機では[タレット](https://ygms3208.github.io/machine-tools/components/turret/)、大形機ではラム（上下に伸び縮みする角柱状の刃物台）を使うことが多い。[サーボモータ](https://ygms3208.github.io/machine-tools/components/servo-motor/)と[ボールねじ](https://ygms3208.github.io/machine-tools/components/ball-screw/)で送る点は、横形の[NC旋盤](https://ygms3208.github.io/machine-tools/cnc-lathe/)と同じである。

横形のNC旋盤と比べると、工作物をクレーンや[ロボット](https://ygms3208.github.io/machine-tools/automation/robot-loading/)で上から載せ降ろしでき、重力で座面に着くので取付けの再現性を出しやすい。一方、長い軸物には向かず、径が大きく高さの低い部品が主な対象になる。主軸を上に置き、主軸側のチャックで工作物をつかみ上げて削る倒立形もある。

## 主な種類

| 種類 | 特徴 | 向いている加工 |
|---|---|---|
| 単柱形 | コラムが1本で、刃物台が片側から張り出す。設置面積が小さい | 中小径の部品の旋削 |
| 門形（2柱形） | 2本のコラムにクロスレールを渡す。剛性が高く大径に対応する | 大径・大質量部品の重切削 |
| 倒立形 | 主軸が上にあり、工作物をつかみ上げて削る。切りくずが下に落ちる | 中小物の量産。搬送を簡素にしたいライン |
| ミーリング機能付き | テーブルのC軸割出しと回転工具を持つ | 旋削後の穴あけ・タップ・平面の追加工 |
| 2主軸形 | 2つのテーブルを1台に並べ、同時加工や表裏の加工を行う | 量産部品の工程集約 |

## 仕様の見方

| 項目 | 意味 | 見るポイント |
|---|---|---|
| 振り | テーブル上で干渉せずに回せる工作物の最大直径 | 工作物の外径に加えて、爪やクランプ具の張出しも入るか |
| 最大加工径・最大加工高さ | 実際に削れる直径と高さ | 工具の長さと刃物台の上下ストロークを含めて確認する |
| テーブル径・チャックサイズ | 工作物を載せる台またはチャックの大きさ | 工作物の座面の大きさと把持方法に合うか |
| テーブル積載質量 | テーブルに載せられる工作物と治具の合計質量 | 治具の質量も含め、余裕をもって選ぶ |
| 主軸回転速度・主軸出力 | テーブルの最高回転速度と駆動モータの出力 | 大径部品は低い回転速度でも周速が高くなるため、最高回転速度より低速域のトルクが重要になる |
| ストローク | 刃物台のX軸・Z軸の移動量 | 内径の奥まで工具が届くか |

## 得意な加工と自動車部品での例

立形旋盤は、径が大きく高さの低い円盤状・リング状の部品を、外径・内径・端面まとめて仕上げるのが得意である。重さで工作物が座面に密着するため、横形よりも取付けの姿勢がばらつきにくい。

自動車部品では、[アルミホイール](https://ygms3208.github.io/parts/aluminum-wheel/)のリム（[タイヤ](https://ygms3208.github.io/parts/tire/)が付く外周部）とディスク面の旋削が代表例で、表と裏を2工程に分けて削る。[モータ・e-Axleハウジング](https://ygms3208.github.io/parts/e-axle-housing/)では、ステータ（固定子）を収める内径と軸受穴を削り、両者の同軸度を出す。倒立形は、[ブレーキディスクロータ](https://ygms3208.github.io/parts/brake-rotor/)、[デフケース](https://ygms3208.github.io/parts/differential-case/)、[変速機ギヤ](https://ygms3208.github.io/parts/transmission-gear/)のブランクなどの量産に使われる。薄肉のアルミ部品は把持力で変形しやすいため、爪の形と締付け力の調整が精度を左右する。

## 選ぶときのポイント

- 工作物の外径・高さ・質量から、振り・最大加工高さ・テーブル積載質量を決める。治具の質量も加えて考える。
- 大径部品が中心なら、最高回転速度より低速域のトルクとテーブルまわりの剛性を重視する。
- 中小物の量産では、倒立形にすると工作物の受け取りとチャッキングを機械自身で行え、搬送装置を簡素にできる。
- 穴あけや平面の追加工が多い場合は、ミーリング機能付きを選ぶと別工程を減らせる。
- 薄肉部品では、把持力を細かく設定できるチャックや、変形を抑える専用の爪を用意できるかを確認する。
- クレーンやロボットでの載せ降ろしを前提に、機械上方の空間と扉の開口の広さを確認する。

## 自動化との組み合わせ

立形旋盤は上から工作物を載せ降ろしできるため、[ガントリーローダ](https://ygms3208.github.io/machine-tools/automation/gantry-loader/)や多関節ロボットとの相性がよい。倒立形では、主軸自体が移動して搬入位置の工作物をつかみ上げ、加工後に搬出位置へ置く方式があり、ローダを別に設けずに搬送と加工をつなげられる。

大形機では、工作物をパレットごと交換する[パレットチェンジャ](https://ygms3208.github.io/machine-tools/automation/pallet-changer/)を付け、加工中に機外で次の段取りを進めることがある。[機上計測](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)で内径や端面の位置を測り、補正してから仕上げ加工に入る使い方も多い。

## 参考

- JIS B 0105:2012 工作機械―名称に関する用語
- JIS B 6331-2:2013 数値制御旋盤及びターニングセンタ―検査条件―第2部：垂直工作主軸をもつ機械の静的精度

## 導入と運用の実務

立形旋盤を入れるときの打ち合わせから、毎日の使い方、現場で押さえておくべき勘どころ、お客様からよく聞かれる質問の答え方まで。

カタログの線図の読み方：[主軸のトルク線図の見方](https://ygms3208.github.io/machine-tools/guide/spindle-torque-chart/)／[干渉図・動作範囲図の見方](https://ygms3208.github.io/machine-tools/guide/interference-diagram/)

実務ハンドブック：[切削条件の計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)／[切削工具](https://ygms3208.github.io/machine-tools/guide/cutting-tools/)／[ツールホルダ](https://ygms3208.github.io/machine-tools/guide/tool-holders/)／[ワーク保持](https://ygms3208.github.io/machine-tools/guide/workholding/)／[NCプログラム](https://ygms3208.github.io/machine-tools/guide/nc-programming/)／[仕様書の読み方](https://ygms3208.github.io/machine-tools/guide/spec-lathe-grinder/)／[仕様の決め方](https://ygms3208.github.io/machine-tools/guide/meeting-vertical-lathe/)／[サドルとラム](https://ygms3208.github.io/machine-tools/guide/saddle/)／[はめあいと公差](https://ygms3208.github.io/machine-tools/guide/fits-tolerances/)／[表面粗さ](https://ygms3208.github.io/machine-tools/guide/surface-roughness/)／[ねじの下穴](https://ygms3208.github.io/machine-tools/guide/threads-tap-drill/)／[取付・加工可否の確認](https://ygms3208.github.io/machine-tools/guide/workpiece-feasibility/)／[選定ナビ](https://ygms3208.github.io/machine-tools/guide/machine-selection/)／[見積りナビ](https://ygms3208.github.io/machine-tools/guide/quote-estimator/)／[要求仕様書の書き方](https://ygms3208.github.io/machine-tools/guide/equipment-specification/)／[精度検査](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/)／[保全](https://ygms3208.github.io/machine-tools/guide/maintenance-basics/)／[油圧・空圧](https://ygms3208.github.io/machine-tools/guide/hydraulics/)／[安全](https://ygms3208.github.io/machine-tools/guide/safety/)／[据付け](https://ygms3208.github.io/machine-tools/guide/installation/)／[商談の細かい質問](https://ygms3208.github.io/machine-tools/guide/sales-qa/)

ITEMDECIDEPREPARE**加工範囲**テーブル径、最大の振り（回せる径）、最大の高さ最大ワークの外径と高さ**積載と重心**積載質量と、重心がずれたワークの回転ワークの質量、形の偏り**テーブル**最高回転数とトルク大径の荒加工と小径の仕上げの両方**刃物台**ラム式・タレット式・ATC、ミーリングや穴あけ（C軸）の要否横穴やボルト穴を立形旋盤で削るか**チャック**爪を1本ずつ動かせる単動チャックか、そろって動く連動チャックか偏ったワークや鋳物の有無**搬入**クレーン、床のピット、ワークの置き場工場のクレーン能力

1. **吊り込み**
クレーンでワークをテーブル中央に載せる。
2. **把握と芯出し**
爪で仮に締め、ダイヤルゲージで外周の振れを見ながら、単動爪を1本ずつ調整して芯を出す。
3. **回転の確認**
重心のずれを確かめ、回転数の上限を決めてからゆっくり回す。
4. **工具の取付け**
工具を付け、刃先の位置を補正に入れる。
5. **荒加工**
大きく削り取る。
6. **締め直し**
削ったことで出たひずみを逃がすため、爪を一度ゆるめて締め直す。
7. **仕上げ加工と測定**
仕上げの後、外径・内径・高さを測る。

#### 大径は遠心力が大きい

同じ回転数でも、径が大きいほど周速と遠心力は大きくなる。重心のずれたワークは回転数を下げて回す。

#### 単動チャックの芯出し

向かい合う爪を交互に少しずつ動かして振れを詰める。慣れが要る作業で、段取り時間を大きく左右する。

#### 薄肉リングの変形

強く締めると楕円につぶれ、外すと戻って真円度が崩れる。締め付けを分散させる爪や、仕上げ前の締め直しで防ぐ。

#### 大量の切りくず

長い切りくずが大量に出るため、ブレーカの選定と、切りくずの排出を考える。

#### 回転体に近づかない

テーブルが回っている間は、ワークや爪に手を近づけない。重いワークの吊り作業も含め、安全手順を決めておく。

**Q. Q横形の旋盤ではなく立形にする理由は何ですか。**

A大径で重いワークをテーブルに置くだけで安定して支えられ、自重によるたわみや芯出しの手間が少ないからです。外径に対して長さの短い、リングや円盤状の部品に向きます。

**確認のポイント**長い軸は横形のほうが有利。部品の形で判断する。

**Q. Q偏ったワークでも回せますか。**

A重心のずれと質量から、回せる回転数の上限を確認します。バランスウェイトの使い方や、単動チャックでの芯出しもご説明します。

**確認のポイント**回転数の上限は安全に直結する。制限を明確に伝える。

**Q. Qミーリングや穴あけもできますか。**

AC軸と回転工具を備えた機種なら、ボルト穴やキー溝も同じ取付けで加工できます。取り込める工程と、専用のミーリング機に比べた能力の差もお伝えします。

**確認のポイント**重い切削はミーリング専用機のほうが有利な場合がある。

**Q. Q段取りに時間がかかるのですが。**

A単動チャックの芯出し、工具の準備、爪の交換のどこに時間がかかっているかを伺い、爪の自動交換、機内計測による芯出し支援、工具の自動交換などで短縮をご提案します。

**確認のポイント**大物は段取りが加工時間の大部分を占めることもある。現状の時間配分を聞く。

**Q. Q薄いリングを削ると楕円になってしまいます。**

A把握による変形が原因のことが多いため、爪の形と数、把握力、荒加工後の締め直しの手順をご提案します。必要ならテストカットで確認します。

**確認のポイント**機械の精度の問題と、保持方法の問題を切り分けて説明する。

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

[ベッド・コラムと機械構造](https://ygms3208.github.io/machine-tools/components/bed/)[チャックとワーク保持](https://ygms3208.github.io/machine-tools/components/chuck/)[主軸（スピンドル）](https://ygms3208.github.io/machine-tools/components/spindle/)[タレット](https://ygms3208.github.io/machine-tools/components/turret/)[サーボモータとリニアモータ](https://ygms3208.github.io/machine-tools/components/servo-motor/)[ボールねじ](https://ygms3208.github.io/machine-tools/components/ball-screw/)

## 組み合わせる自動化・周辺機器

[ロボットによるワーク着脱](https://ygms3208.github.io/machine-tools/automation/robot-loading/)[ガントリーローダ](https://ygms3208.github.io/machine-tools/automation/gantry-loader/)[パレットチェンジャ（APC）とパレットストッカ](https://ygms3208.github.io/machine-tools/automation/pallet-changer/)[機上計測・インプロセス計測](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)

## 部品工場での使われ方

製造工程図鑑では、立形旋盤が自動車・舶用エンジン・DC向け非常用発電の26の工程・21の部品で使われています。

- [電動化ユニット モータ・e-Axleハウジング アルミ合金（ADC12） 5 OPS DRAWINGS](https://ygms3208.github.io/parts/e-axle-housing/)

- [電動化ユニット 動力分割機構（遊星歯車） 肌焼鋼（SCr420H・SCM420H）・焼結合金（キャリア） 8 OPS](https://ygms3208.github.io/parts/power-split-device/)

- [タイヤ・ホイール アルミホイール アルミ合金（AC4CH） 9 OPS DRAWINGS](https://ygms3208.github.io/parts/aluminum-wheel/)

- [舶用2ストローク低速主機 低速機関シリンダライナ 特殊鋳鉄（Cr・Mo・Cu・Vなどを加えた片状黒鉛鋳鉄） 10 OPS](https://ygms3208.github.io/parts/low-speed-engine-cylinder-liner/)

- [舶用2ストローク低速主機 低速機関ピストン（クラウン・ピストン棒） クラウン：耐熱鋼（Cr-Mo系の鍛鋼）／スカート：鋳鉄／ピストン棒：鍛鋼 11 OPS](https://ygms3208.github.io/parts/low-speed-engine-piston/)

- [舶用2ストローク低速主機 低速機関排気弁（油圧駆動） 弁棒（スピンドル）：Ni基耐熱合金・耐熱鋼／弁座（ボトムピース）：鋼＋硬化肉盛り／弁箱：鋳鉄・鋳鋼 10 OPS](https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/)

[立形旋盤が使われる工程をすべて見る](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

## 旋盤のほかの機種

- [NC旋盤 NC旋盤とは、チャックでつかんだ工作物を主軸で回転させ、刃物台の工具をNC装置の指令で径方向と軸方向に動かして、外径・内径・端面・溝・ねじな…](https://ygms3208.github.io/machine-tools/cnc-lathe/)

- [複合加工機 複合加工機とは、工作物を回して削る旋削と、工具を回して削るミーリング・穴あけを1台で行える工作機械である。旋削主体の機種では、旋削主軸に加え…](https://ygms3208.github.io/machine-tools/turn-mill/)

- [主軸移動形自動旋盤 主軸移動形自動旋盤とは、棒材をつかんだ主軸が軸方向に動いて材料を送り出し、ガイドブッシュで支えたすぐ近くの位置で工具が削っていく自動旋盤であ…](https://ygms3208.github.io/machine-tools/swiss-type-lathe/)

---
出典：製造工程図鑑「立形旋盤」https://ygms3208.github.io/machine-tools/vertical-turning-lathe/（更新 2026-12-24、CC BY-NC 4.0）
