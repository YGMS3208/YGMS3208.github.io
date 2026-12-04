---
title: "硬さの換算表（HRC・HV・HB）｜引張強さの目安と、硬さで変わる削り方｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/hardness-conversion/
description: "鋼の硬さの換算の目安：HRC 30＝HV 302＝HB 286、HRC 40＝HV 392、HRC 60＝HV 697。ロックウェル・ビッカース・ブリネルの違い、換算表、引張強さ≒3.2×HV、材料ごとの硬さ、HRC 45を超える材料の削り方を解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-04
updated: 2026-12-04
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 硬さの換算表：HRC・HV・HBの対応と、引張強さ・削りやすさの目安

焼入れした鋼は HRC、薄い表面は HV、素材や鋳物は HB と、硬さの測り方は材料と目的で使い分ける。HRC・HV・HB の換算表、引張強さの目安、材料ごとの硬さ、硬さで変わる削り方、測るときの注意をまとめた。

**答え：**鋼では、**HRC 30 ≒ HV 302 ≒ HB 286**、**HRC 40 ≒ HV 392**、**HRC 50 ≒ HV 513**、**HRC 60 ≒ HV 697**（目安）。引張強さは**およそ 3.2×HV（MPa）**。HRC 45 を超えると高硬度用の工具と条件が要り、HRC 55 を超えると CBN か研削の領域になる。換算は鋼の目安で、正式な値は同じ方法で測った値を使う。

## 硬さの測り方の違い

| 方法 | 記号 | 押し込むもの | 向いているもの |
|---|---|---|---|
| ロックウェルC | HRC | ダイヤモンドの円すい（荷重 1471N） | 焼入れした鋼、工具。現場で速く測れる |
| ロックウェルB | HRB | 鋼球（1/16インチ、荷重 980.7N） | 焼入れしていない鋼、銅合金、アルミ |
| ビッカース | HV | ダイヤモンドの四角すい | 薄い表面の硬化層、小さな部品、硬さの分布（荷重を変えて広く使える） |
| ブリネル | HB（HBW） | 超硬の球（10mm など） | 素材、鋳物、鍛造品。くぼみが大きく、組織のばらつきをならして測れる |
| ショア | HS | ダイヤモンドの先の付いたハンマの跳ね返り | 大きなロール、持ち運んで測る |

（図：実線が HV、破線が HB（ブリネル、10mm超硬球・29.42kN）。HRC が5上がるごとに HV の増え方が大きくなる（曲線が上に反る）。換算は鋼の目安で、材料と熱処理で変わる。）

## 硬さの換算表（鋼の目安）

ASTM E140 や SAE J417 などの換算表の代表的な値（鋼）。引張強さは 3.2×HV からの目安で、HRC 50 を超える硬さでは意味を持たない（もろく、引張試験の値と合わない）。

| HRC | HV | HB（HBW 10/3000） | 引張強さの目安（MPa） |
|---|---|---|---|
| 20 | 238 | 226 | 760 |
| 25 | 266 | 253 | 850 |
| 30 | 302 | 286 | 970 |
| 35 | 345 | 327 | 1100 |
| 40 | 392 | 371 | 1250 |
| 45 | 446 | 421 | 1430 |
| 50 | 513 | 481 | 1640 |
| 55 | 595 | — | — |
| 58 | 653 | — | — |
| 60 | 697 | — | — |
| 62 | 746 | — | — |
| 64 | 800 | — | — |
| 65 | 832 | — | — |

| HRB | HV の目安 | おもな材料の例 |
|---|---|---|
| 80 | 150 | 軟鋼・SS400（焼なまし） |
| 90 | 185 | S45C の生材の下のほう |
| 100 | 240 | HRC 22 前後と重なる。この先は HRC で測る |

**換算は目安**硬さの換算は、材料・熱処理・測る荷重で変わる。鋼以外（アルミ、銅、鋳鉄、超硬）には鋼の表は使えない。図面や受入れの合否は、図面に書かれた方法と同じ方法で測った値で決める。規格は JIS Z 2243・Z 2244・Z 2245 などの試験方法の規格を確かめる。

## 材料ごとの硬さの目安

| 材料 | 状態 | 硬さの目安 | 詳しく |
|---|---|---|---|
| SS400 | 圧延のまま | HB 120〜160 | [SS400](https://ygms3208.github.io/machine-tools/guide/material-ss400/) |
| S45C | 焼ならし（生材） | HB 167〜229 | [S45C](https://ygms3208.github.io/machine-tools/guide/material-s45c/) |
| S45C | 高周波焼入れの表面 | HRC 50〜58 | [S45C](https://ygms3208.github.io/machine-tools/guide/material-s45c/) |
| SCM435 | 調質（焼入れ焼戻し） | HB 269〜331（HRC 28〜35） | [SCM435](https://ygms3208.github.io/machine-tools/guide/material-scm435/) |
| SCM415 | 浸炭焼入れの表面 | HRC 58〜62 | [SCM415](https://ygms3208.github.io/machine-tools/guide/material-scm415/) |
| SUJ2 | 焼入れ焼戻し | HRC 58〜64 | [SUJ2](https://ygms3208.github.io/machine-tools/guide/material-suj2/) |
| SKD11 | 焼入れ焼戻し | HRC 58〜62 | [SKD11](https://ygms3208.github.io/machine-tools/guide/material-skd11/) |
| SKD61 | 焼入れ焼戻し（ダイカスト型） | HRC 44〜50 | [SKD61](https://ygms3208.github.io/machine-tools/guide/material-skd61/) |
| FC250（ねずみ鋳鉄） | 鋳放し | HB 180〜240 | [鋳鉄](https://ygms3208.github.io/machine-tools/guide/material-cast-iron/) |
| A5052 | H34 | HB 60〜70 程度 | [A5052](https://ygms3208.github.io/machine-tools/guide/material-a5052/) |

値は代表的な目安で、寸法・熱処理の条件・メーカーで変わる。正式な値は材料の規格とミルシート（材料の証明書）で確かめる。

## 硬さで変わる削り方

| 硬さ | 削り方の目安 |
|---|---|
| HB 250 以下（HRC 約25以下） | ふつうの切削。超硬・サーメットで標準の条件 |
| HRC 25〜45（調質材など） | 切削速度を下げる。耐熱性の高いコーティングの超硬。工具の寿命が短くなる |
| HRC 45〜55 | 高硬度の切削。高硬度用のコーティングの超硬エンドミル、切込みを浅く、送りを細かく。剛性の高い機械とホルダ |
| HRC 55 以上 | CBN のチップによる旋削（焼入れ後の旋削）か研削。焼入れ前に削れるところは削っておく |

焼入れの後に削る量を減らすため、焼入れの前に取り代を少しだけ残して削り、焼入れの後に研削や高硬度の切削で仕上げるのがふつう。[材料と削り方](https://ygms3208.github.io/machine-tools/guide/work-materials/)・[切削工具](https://ygms3208.github.io/machine-tools/guide/cutting-tools/)も参考に。

## 測るときの注意

- **厚さ**：くぼみの深さの10倍以上の厚さが要る（ロックウェルの目安）。薄い板や硬化層はビッカースで測る。
- **面の状態**：スケール・脱炭層・めっきを除いて、平らに仕上げた面で測る。丸い面（軸）は曲率の補正をする。
- **硬化層の深さ**：浸炭や高周波焼入れの「有効硬化層深さ」は、表面からビッカース硬さを順に測り、550HV になる深さで決める（目安。図面の指示に従う）。
- **試験機の点検**：硬さの基準片で毎日確かめる。

## 硬さのよくある質問

**Q. HRC 60 は HV でいくつ？**

およそ HV 697（鋼の目安）。HRC 62 ならおよそ HV 746。

**Q. HB と引張強さの関係は？**

鋼では引張強さ（MPa）≒ 3.4×HB 前後（目安）。HV からなら ≒3.2×HV。焼入れした硬い鋼や鋳鉄では合わない。

**Q. 焼入れした部品を削れる？**

HRC 55 くらいまでは、高硬度用の超硬エンドミルで削れる。それ以上は CBN の旋削か研削。機械の剛性と、工具の突出しを短くすることが大事。

## ほかのガイド

- [被削材の選び方と削りやすさ比較：鋼・ステンレス・アルミ・チタン・樹脂 WORK MATERIALS](https://ygms3208.github.io/machine-tools/guide/work-materials/)

- [S45C：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: S45C](https://ygms3208.github.io/machine-tools/guide/material-s45c/)

- [SS400：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SS400](https://ygms3208.github.io/machine-tools/guide/material-ss400/)

- [SCM435：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SCM435](https://ygms3208.github.io/machine-tools/guide/material-scm435/)

- [SCM415・SCM420（浸炭鋼）：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SCM415](https://ygms3208.github.io/machine-tools/guide/material-scm415/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「硬さの換算表：HRC・HV・HBの対応と、引張強さ・削りやすさの目安」https://ygms3208.github.io/machine-tools/guide/hardness-conversion/（更新 2026-12-04、CC BY-NC 4.0）
