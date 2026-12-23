---
title: "5軸マシニングセンタとは｜構造・仕組み・種類を図解｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/5-axis-machining-center/
description: "5軸マシニングセンタとは、X・Y・Zの直線3軸に2つの回転軸を加え、工具と工作物の向きを変えながら回転工具で削る工作機械である。曲面や多くの面の加工を少ない取付け回数で行える。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-02
updated: 2026-12-24
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 5軸マシニングセンタ

5軸マシニングセンタとは、X・Y・Zの直線3軸に2つの回転軸を加え、工具と工作物の向きを変えながら回転工具で削る工作機械である。曲面や多くの面の加工を少ない取付け回数で行える。

仕様の打ち合わせ・使い方・知っておくべきこと

（図：5軸マシニングセンタの主な部位（模式図））

1. 1
**コラム**主軸頭を支える柱
2. 2
**工作物**インペラなど曲面の多い部品
3. 3
**傾斜テーブル（A軸）**工作物を前後に傾ける
4. 4
**主軸**工具を回す。X・Y・Zの3軸で動く
5. 5
**回転テーブル（C軸）**工作物を水平に回す
6. 6
**ベッド**機械の土台

## 5軸の動きを3Dで見る

テーブル傾斜形（トラニオン形）の5軸です。A軸でクレードルが傾き、C軸でテーブルが回ります。工具はまっすぐのまま、工作物の向きが変わります。

[**5軸マシニングセンタの干渉確認と割出し加工**操作を1ステップずつ体験する。間違えると起きるトラブル20件と、その原因・対策も読めますトレーニングを始める](https://ygms3208.github.io/machine-tools/5-axis-machining-center/training/)

[ほかの機械も含めたトラブル事例集を見る](https://ygms3208.github.io/machine-tools/troubles/)

## 構造と仕組み

5軸マシニングセンタは、マシニングセンタの直線3軸（X・Y・Z）に、2つの回転軸を加えた構造である。回転軸は、X軸まわりをA軸、Y軸まわりをB軸、Z軸まわりをC軸と呼ぶ。2つの回転軸をどこに持たせるかで、テーブル側で傾けて回すテーブル旋回形、[主軸](https://ygms3208.github.io/machine-tools/components/spindle/)頭を傾けるヘッド旋回形、両方に1軸ずつ持つ形に分かれる。

使い方は大きく2つある。1つは、回転軸で工作物の向きを決めて固定し、その後は直線3軸で削る割出し加工（3+2軸加工）である。もう1つは、5軸を同時に動かして工具の傾きを連続的に変えながら曲面をなぞる同時5軸加工である。同時5軸加工では、短い工具で深い部分に届かせたり、工具の側面で削ったりできるため、加工時間の短縮や仕上げ面の向上に役立つ。

回転軸を動かすと工具の先端の位置が大きく変わるため、[NC装置](https://ygms3208.github.io/machine-tools/components/cnc/)が回転中心を考えて先端の位置を保つ機能（工具先端点制御）を使うのが一般的である。回転軸の中心位置がずれていると加工誤差になるため、回転中心の測定と補正が精度の鍵になる。回転テーブルを1軸載せた4軸機と比べて、工具を向けられる方向の自由度が高い。

## 主な種類

| 種類 | 特徴 | 向いている加工 |
|---|---|---|
| トラニオン形（テーブル旋回形） | テーブルを傾ける軸と、テーブルを回すC軸を持つ | 中小物の多面加工と曲面加工 |
| ヘッド旋回形 | 主軸頭が2軸で傾き、テーブルは傾けない | 大きく重い工作物の曲面加工 |
| テーブル・ヘッド形 | 主軸頭で1軸、テーブルで1軸の回転軸を持つ | 中大物の多面加工 |
| 横形ベースの5軸機 | [横形マシニングセンタ](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)の回転テーブルに傾斜軸を加える | 切りくずの排出を重視する量産部品 |
| 旋削機能付き | テーブルを高速で回して旋削もできる | 旋削とミーリングを要する部品の工程集約 |

## 仕様の見方

| 項目 | 意味 | 見るポイント |
|---|---|---|
| ストローク（X・Y・Z） | 直線3軸の移動量 | 回転軸を傾けると実際に使える範囲が狭くなるため、加工の姿勢で確認する |
| 回転軸の範囲 | 傾斜軸の角度範囲と回転軸の回転範囲 | 削りたい面の角度に届くか。傾けられる範囲は機種によって大きく違う |
| 最大工作物寸法・テーブル積載質量 | 回しても干渉しない工作物の大きさと質量 | 傾けたときにカバーや主軸に当たらないか |
| 回転軸の最高回転速度・クランプ方式 | 回転軸の速さと、割り出した後に固定する方法 | 同時5軸加工では速さ、割出し加工の重切削では固定力を重視する |
| 回転軸の駆動方式 | ウォームギヤ、カム機構、ダイレクトドライブモータ（減速機を使わず直接回すモータ）など | バックラッシ（歯車のすき間によるガタ）や回転速度の特性が異なる |
| 主軸テーパ・主軸回転速度 | [ツールホルダ](https://ygms3208.github.io/machine-tools/components/tool-holder/)の規格と主軸の能力 | 曲面の仕上げでは高速の主軸、重切削では高いトルクを重視する |

## 得意な加工と自動車部品での例

5軸マシニングセンタは、ねじれた曲面や、いろいろな角度の面に穴を持つ部品を、取付けを変えずに削るのが得意である。取付け回数が減るため、面と面の位置関係の精度を保ちやすい。

自動車部品では、[ターボチャージャー](https://ygms3208.github.io/parts/turbocharger/)のコンプレッサホイールが代表例である。ねじれた薄い羽根が隣り合うため、工具の傾きを連続的に変えて羽根の間に差し込む同時5軸加工が使われる。プレス金型では、深い縦壁や急な斜面を短い工具で削れるため、加工時間の短縮と仕上げ面の改善に役立つ。[シリンダーヘッド](https://ygms3208.github.io/parts/cylinder-head/)の試作品や、斜めの穴を多く持つ[ステアリングナックル](https://ygms3208.github.io/parts/steering-knuckle/)、[モータ・e-Axleハウジング](https://ygms3208.github.io/parts/e-axle-housing/)の試作・少量品の加工にも使われる。

## 選ぶときのポイント

- 工作物の大きさと質量から、トラニオン形かヘッド旋回形かを決める。重い工作物は傾けにくいため、大物にはヘッド旋回形が多い。
- 主な使い方が割出し加工か同時5軸加工かを決める。割出しが中心なら回転軸の固定力、同時5軸が中心なら回転軸の速さと動きの滑らかさを重視する。
- 同時5軸加工にはCAMが欠かせない。CAMの機能と、工具・治具・機械の干渉を確かめる加工シミュレーションの環境もあわせて整える。
- 回転中心の誤差が精度に直結するため、回転中心を自動で測って補正する機能と、その測定の手順を確認する。
- [熱変位](https://ygms3208.github.io/machine-tools/components/thermal-displacement/)で回転中心がずれることがあるため、温度管理と補正の方法を確認する。

## 自動化との組み合わせ

5軸マシニングセンタは1台で多くの面を仕上げるため、工作物を入れて完成品を取り出すだけの自動化と相性がよい。多段のパレットストッカを付けて多品種を順に加工する構成や、[ロボット](https://ygms3208.github.io/machine-tools/automation/robot-loading/)で工作物を出し入れする構成が使われる。治具は、工具が側面から届くよう工作物を高い位置で固定する形にすることが多い。

無人運転では、[タッチプローブ](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)による[機上計測](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)で工作物の位置と回転中心を確かめ、補正してから加工する。加工後に仕上がり寸法も測れば、次の工作物への補正や不良の早期発見につなげられる。

## 参考

- JIS B 0105:2012 工作機械―名称に関する用語
- JIS B 6336-6:2018 マシニングセンタ―試験条件―第6部：速度及び補間運動の精度

## 導入と運用の実務

5軸マシニングセンタを入れるときの打ち合わせから、毎日の使い方、現場で押さえておくべき勘どころ、お客様からよく聞かれる質問の答え方まで。

カタログの線図の読み方：[主軸のトルク線図の見方](https://ygms3208.github.io/machine-tools/guide/spindle-torque-chart/)／[干渉図・動作範囲図の見方](https://ygms3208.github.io/machine-tools/guide/interference-diagram/)

実務ハンドブック：[切削条件の計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)／[切削工具](https://ygms3208.github.io/machine-tools/guide/cutting-tools/)／[ツールホルダ](https://ygms3208.github.io/machine-tools/guide/tool-holders/)／[ワーク保持](https://ygms3208.github.io/machine-tools/guide/workholding/)／[NCプログラム](https://ygms3208.github.io/machine-tools/guide/nc-programming/)／[仕様書の読み方](https://ygms3208.github.io/machine-tools/guide/spec-machining-center/)／[仕様の決め方](https://ygms3208.github.io/machine-tools/guide/meeting-machining-center/)／[機械の更新の考え方](https://ygms3208.github.io/machine-tools/guide/meeting-machine-renewal/)／[5軸の使いどころ](https://ygms3208.github.io/machine-tools/guide/five-axis-utilization/)／[つかみ代の決め方](https://ygms3208.github.io/machine-tools/guide/stock-grip/)／[無人運転の準備](https://ygms3208.github.io/machine-tools/guide/unattended-maintenance/)／[はめあいと公差](https://ygms3208.github.io/machine-tools/guide/fits-tolerances/)／[表面粗さ](https://ygms3208.github.io/machine-tools/guide/surface-roughness/)／[ねじの下穴](https://ygms3208.github.io/machine-tools/guide/threads-tap-drill/)／[取付・加工可否の確認](https://ygms3208.github.io/machine-tools/guide/workpiece-feasibility/)／[選定ナビ](https://ygms3208.github.io/machine-tools/guide/machine-selection/)／[見積りナビ](https://ygms3208.github.io/machine-tools/guide/quote-estimator/)／[要求仕様書の書き方](https://ygms3208.github.io/machine-tools/guide/equipment-specification/)／[精度検査](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/)／[保全](https://ygms3208.github.io/machine-tools/guide/maintenance-basics/)／[油圧・空圧](https://ygms3208.github.io/machine-tools/guide/hydraulics/)／[安全](https://ygms3208.github.io/machine-tools/guide/safety/)／[据付け](https://ygms3208.github.io/machine-tools/guide/installation/)／[商談の細かい質問](https://ygms3208.github.io/machine-tools/guide/sales-qa/)

ITEMDECIDEPREPARE**構造**テーブルが傾く形、主軸ヘッドが傾く形、両者の組合せのどれにするかワークの大きさと質量（重いワークはテーブルを傾けにくい）**回転軸の範囲と干渉**回転軸の角度範囲と、傾けたときに当たらない最大のワーク寸法治具を含めた外形。回すとワークの角が描く円で考える**5軸の使い方**5軸を同時に動かして削るか、向きを決めて止めてから3軸で削るか（割出し5軸）曲面加工の有無、斜め穴・斜め面の数**NCの機能**工具先端点制御（工具の先端位置を保ったまま向きを変える機能）、傾斜面加工の指令使うCAMと、その出力の形**CAMとシミュレーション**ポストプロセッサ（CAMの出力をこの機械用に変換する部分）と、機械モデル込みのシミュレーションを誰が用意するか社内のCAM担当の有無**精度維持**回転軸の中心位置を測って補正するキャリブレーション機能要求される位置精度

1. **暖機運転**
直線軸と回転軸の両方を動かして温度を安定させる。
2. **回転軸の確認**
キャリブレーション用の球やプローブで回転中心のずれを測り、補正する。
3. **ワークの取付け**
回転時に当たりにくい、低くて細い治具（ゼロポイントクランプなど）で固定する。
4. **ワーク座標の設定**
タッチプローブでワークの位置を測る。
5. **パスの作成と検証**
CAMで工具経路をつくり、機械・治具・工具を含めたシミュレーションで干渉を確認する。
6. **試運転**
早送りを落とし、回転軸の動き始めと戻りで当たらないかを目で確かめる。
7. **加工と測定**
削った結果を測り、必要なら回転軸の補正やCAM側で修正する。

#### 干渉は想像の外で起きる

回転軸が動くと、主軸ヘッドやテーブル、治具が思わぬ場所で当たる。機械モデルを入れたシミュレーションを省かない。

#### 回転中心のずれは精度に直結する

回転中心が数μmずれるだけで、面を変えた後の位置がずれる。温度でも動くため、定期的にキャリブレーションする。

#### 工具先端点制御

工具の向きを変えても先端の位置を保つための機能である。NCの設定とCAMの出力がそろっていないと、正しく動かない。

#### ポストプロセッサ

CAMの出力をこの機械の軸構成に合わせる部分で、ここに誤りがあると全部の加工に影響する。導入時に必ず検証する。

#### 回転軸のクランプ

割出しで止めて削るときは回転軸をクランプして剛性を上げる。同時5軸ではクランプしないため、削る力に弱くなる。

**Q. Q3軸でできているのに、5軸にする意味はありますか。**

A取付け回数が減ることで、段取り時間と、掴み替えによる位置ずれがなくなります。短い工具で傾けて削れるため、深い部分の面もきれいになります。今の工程で掴み替えが何回あるかを教えてください。

**確認のポイント**すべての部品に効くわけではない。効果の大きい部品を選び、数値で示す。

**Q. Q同時5軸は必要ですか。割出し5軸で足りますか。**

A羽根車や金型のような自由曲面を削るなら同時5軸、多面の穴あけ・面削りなら割出し5軸（3+2）で十分なことが多いです。割出しなら回転軸をクランプでき、剛性面でも有利です。

**確認のポイント**同時5軸はCAM・ポストプロセッサ・オペレータの技量の準備が要る。運用まで含めて判断してもらう。

**Q. QCAMやポストプロセッサは用意してもらえますか。**

Aお使いのCAMに合わせたポストプロセッサの手配と、機械モデルを入れたシミュレーションの準備を含めるかどうかを、見積りの範囲で明確にします。

**確認のポイント**ここが用意されていないと、機械が届いても加工が始まらない。誰がどこまで責任を持つかを決める。

**Q. Qどれくらいの大きさのワークまで載りますか。**

Aテーブルの大きさだけでなく、回転軸を傾けたときにワークの角が当たらない範囲（干渉範囲）で決まります。治具を含めた外形をいただければ、干渉図でお示しします。

**確認のポイント**テーブル径＝最大ワーク径ではない。誤解されやすいので図で説明する。

**Q. Q精度は時間がたっても保てますか。**

A回転軸の中心位置は温度や経年で変わるため、自動で測って補正するキャリブレーション機能の有無と、点検の頻度をご説明します。

**確認のポイント**定期点検の費用と、自分でできる点検の範囲を示しておくと安心される。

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

[主軸（スピンドル）](https://ygms3208.github.io/machine-tools/components/spindle/)[NC装置](https://ygms3208.github.io/machine-tools/components/cnc/)[ツールホルダと主軸テーパ](https://ygms3208.github.io/machine-tools/components/tool-holder/)[熱変位](https://ygms3208.github.io/machine-tools/components/thermal-displacement/)

## 組み合わせる自動化・周辺機器

[ロボットによるワーク着脱](https://ygms3208.github.io/machine-tools/automation/robot-loading/)[機上計測・インプロセス計測](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)

## ほかの機種との違い

[3軸と5軸マシニングセンタの違い](https://ygms3208.github.io/machine-tools/guide/3-axis-vs-5-axis/)

## 部品工場での使われ方

製造工程図鑑では、5軸マシニングセンタが自動車・舶用エンジン・DC向け非常用発電の18の工程・18の部品で使われています。

- [ボディ部品 一体鋳造アンダーボディ（ギガキャスト） 非熱処理型Al-Si合金 6 OPS](https://ygms3208.github.io/parts/gigacast-underbody/)

- [エンジン ターボチャージャー タービン：Ni基超合金（713C相当の鋳造合金）／コンプレッサ：アルミ合金／ハウジング：耐熱鋳鋼・高Si-Mo鋳鉄 7 OPS DRAWINGS](https://ygms3208.github.io/parts/turbocharger/)

- [舶用2ストローク低速主機 低速機関シリンダライナ 特殊鋳鉄（Cr・Mo・Cu・Vなどを加えた片状黒鉛鋳鉄） 10 OPS](https://ygms3208.github.io/parts/low-speed-engine-cylinder-liner/)

- [舶用2ストローク低速主機 低速機関ピストン（クラウン・ピストン棒） クラウン：耐熱鋼（Cr-Mo系の鍛鋼）／スカート：鋳鉄／ピストン棒：鍛鋼 11 OPS](https://ygms3208.github.io/parts/low-speed-engine-piston/)

- [舶用2ストローク低速主機 低速機関シリンダカバー 鍛鋼（炭素鋼・低合金鋼） 8 OPS](https://ygms3208.github.io/parts/low-speed-engine-cylinder-cover/)

- [舶用4ストローク中速機関 中速機関シリンダブロック ダクタイル鋳鉄（FCD）／ねずみ鋳鉄（FC） 12 OPS](https://ygms3208.github.io/parts/medium-speed-engine-block/)

[5軸マシニングセンタが使われる工程をすべて見る](https://ygms3208.github.io/equipment/5-axis-machining-center/)

## マシニングセンタのほかの機種

- [立形マシニングセンタ 立形マシニングセンタとは、主軸を垂直に置き、ATCで工具を自動で交換しながら、テーブルに固定した工作物を上から回転工具で削る工作機械である。…](https://ygms3208.github.io/machine-tools/vertical-machining-center/)

- [横形マシニングセンタ 横形マシニングセンタとは、主軸を水平に置き、工作物を載せたテーブルを回して割り出しながら、ATCで持ち替えた回転工具で複数の側面を削る工作機…](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)

- [門形マシニングセンタ 門形マシニングセンタとは、ベッドの両側に立てた2本のコラムに横けた（クロスレール）を渡した門形の構造を持ち、大きく重い工作物を上から回転工具…](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

---
出典：製造工程図鑑「5軸マシニングセンタ」https://ygms3208.github.io/machine-tools/5-axis-machining-center/（更新 2026-12-24、CC BY-NC 4.0）
