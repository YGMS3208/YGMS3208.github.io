---
title: "工作機械の商談でよく聞かれる細かい質問｜テーパの旋回角・振り・バー能力・ATC・定格出力・電源容量・基礎｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/sales-qa/
description: "工作機械の商談・仕様打ち合わせでよく聞かれる細かい質問と答えの目安。テーパの旋回角（1/20、7/24、モールステーパ、5度は全角か半角か）、旋盤の振り・バー能力・X軸の直径指定・主軸端、研削盤の砥石の周速・旋回範囲・内研軸、マシニングセンタの積載質量・隣接工具・Tool to Tool・プルスタッド・定格出力・位置決め精度、電源容量・エア・基礎・輸送金具・輸出の規格。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-08
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 商談でよく聞かれる細かい質問：答えの目安と確かめ方

「1/20 のテーパは何度振る？」「隣接工具なしの最大工具径は？」「X は直径？」。工作機械の商談で聞かれる細かい質問に、すぐ答えられる目安と、確かめるべき仕様の項目をまとめた。詳しい説明のページへすぐ移れる。

答えはどれも一般的な目安である。商談で数字を約束するときは、必ずその機種の仕様書とメーカーに確かめる。

## テーパと旋回

**Q. 1/20 のテーパを削るのに何度振るか**

半角の 1°25′56″（約1.43°）。全角は 2°51′51″。比は直径の変化なので、半径では 1/40 になる。→ [テーパの表し方](https://ygms3208.github.io/machine-tools/guide/taper-angles/#t-name)

**Q. 「5度のテーパ」と言われた。何度振るか**

全角なら 2.5°、半角なら 5°。図面の角度の寸法線が両側の母線の間なら全角、中心線と母線の間なら半角。→ [5度は全角か半角か](https://ygms3208.github.io/machine-tools/guide/taper-angles/#t-5deg)

**Q. 7/24（BT のシャンク）は何度か**

半角 8°17′50″、全角 16°35′39″。テーブル旋回では足りない機種が多く、砥石台か主軸台を振る。→ [どこを振るか](https://ygms3208.github.io/machine-tools/guide/taper-angles/#t-where)

**Q. モールステーパは 1/20 で削ってよいか**

よくない。No.3 は約1/19.922、No.4 は約1/19.254 と番号ごとに違う。1/20 で削ると当たりが片寄る。→ [換算表](https://ygms3208.github.io/machine-tools/guide/taper-angles/#t-table)

**Q. テーブル・主軸台・砥石台の旋回範囲はどのくらいか**

円筒研削盤のテーブルは数度〜10°前後、主軸台は万能形で 90° 前後、砥石台は ±30° 前後（いずれも目安で、機種で大きく違う）。内面研削盤の主軸台は 0〜十数°、機種によって 30° 前後。

## 旋盤

**Q. 「振り」と「最大加工径」は何が違うか**

振りは回せる大きさ、最大加工径は削れる大きさ。比べるのは最大加工径。→ [振り・最大加工径](https://ygms3208.github.io/machine-tools/guide/spec-lathe-grinder/#l-swing)

**Q. X は直径か半径か**

一般に直径で指令する。X を 0.01 動かすと半径で 0.005mm。工具補正も直径の値。

**Q. 主軸端 A2-6 とは**

チャックを付ける主軸の先端の形（A2 形、短いテーパ 7/24 とボルト）と大きさ（6）。8インチのチャックに多い。→ [主軸端・チャック](https://ygms3208.github.io/machine-tools/guide/spec-lathe-grinder/#l-nose)

**Q. 主軸貫通穴 φ66 ならバーは φ66 まで通るか**

通らない。チャックとドローチューブの穴で、バー作業能力は φ51〜φ65 程度になる（目安）。仕様書のバー作業能力を見る。

**Q. 心押台のセンタは何番か**

中形の旋盤でモールステーパ No.4〜No.5 が多い（目安）。手持ちのセンタと合わせる。

**Q. ターレット式の立旋盤で、大きいタップはあけられるか**

小さいねじ（目安で M10〜M12 くらいまで）なら足りることが多い。M36 のトルクは M12 の約16倍（目安）で、回転工具の出力・トルクを仕様書で確かめる。大きいタップが多いなら ATC 主軸の形にする。→ [ターレット式とATC式](https://ygms3208.github.io/machine-tools/guide/meeting-vertical-lathe/#v-turret)

**Q. 免責の書面を出せば、ドアを開けたまま回せるか**

メーカーは応じないのがふつう。書面は事故のときに安全装置を外すと知っていた証拠になり、メーカーの責任が問われうると説明される。法的な扱いは最新の法令と専門家に確かめる。→ [置き爪とインターロック](https://ygms3208.github.io/machine-tools/guide/meeting-vertical-lathe/#v-safety)

## 研削盤

**Q. 砥石の 405×50×127 とは**

外径 405mm × 厚さ（幅）50mm × 穴径 127mm。

**Q. 砥石の周速はどのくらいか**

一般の砥石で 33〜45m/s、高速研削で 60m/s 前後、CBN で 60〜120m/s 以上（目安）。砥石に書かれた最高使用周速度を超えない。→ [砥石の寸法と周速](https://ygms3208.github.io/machine-tools/guide/spec-lathe-grinder/#g-wheel)

**Q. φ20 の穴を研削するのに内研軸は何回転要るか**

φ16 前後の砥石で 30m/s を出すには約 36,000min⁻¹。小さい穴ほど高速の内研軸が要る。→ [内研軸の回転数](https://ygms3208.github.io/machine-tools/guide/spec-lathe-grinder/#g-int)

**Q. 切込みの最小設定単位 0.1μm なら 0.1μm の精度で削れるか**

削れない。指令の細かさであって精度ではない。実際の寸法のばらつきは、熱、砥石の減り、定寸装置の性能で決まる。

## 打ち合わせの言葉

**Q. 内面研削盤のカバー振りφ450で、外径φ434のワークは載るか**

載らないことが多い。爪がワークの外径より外に出て、すき間も要るため、載るのはφ400前後まで（目安）。φ434にはφ484前後のカバーが要る。→ [カバー振りとワーク最大外径](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/#i-swing)

**Q. カバーを大きくすると、なぜテーパが削れなくなるのか**

テーパ穴は主軸台を旋回して削る。大きいカバーを付けたまま旋回すると、カバーがベッドの外へはみ出して使えないため。旋回しない前提なら大きいカバーを載せる例はある。→ [主軸台の旋回](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/#i-swivel)

**Q. 「大は小を兼ねない」とは**

大きい機械で小さいワークを削ると、砥石軸が長くなる・回転数が出ない・手が届かない・見えないなどで、精度も段取りも悪くなること。→ [大は小を兼ねない](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/#i-small)

**Q. 薄いリングに「治具立てが要る」と言われた**

外周を爪で締めると、はずした後に三角形にゆがむため。端面を押さえる専用の治具をつくる、数枚重ねて端面を押さえる、などの方法になる。→ [薄物ワークの取り付け](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/#i-thin)

**Q. 取付・加工可否の○×リストはどう読むか**

最初は大きさだけの判定が多い。△は条件付き（治具・爪・軸など）、×はその仕様のままではできない。×の理由と数字を聞く。→ [取付・加工可否の確認](https://ygms3208.github.io/machine-tools/guide/workpiece-feasibility/)

**Q. ウォーム研削で「ZK ですか、ZI ですか」と聞かれた**

ウォームの歯形の種類のこと。ZK は円すい形の砥石で創成した形、ZI は軸直角断面でインボリュートの形。相手のホイールと同じ歯形でないとかみ合わないので、機械がその歯形の砥石の成形と計算に対応するかを最初に確かめる。→ [ウォームの歯形](https://ygms3208.github.io/machine-tools/guide/meeting-gear-machines/#g-worm)

**Q. 「角ガイドだから長く使える」とは**

鋼の案内を取り付けてきさげした角ガイドは、摩耗しても再きさげとすき間の調整で精度を戻せるため。鋳物の表面を焼入れした案内は、摩耗すると直すのが難しい。→ [角ガイドときさげ](https://ygms3208.github.io/machine-tools/guide/meeting-machine-renewal/#r-guide)

**Q. トラニオン（ゆりかご）形の5軸は剛性が弱くないか**

パレットの上面を回転中心より下に置く形なら、切削力を支えの近くで受けられ、ストロークも短くできる。ベッドの重さとテストカットで確かめる。→ [トラニオン形の剛性](https://ygms3208.github.io/machine-tools/guide/meeting-machine-renewal/#r-trunnion)

**Q. 機械は何年使えるか**

目安として、油性の研削液を使う研削盤は20年前後（オーバーホールでさらに使う例も）、水溶性クーラントのマシニングセンタは15年前後。使い方と保守、NC 装置の部品の供給期限で変わる。→ [寿命の目安](https://ygms3208.github.io/machine-tools/guide/meeting-machine-renewal/#r-life)

図面について聞かれたときに、その場で答えられること・設計者に聞くことの分け方は[図面の問い合わせの仕方](https://ygms3208.github.io/machine-tools/guide/drawing-inquiry/)に、図面の読み方は[図面の読み方（全6回）](https://ygms3208.github.io/machine-tools/guide/drawing-basics/)にまとめた。

取引先から届いた数行の問い合わせ（材料・φ・±・#600・L・数量/L）から、工程・機械・単価の目安と、見積りの前に確かめることを出すには[見積りナビ](https://ygms3208.github.io/machine-tools/guide/quote-estimator/)が使える。

## マシニングセンタ

**Q. テーブル積載質量は治具込みか**

治具と工作物の合計。多くは均等に載せたときの値。→ [テーブル](https://ygms3208.github.io/machine-tools/guide/spec-machining-center/#m-table)

**Q. 隣接工具なしの最大工具径とは**

マガジンで両隣を空けたときに入る径。大径のフェイスミルに使う。そのぶん本数が減る。→ [ATC](https://ygms3208.github.io/machine-tools/guide/spec-machining-center/#m-atc)

**Q. Tool to Tool と Chip to Chip のどちらを見るか**

サイクルタイムに効くのは Chip to Chip（削り終わりから次の削り始めまで）。

**Q. 主軸出力 22/18.5kW とは**

30分定格（または短時間）と連続定格を並べて書いたもの。比べるときは同じ定格どうしで。

**Q. 他社の機械の BT ホルダを流用できるか**

テーパが同じでも、プルスタッドの角度と形（45°・60°など）が違うことがある。合わないと工具が抜ける恐れがある。→ [プルスタッド](https://ygms3208.github.io/machine-tools/guide/spec-machining-center/#m-stud)

**Q. 位置決め精度 ±0.003mm と 0.006mm はどちらがよいか**

書き方と規格が違うので、そのまま比べられない。同じ規格（例：ISO 230-2）の値どうしで比べる。→ [精度検査の読み方](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/)

**Q. スルースピンドルクーラントは何MPa にするか**

標準的には 1.5MPa、深穴や切りくずの排出を重く見るなら 3.5〜7MPa（目安）。工具とホルダが対応していること。

## 据付けと輸出

**Q. 電源容量はどのくらい見るか**

立形MC で 15〜30kVA、横形MC で 40〜70kVA が目安。周辺機器の分を足す。→ [電源](https://ygms3208.github.io/machine-tools/guide/installation/#i-power)

**Q. エアは何MPa、どのくらいの量か**

0.5〜0.7MPa、1台で数十〜数百 NL/min（目安）。乾いたきれいなエアにする。→ [エア](https://ygms3208.github.io/machine-tools/guide/installation/#i-air)

**Q. 基礎は要るか**

中形機は厚さ 200〜300mm 程度の一般の床に据えられることが多いが、大形機・精密機・振動の多い場所では独立基礎が要る。メーカーの基礎図に従う。→ [床と基礎](https://ygms3208.github.io/machine-tools/guide/installation/#i-floor)

**Q. 据え付けたらすぐ使えるか**

輸送用の固定金具を外し、レベルを出し、試運転・暖機・精度確認をしてから。1〜3か月後にレベルを測り直す。

**Q. EU に輸出する機械で気を付けることは**

CE マーキングが要る。機械指令は EU の機械規則（2023/1230）に置き換わり、2027年1月20日から適用される予定（最新を確認）。見積りの段階で仕向け地を伝える。→ [法令と規格](https://ygms3208.github.io/machine-tools/guide/installation/#i-law)

**このページの使い方**答えに困った質問は、リンク先のページで詳しく確かめる。新しく聞かれた質問があれば、このページに足していく。

## ほかのガイド

- [取付・加工可否の確認：図面を受け取ってから○×を返すまで FEASIBILITY CHECK](https://ygms3208.github.io/machine-tools/guide/workpiece-feasibility/)

- [加工の見積りナビ：問い合わせの文から単価・工程・機械を出す QUOTE NAVIGATOR](https://ygms3208.github.io/machine-tools/guide/quote-estimator/)

- [内面研削盤の打ち合わせを読み解く：カバー振り・主軸台旋回・薄物ワーク READING A MEETING: INTERNAL GRINDER](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/)

- [旋盤・複合加工機の打ち合わせを読み解く：振り・爪・長物・バー材・薄肉 READING A MEETING: LATHES](https://ygms3208.github.io/machine-tools/guide/meeting-lathe/)

- [立旋盤（ミーリング付き）の打ち合わせを読み解く：ATC主軸・長い軸の端面タップ・案内面・安全 READING A MEETING: VERTICAL TURNING LATHE](https://ygms3208.github.io/machine-tools/guide/meeting-vertical-lathe/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「商談でよく聞かれる細かい質問：答えの目安と確かめ方」https://ygms3208.github.io/machine-tools/guide/sales-qa/（更新 2026-12-08、CC BY-NC 4.0）
