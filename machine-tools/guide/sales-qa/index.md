---
title: "工作機械の商談でよく聞かれる細かい質問｜テーパの旋回角・振り・バー能力・ATC・定格出力・電源容量・基礎｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/sales-qa/
description: "工作機械の商談・仕様打ち合わせでよく聞かれる細かい質問と答えの目安。テーパの旋回角（1/20、7/24、モールステーパ、5度は全角か半角か）、旋盤の振り・バー能力・X軸の直径指定・主軸端、研削盤の砥石の周速・旋回範囲・内研軸、マシニングセンタの積載質量・隣接工具・Tool to Tool・プルスタッド・定格出力・位置決め精度、電源容量・エア・基礎・輸送金具・輸出の規格。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-24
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

**Q. ターレットの回転工具で、どこまでのねじをあけられるか**

回転工具の許容トルクと、ねじのトルクの目安を比べる。M10 で約6N·m、M16 で約16N·m、M24 で約54N·m（中炭素鋼、目安）。許容の6〜7割までで計画する。 → [工具の付け方とトルク](https://ygms3208.github.io/machine-tools/guide/meeting-vertical-lathe/#v-turret)

**Q. 立旋盤で、背の高い工作物が入るかはどう見るか**

敷き板＋工作物＋逃げ＋ホルダと工具の長さを足し、テーブルの上面からラムの下端までの高さと比べる。 → [高さの足し算](https://ygms3208.github.io/machine-tools/guide/meeting-vertical-lathe/#v-long)

## 研削盤

**Q. 砥石の 405×50×127 とは**

外径 405mm × 厚さ（幅）50mm × 穴径 127mm。

**Q. 砥石の周速はどのくらいか**

一般の砥石で 33〜45m/s、高速研削で 60m/s 前後、CBN で 60〜120m/s 以上（目安）。砥石に書かれた最高使用周速度を超えない。→ [砥石の寸法と周速](https://ygms3208.github.io/machine-tools/guide/spec-lathe-grinder/#g-wheel)

**Q. φ20 の穴を研削するのに内研軸は何回転要るか**

φ16 前後の砥石で 30m/s を出すには約 36,000min⁻¹。小さい穴ほど高速の内研軸が要る。→ [内研軸の回転数](https://ygms3208.github.io/machine-tools/guide/spec-lathe-grinder/#g-int)

**Q. 切込みの最小設定単位 0.1μm なら 0.1μm の精度で削れるか**

削れない。指令の細かさであって精度ではない。実際の寸法のばらつきは、熱、砥石の減り、定寸装置の性能で決まる。

## 機械を選ぶときの言葉

**Q. 内面研削盤の「振り」と「最大工作物径」は、どちらを見るか**

載るかどうかは最大工作物径。振りは、爪や治具の端まで含めて当たらない円の大きさで、そのまま工作物の外径ではない。 → [カバーの内径と載せられる外径](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/#i-swing)

**Q. 主軸台を振るとき、何に注意するか**

カバーの角や扉・配管が外側へ動くので、振る角度とカバーの大きさを組み合わせた範囲を確かめる。 → [主軸台を振るテーパの研削](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/#i-swivel)

**Q. 小さい穴の研削に、大きめの内面研削盤を選んでよいか**

小さい砥石に要る回転数が出るか、細い軸を付けたときの振れ、手元の見やすさを確かめる。数の多い小物が中心なら、小さい機械の方が向く。 → [小物と大物の幅が広いとき](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/#i-small)

**Q. 薄いリングは、どうやってつかむか**

締めると、外した後に穴がゆがむ。端面を磁石で軽く吸って外周を受けで支える方法や、端面を押さえる治具を使う。 → [薄いリングの支え方](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/#i-thin)

**Q. 取付・加工可否の○×リストはどう読むか**

最初は大きさだけの判定が多い。△は条件付き（治具・爪・軸など）、×はその仕様のままではできない。×の理由と数字を聞く。→ [取付・加工可否の確認](https://ygms3208.github.io/machine-tools/guide/workpiece-feasibility/)

**Q. ウォームの歯形の ZA・ZN・ZI・ZK・ZC とは**

ウォームをどんな刃物・砥石で仕上げたかで決まる、歯の形の種類。相手のホイールを削るホブと、測定の設定も同じ種類にそろえる。 → [ウォームの歯形の種類](https://ygms3208.github.io/machine-tools/guide/meeting-gear-machines/#g-worm)

**Q. 機械を選ぶとき、案内面の何を聞けばよいか**

方式だけでなく、摩耗したときの直し方と、交換する部品が標準の寸法かを聞く。 → [案内面の比べ方](https://ygms3208.github.io/machine-tools/guide/meeting-machine-renewal/#r-guide)

**Q. 5軸の機械の形は、どう選ぶか**

載せる質量、傾けたときに工具が届く範囲、回転の中心のずれを直す機能の3つで比べる。 → [5軸の3つの形](https://ygms3208.github.io/machine-tools/guide/meeting-machine-renewal/#r-trunnion)

**Q. 機械は何年使えるか**

年数では決まらない。先に弱るのは制御の部品の供給と、案内面・主軸。修理と停止の損が、新しい機械の1年あたりの費用を超えるころが更新の時期（目安）。 → [寿命は部位で考える](https://ygms3208.github.io/machine-tools/guide/meeting-machine-renewal/#r-life)

図面について聞かれたときに、その場で答えられること・設計者に聞くことの分け方は[図面の問い合わせの仕方](https://ygms3208.github.io/machine-tools/guide/drawing-inquiry/)に、図面の読み方は[図面の読み方（全6回）](https://ygms3208.github.io/machine-tools/guide/drawing-basics/)にまとめた。

数行の問い合わせの文（材料・φ・±・L・数量）から、工程・機械・単価の目安と、見積りの前に確かめることを出すには[見積りナビ](https://ygms3208.github.io/machine-tools/guide/quote-estimator/)が使える。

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

- [内面研削盤の仕様の決め方：穴径と砥石軸・薄いリング・カバーの内径・テーパ CHOOSING AN INTERNAL GRINDER](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/)

- [旋盤・複合加工機の仕様の決め方：振り・爪・長物・バー材・薄肉 CHOOSING A LATHE](https://ygms3208.github.io/machine-tools/guide/meeting-lathe/)

- [立旋盤（ミーリング付き）の仕様の決め方：高さの足し算・工具の付け方・ラム・安全 CHOOSING A VERTICAL TURNING LATHE](https://ygms3208.github.io/machine-tools/guide/meeting-vertical-lathe/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「商談でよく聞かれる細かい質問：答えの目安と確かめ方」https://ygms3208.github.io/machine-tools/guide/sales-qa/（更新 2026-12-24、CC BY-NC 4.0）
