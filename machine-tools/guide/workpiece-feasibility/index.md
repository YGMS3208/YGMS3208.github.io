---
title: "取付・加工可否の確認｜図面から寸法を拾い、機械の制約と照らして○△×を返す手順とひな形｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/workpiece-feasibility/
description: "工作機械の商談で図面を受け取ったときの取付・加工可否（○×）の確認の手順を解説。図面から拾う項目、機械の制約（振り・ストローク・質量・工具・旋回）との照合、取り付け方とゆがみ、判定の区分（○・△・×）と理由の書き方、一覧表のひな形、よくある見落としと、商社・メーカー・ユーザーの役割。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-01
updated: 2026-12-08
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 取付・加工可否の確認：図面を受け取ってから○×を返すまで

お客様から図面が何点か届き、「この機械で全部できるか」と聞かれる。どの寸法を拾い、機械のどの仕様と照らし、取り付け方をどう考え、○・△・×をどう書けば、次の打ち合わせが速く進むか。機種に共通する手順とひな形をまとめた。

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

拾った値を、機種の仕様書の値と並べる。大事なのは、**仕様書の値の意味**をそろえることである（振りと最大工作物径、ストロークと届く範囲、積載と慣性）。機種ごとの読み方は次のページにある。

- [内面研削盤](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/)：カバー振りと爪、主軸台の旋回、薄物
- [旋盤・複合加工機](https://ygms3208.github.io/machine-tools/guide/meeting-lathe/)：振りと最大加工径、爪、長物、バー材
- [マシニングセンタ](https://ygms3208.github.io/machine-tools/guide/meeting-machining-center/)：ワーク振り、干渉図、治具、工具
- [円筒研削盤](https://ygms3208.github.io/machine-tools/guide/meeting-cylindrical-grinder/)：心間、センタ穴、肩、定寸
- [歯車加工機](https://ygms3208.github.io/machine-tools/guide/meeting-gear-machines/)：モジュール、逃げ、内歯、等級

## 判定の書き方（○・△・×）

| 図面 | 外径 | 幅・長さ | 質量 | 判定 | 理由・条件 |
|---|---|---|---|---|---|
| 1 | φ434 | 12 | 4.2kg | × | カバー振りφ450では爪が当たる（必要φ484）。薄物で外周クランプ不可 |
| 2 | φ180 | 40 | 3.1kg | ○ | — |
| 3 | φ60 | 25 | 0.4kg | ○ | 穴径φ10：小径の内研軸が要る |
| 4 | φ392 | 15 | 5.8kg | △ | 取り付けは可。薄物のため端面押さえの治具が要る（費用・段取り時間は別途） |
| 5 | φ250 | 60 | 9.5kg | △ | テーパ1/10：主軸台の旋回が要る。旋回なしの仕様なら× |

- **△には条件を必ず書く**：何をすれば○になるか（治具・爪・砥石軸・回転数・テストが要る など）と、その費用・時間がどちらの負担か。
- **×には理由と数字を書く**：「大きい」ではなく「必要φ484、仕様φ450」。お客様が稟議で説明しやすくなる。
- **最初の判定は大きさだけ**であることを書いておく。加工時間・精度は○が決まってから詰める。

## よくある見落とし

- 爪・治具の分の寸法（振りいっぱいで考えてしまう）
- 旋回・割出しをしたときの干渉（止まった状態だけで考える）
- 小物と大物の両立（大は小を兼ねない）
- 薄物・細長物のゆがみ・たわみ（取り付けられても精度が出ない）
- 測る方法（定寸装置・測定機に入るか）
- 段取りの時間（種類が多いほど、段取りで稼働が落ちる）

## 誰が何を答えるか

| 立場 | 主な役割 |
|---|---|
| ユーザー（お客様） | 対象ワークの図面・数量・優先順位を出す。どのワークが稼ぐかを決める |
| 商社 | 図面と要望を整理してメーカーに渡し、回答の意味をお客様に説明する。複数メーカーの比較 |
| 機械メーカー | 仕様と照らして○△×を判定し、条件・費用・テスト加工を提案する |

**このページの例**判定の例は説明のためにつくったもので、特定の機種・会社の回答ではない。

## ほかのガイド

- [商談でよく聞かれる細かい質問：答えの目安と確かめ方 SALES Q&A](https://ygms3208.github.io/machine-tools/guide/sales-qa/)

- [加工の見積りナビ：問い合わせの文から単価・工程・機械を出す QUOTE NAVIGATOR](https://ygms3208.github.io/machine-tools/guide/quote-estimator/)

- [内面研削盤の打ち合わせを読み解く：カバー振り・主軸台旋回・薄物ワーク READING A MEETING: INTERNAL GRINDER](https://ygms3208.github.io/machine-tools/guide/meeting-internal-grinder/)

- [旋盤・複合加工機の打ち合わせを読み解く：振り・爪・長物・バー材・薄肉 READING A MEETING: LATHES](https://ygms3208.github.io/machine-tools/guide/meeting-lathe/)

- [立旋盤（ミーリング付き）の打ち合わせを読み解く：ATC主軸・長い軸の端面タップ・案内面・安全 READING A MEETING: VERTICAL TURNING LATHE](https://ygms3208.github.io/machine-tools/guide/meeting-vertical-lathe/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「取付・加工可否の確認：図面を受け取ってから○×を返すまで」https://ygms3208.github.io/machine-tools/guide/workpiece-feasibility/（更新 2026-12-08、CC BY-NC 4.0）
