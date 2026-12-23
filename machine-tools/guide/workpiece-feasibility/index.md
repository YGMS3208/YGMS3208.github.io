---
title: "取付・加工可否の確認｜図面から寸法を拾い、機械の制約と照らして○△×を返す手順とひな形｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/workpiece-feasibility/
description: "図面を受け取ったときの取付・加工可否（○×）の確認の手順を解説。図面から拾う項目、機械の制約（振り・ストローク・質量・工具・旋回）との照合、取り付け方とゆがみ、判定の区分（○・△・×）と理由の書き方、一覧表のひな形、よくある見落とし、答える人の役割。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-01
updated: 2026-12-24
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 取付・加工可否の確認：図面を受け取ってから○×を返すまで

複数の図面を、1台の機械で加工できるかを判断する。どの寸法を拾い、機械のどの仕様と照らし、取り付け方をどう考え、○・△・×をどう書けば、次に進めるか。機種に共通する手順とひな形をまとめた。

## 流れ

（図：最初の回答は大きさ（外径・長さ・質量・届くか）だけで○×を付けることが多い。○になったものから、加工時間と精度を詰めていく。）

## 図面から拾う項目

| 項目 | 例 | なぜ要るか |
|---|---|---|
| 外形 | 最大外径・全長・幅・高さ | 振り・ストローク・カバーに入るか |
| 加工する所 | 穴径・深さ・外径・面・歯 | 工具・砥石が届くか、大きさが合うか |
| 質量・重心 | kg、重心の位置 | 積載・慣性・回転数 |
| 材料・硬さ | SCM・焼入れ HRC60・アルミ | 工具・砥石・条件・加工時間 |
| 精度 | 公差・真円度・同軸度・粗さ | 機械の精度・測定・研削の要否 |
| つかめる所 | 外径・内径・端面・基準面 | 取り付け方とゆがみ |
| 数量 | 月の数・ロット | 段取り・治具・自動化の要否 |

図面の記号（φ・キリ・ザグリ・h7・普通公差）の読み方は[寸法と公差の読み方](https://ygms3208.github.io/machine-tools/guide/drawing-dimensions/)、見積り前に図面で確かめる20の項目は[図面の問い合わせの仕方](https://ygms3208.github.io/machine-tools/guide/drawing-inquiry/)にある。

拾った条件から、工程と1個の時間・単価の目安まで出すには[見積りナビ](https://ygms3208.github.io/machine-tools/guide/quote-estimator/)を使う。

## 機械の制約と照らす

拾った値を、機種の仕様書の値と並べる。大事なのは、**仕様書の値の意味**をそろえることである（回せる円と載せられる外径、ストロークと届く範囲、積載と慣性）。機種ごとの読み方は次のページにある。

- [内面研削盤](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/)：穴と砥石軸、薄いリング、カバーの内径、テーパ
- [旋盤・複合加工機](https://ygms3208.github.io/machine-tools/guide/meeting-lathe/)：振りと最大加工径、爪、長物、バー材
- [マシニングセンタ](https://ygms3208.github.io/machine-tools/guide/meeting-machining-center/)：ワーク振り、干渉図、治具、工具
- [円筒研削盤](https://ygms3208.github.io/machine-tools/guide/meeting-cylindrical-grinder/)：心間、センタ穴、肩、定寸
- [歯車加工機](https://ygms3208.github.io/machine-tools/guide/meeting-gear-machines/)：モジュール、逃げ、内歯、等級

## 判定の書き方（○・△・×）

| 図面 | 大きさ | 質量 | 判定 | 理由・条件 |
|---|---|---|---|---|
| A 軸 | φ48×310 | 4.4kg | ○ | 両センタで支える |
| B ふた | φ325×40 | 26kg | × | 爪まで含めると φ385 の円になり、カバーの内径 φ360 に入らない |
| C リング | φ220×16（穴 φ196） | 1.0kg | △ | 載る。締めるとゆがむので、端面で支える治具が要る（費用は別） |
| D カラー | φ38×30（穴 φ12） | 0.24kg | △ | 載る。穴が小さく、高速の砥石軸が要る |
| E 本体 | 180×140×90 | 11kg | — | 角物。この機械の対象から外し、マシニングセンタで見る |

- **△には条件を必ず書く**：何をすれば○になるか（治具・爪・砥石軸・回転数・テストが要る など）と、その費用・時間がどちらの負担か。
- **×には理由と数字を書く**：「大きい」ではなく「要る径φ385、機械はφ360」。受け取った人が、次に何を変えればよいか分かる。
- **最初の判定は大きさだけ**であることを書いておく。加工時間・精度は○が決まってから詰める。

## よくある見落とし

- 爪・治具の分の寸法（振りいっぱいで考えてしまう）
- 旋回・割出しをしたときの干渉（止まった状態だけで考える）
- 小さい物と大きい物の両立（大きい機械は、小さい物が苦手）
- 薄物・細長物のゆがみ・たわみ（取り付けられても精度が出ない）
- 測る方法（定寸装置・測定機に入るか）
- 段取りの時間（種類が多いほど、段取りで稼働が落ちる）

## 誰が何を答えるか

| 立場 | 主な役割 |
|---|---|
| 使う側 | 図面・数量・優先順位を出す。どの工作物を必ず加工するかを決める |
| 間に入る人（商社など） | 抜けている条件を先に聞き、回答の理由と条件を略さずに伝える |
| 機械メーカー | 仕様と照らして○△×を判定し、条件・費用・テスト加工を提案する |

**このページの例**判定の例は説明のためにつくったもので、特定の機種・会社の回答ではない。

## ほかのガイド

- [商談でよく聞かれる細かい質問：答えの目安と確かめ方 SALES Q&A](https://ygms3208.github.io/machine-tools/guide/sales-qa/)

- [加工の見積りナビ：問い合わせの文から単価・工程・機械を出す QUOTE NAVIGATOR](https://ygms3208.github.io/machine-tools/guide/quote-estimator/)

- [内面研削盤の仕様の決め方：穴径と砥石軸・薄いリング・カバーの内径・テーパ CHOOSING AN INTERNAL GRINDER](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/)

- [旋盤・複合加工機の仕様の決め方：振り・爪・長物・バー材・薄肉 CHOOSING A LATHE](https://ygms3208.github.io/machine-tools/guide/meeting-lathe/)

- [立旋盤（ミーリング付き）の仕様の決め方：高さの足し算・工具の付け方・ラム・安全 CHOOSING A VERTICAL TURNING LATHE](https://ygms3208.github.io/machine-tools/guide/meeting-vertical-lathe/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「取付・加工可否の確認：図面を受け取ってから○×を返すまで」https://ygms3208.github.io/machine-tools/guide/workpiece-feasibility/（更新 2026-12-24、CC BY-NC 4.0）
