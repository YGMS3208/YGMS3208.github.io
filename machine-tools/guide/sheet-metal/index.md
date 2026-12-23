---
title: "板金加工とは｜展開・切断（レーザ・タレパン）・曲げ・溶接の流れと精度の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/sheet-metal/
description: "板金加工の流れ。図面の展開（Kファクタ）、ブランクの切断（ファイバーレーザ・タレットパンチプレス・複合機）、プレスブレーキの曲げ、溶接・かしめ・スタッド、仕上げと塗装、精度の目安と普通公差、図面を描くときの注意。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 板金加工の流れ：展開・切断（レーザ・タレパン）・曲げ・溶接と精度の目安

板金加工は、図面を展開して平らな板から切り出し（レーザ・タレットパンチプレス）、プレスブレーキで曲げ、溶接やかしめで組み立て、仕上げ・塗装する一連の加工。型を使わないので1個から対応でき、装置のカバー・筐体・フレームに使う。

**答え：**板金は、**展開 → 切断 → 曲げ → 接合 → 仕上げ**の順に進む。型が要らないので1個から数百個に向き、切断は ±0.1mm 前後、曲げは1か所あたり ±0.2〜0.3mm 前後が精度の目安。曲げが多いほど寸法の誤差は積み重なるので、精度の要る寸法は基準からの寸法で指示する。

## 工程の流れ

| 工程 | 設備 | ポイント |
|---|---|---|
| 展開 | CAD・展開ソフト | 曲げ代（Kファクタ）を材料と設備ごとに持つ |
| 切断・穴あけ | [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)・[タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/) | レーザは形の自由度、タレパンは成形（バーリング・ルーバ）と速さ |
| 曲げ | [プレスブレーキ](https://ygms3208.github.io/equipment/press-brake/) | 曲げる順番（先に曲げた所が型に当たらないか） |
| 接合 | TIG・MIG・スポット・かしめ・スタッド | 溶接のひずみ。歪み取りの手間を見込む |
| 仕上げ | バリ取り・研磨・塗装・めっき | 外観の基準を決める |

## 図面を描くときの注意

- 穴と曲げ線の距離は、板厚の2〜3倍以上あける（目安）。近いと曲げで穴が変形する。
- フランジの長さは、V 幅の約0.7倍以上（[曲げ加工](https://ygms3208.github.io/machine-tools/guide/bending/)の計算ツールで確かめる）。
- 曲げの内 R は、板厚と同じ程度を基本に（設備の型に合わせる）。
- 精度の要る寸法は、曲げを何回もまたがない基準から指示する。普通公差は金属プレス加工品の規格（JIS、最新版を確かめる）による。

## 板金の工程を使う部品

この図鑑の部品のうち、工程でこれらの設備を使うもの（35件、最大12件を表示）。部品ごとに、工程の順番と設備を図解している。

- [エアバッグ](https://ygms3208.github.io/parts/airbag/)レーザ加工機
- [台車枠](https://ygms3208.github.io/parts/bogie-frame/)レーザ加工機・プラズマ・ガス切断機・プレスブレーキ（曲げ加工機）
- [骨用ドリル（手術用）](https://ygms3208.github.io/parts/bone-drill/)レーザ加工機
- [骨接合スクリュー](https://ygms3208.github.io/parts/bone-screw/)レーザ加工機
- [コネクティングロッド](https://ygms3208.github.io/parts/connecting-rod/)レーザ加工機
- [データセンター用低圧配電盤（発電機盤・閉鎖形）](https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/)レーザ加工機・プレスブレーキ（曲げ加工機）・タレットパンチプレス
- [データセンター用主燃料タンク・移送ポンプユニット](https://ygms3208.github.io/parts/data-center-main-fuel-tank/)プラズマ・ガス切断機
- [データセンター用高圧配電盤（メタルクラッド形）](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/)プレスブレーキ（曲げ加工機）・タレットパンチプレス
- [データセンター用大容量UPS（インバータ盤・蓄電池盤）](https://ygms3208.github.io/parts/data-center-ups/)プレスブレーキ（曲げ加工機）・タレットパンチプレス
- [ECU（電子制御ユニット）](https://ygms3208.github.io/parts/ecu/)レーザ加工機
- [静電チャック](https://ygms3208.github.io/parts/electrostatic-chuck/)レーザ加工機
- [ブーム（油圧ショベル）](https://ygms3208.github.io/parts/excavator-boom/)プラズマ・ガス切断機・プレスブレーキ（曲げ加工機）

## 板金のよくある質問

**Q. レーザとタレパン、どちらを使う？**

形が複雑で、数が少ない・板が厚いならレーザ。同じ穴が多い、成形（バーリング・ルーバ・エンボス）が要る、速さが要るならタレパン。両方をこなす複合機もある。

**Q. 板金の筐体の精度を上げるには？**

曲げの順番と基準を決め、溶接のひずみを減らす（点付けの順番、治具）。精度の要る面は、組み立ててから機械加工で仕上げる。

## ほかのガイド

- [塑性加工とは：種類・冷間と熱間・切削との違いと選び方 METAL FORMING BASICS](https://ygms3208.github.io/machine-tools/guide/forming-basics/)

- [せん断・打抜き：クリアランス・切り口・抜き力の計算とファインブランキング SHEARING & BLANKING](https://ygms3208.github.io/machine-tools/guide/shearing/)

- [曲げ加工：プレスブレーキの V 幅・曲げ力・スプリングバック・展開長 BENDING](https://ygms3208.github.io/machine-tools/guide/bending/)

- [深絞り：絞り比・ブランク径・しわと割れ・再絞りとしごき DEEP DRAWING](https://ygms3208.github.io/machine-tools/guide/deep-drawing/)

- [プレス機械と金型：機械式・サーボ・油圧の違い、能力・ダイハイト・SPM、順送とトランスファ PRESS MACHINES & DIES](https://ygms3208.github.io/machine-tools/guide/press-machines/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「板金加工の流れ：展開・切断（レーザ・タレパン）・曲げ・溶接と精度の目安」https://ygms3208.github.io/machine-tools/guide/sheet-metal/（更新 2026-12-03、CC BY-NC 4.0）
