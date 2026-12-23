---
title: "塑性加工とは｜種類（プレス・鍛造・圧延・押出し・転造）と冷間・熱間、切削との違い｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/forming-basics/
description: "塑性加工とは、金属に力を加えて割らずに形を変える加工。プレス（せん断・曲げ・絞り）・鍛造・圧延・押出し・引抜き・転造の種類と特徴、冷間・温間・熱間の違い、切削加工との比較（歩留まり・速さ・精度・型の費用）、加工法の選び方。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 塑性加工とは：種類・冷間と熱間・切削との違いと選び方

塑性加工は、金属に力を加えて、割らずに形を変える加工の総称。プレス（せん断・曲げ・絞り）、鍛造、圧延、押出し、引抜き、転造、へら絞りなどがある。切りくずが出ず、材料の無駄が少なく、短い時間で大量につくれる。型の費用がかかるので、数の多い部品に向く。

**答え：**塑性加工は、材料を削らずに「押して形を変える」加工。切削と比べると、**材料の歩留まりがよく（切りくずが出ない）、1個あたりの時間が短く、鍛流線や加工硬化で強くなる**。一方で**型の費用と準備の期間がかかり、精度は切削より一段粗い**ので、数の多い部品の「形」を塑性加工でつくり、精度の要る面を切削・研削で仕上げる組合せが多い。

## 塑性加工の種類

| 種類 | どう形をつくるか | 代表的な製品 | 詳しく |
|---|---|---|---|
| せん断（打抜き） | パンチとダイで板を切り離す | ブラケット・ワッシャ・モータコア | [せん断・打抜き](https://ygms3208.github.io/machine-tools/guide/shearing/) |
| 曲げ | 型やローラで板・管を曲げる | 板金の箱・フレーム・パイプ | [曲げ加工](https://ygms3208.github.io/machine-tools/guide/bending/) |
| 絞り | 板をダイに押し込んで容器にする | 缶・ケース・オイルパン・ボディ部品 | [深絞り](https://ygms3208.github.io/machine-tools/guide/deep-drawing/) |
| 鍛造 | 加熱（または常温）の素材を型で押しつぶす | クランクシャフト・コンロッド・歯車の素材 | [鍛造の種類](https://ygms3208.github.io/machine-tools/guide/forging-types/) |
| 圧延・押出し・引抜き | ローラ・ダイスを通して、板・形材・管・線にする | 鋼板・アルミ形材・管・ワイヤ | [圧延・押出し・引抜き・転造](https://ygms3208.github.io/machine-tools/guide/rolling-extrusion/) |
| 転造 | ダイスで転がしてねじ・歯の形を押し込む | ボルト・スプライン軸 | [転造](https://ygms3208.github.io/machine-tools/guide/rolling-extrusion/) |
| へら絞り・ロール成形ほか | 回転させてへらで押す、ローラを並べて連続で曲げる | 反射板・ノズル・形鋼 | [そのほかの成形](https://ygms3208.github.io/machine-tools/guide/other-forming/) |

## 冷間・温間・熱間の違い

| 区分 | 温度（鋼の目安） | 長所 | 短所 |
|---|---|---|---|
| 冷間 | 常温 | 精度と面がよい、加工硬化で強くなる、スケールが出ない | 大きな力が要る、変形できる量が少ない |
| 温間 | 約600〜900℃ | 冷間より小さな力、熱間より精度がよい | 温度の管理、型の寿命 |
| 熱間 | 約1,100〜1,250℃ | 小さな力で大きく変形できる、大物・複雑な形 | スケール・寸法の精度が粗い、削り代が要る |

**温度**温度は鋼の代表的な目安。アルミ・チタン・銅合金は材料ごとに適した温度が違う。

## 切削加工との違い（選び方）

| 比べること | 塑性加工 | 切削加工 |
|---|---|---|
| 材料の歩留まり | 高い（切りくずが出ない。鍛造はバリの分だけ） | 低いことがある（一体削り出しでは9割を削ることも） |
| 1個あたりの時間 | 短い（プレスは1分に数十〜数百個） | 長い（数十秒〜数時間） |
| 型・治具の費用 | 高い（型が要る） | 低い（工具と治具） |
| 精度 | 一段粗い（冷間のプレス・鍛造で ±0.05〜0.1mm 前後が目安） | μm 単位まで |
| 強さ | 鍛流線・加工硬化で強くなる | 素材の強さのまま |
| 向いている数 | 数千〜数百万個 | 1個から |

実際には、**鍛造やプレスで形をつくり、精度の要る面だけを切削・研削で仕上げる**組合せが多い（例：クランクシャフト、歯車、ハブ）。工程の組み方は[設備計画の基本](https://ygms3208.github.io/machine-tools/guide/line-planning/)、削る側の考え方は[被削材の削りやすさ](https://ygms3208.github.io/machine-tools/guide/work-materials/)へ。

## 主な設備

[サーボプレス](https://ygms3208.github.io/equipment/servo-press/)・[順送プレス](https://ygms3208.github.io/equipment/progressive-die-press/)・[トランスファプレス](https://ygms3208.github.io/equipment/transfer-press/)・[タンデムプレスライン](https://ygms3208.github.io/equipment/tandem-press-line/)・[プレスブレーキ](https://ygms3208.github.io/equipment/press-brake/)・[タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)・[ファインブランキングプレス](https://ygms3208.github.io/equipment/fine-blanking-press/)・[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)・[冷間鍛造プレス](https://ygms3208.github.io/equipment/cold-forging-press/)・[パーツフォーマ](https://ygms3208.github.io/equipment/cold-former/)・[リングローリングミル](https://ygms3208.github.io/equipment/ring-rolling-mill/)・[転造盤](https://ygms3208.github.io/equipment/form-rolling-machine/)・[ロール成形機](https://ygms3208.github.io/equipment/roll-forming-machine/)・[パイプベンダ](https://ygms3208.github.io/equipment/tube-bender/)。プレスの選び方は[プレス機械と金型](https://ygms3208.github.io/machine-tools/guide/press-machines/)へ。

## 塑性加工のよくある質問

**Q. 塑性加工と成形加工は同じ？**

塑性加工は金属を力で変形させる加工を指すことが多い。樹脂の射出成形などは「成形」と呼ぶが、塑性加工には含めないのが普通。

**Q. 何個から塑性加工のほうが安い？**

形と型の費用による。簡単な曲げならプレスブレーキで数個から、順送型は数万個以上、鍛造型は数千個以上が目安。1個あたりの費用（型の費用÷数＋加工費）で比べる。

**Q. 塑性加工の精度はどのくらい？**

冷間のプレスや鍛造で ±0.05〜0.1mm 前後、熱間鍛造で ±0.5〜1mm 前後が目安。普通公差は JIS の金属プレス加工品・鍛造品の規格による（最新版を確かめる）。精度の要る面は削って仕上げる。

## ほかのガイド

- [せん断・打抜き：クリアランス・切り口・抜き力の計算とファインブランキング SHEARING & BLANKING](https://ygms3208.github.io/machine-tools/guide/shearing/)

- [曲げ加工：プレスブレーキの V 幅・曲げ力・スプリングバック・展開長 BENDING](https://ygms3208.github.io/machine-tools/guide/bending/)

- [深絞り：絞り比・ブランク径・しわと割れ・再絞りとしごき DEEP DRAWING](https://ygms3208.github.io/machine-tools/guide/deep-drawing/)

- [プレス機械と金型：機械式・サーボ・油圧の違い、能力・ダイハイト・SPM、順送とトランスファ PRESS MACHINES & DIES](https://ygms3208.github.io/machine-tools/guide/press-machines/)

- [板金加工の流れ：展開・切断（レーザ・タレパン）・曲げ・溶接と精度の目安 SHEET METAL](https://ygms3208.github.io/machine-tools/guide/sheet-metal/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「塑性加工とは：種類・冷間と熱間・切削との違いと選び方」https://ygms3208.github.io/machine-tools/guide/forming-basics/（更新 2026-12-03、CC BY-NC 4.0）
