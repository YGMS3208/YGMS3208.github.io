---
title: "曲げ加工とは｜プレスブレーキのV幅（板厚の8倍）・曲げ力の計算・スプリングバック・展開長とKファクタ｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/bending/
description: "板金の曲げ加工の基本。プレスブレーキのV曲げ、V幅の目安（板厚の約8倍）と内R・最小フランジ長さ、曲げ力の計算、スプリングバックの見込みと対策、展開長とKファクタ、最小曲げ半径と割れ。曲げ力の計算ツール付き。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 曲げ加工：プレスブレーキの V 幅・曲げ力・スプリングバック・展開長

板金の曲げは、プレスブレーキで V 字の型に押し込む V 曲げが基本。V 幅は板厚の約8倍、内側の曲げ半径は V 幅の約1/6、必要な力は板厚の2乗に比例して V 幅に反比例する（目安）。曲げた後の戻り（スプリングバック）と、展開長（Kファクタ）の見込みが精度を決める。

**答え：**プレスブレーキの V 曲げでは、**V 幅（ダイの溝の幅）を板厚の約8倍**にするのが基本で、そのとき内側の曲げ半径は **V 幅の約1/6**、曲げられる最小のフランジの長さは **V 幅の約0.7倍**になる（エアベンド・軟鋼の目安）。必要な力は **P ≒ 1.33×曲げ長さ×板厚²×引張強さ÷V 幅**で見積もる。

## 曲げの方法

| 方法 | やり方 | 特徴 |
|---|---|---|
| エアベンド（V曲げ） | パンチを途中まで押し込み、3点で曲げる | 1つの型でいろいろな角度。スプリングバックが出る。現在の主流 |
| ボトミング・コイニング | 型の底まで押し付ける | 角度が安定するが、大きな力が要る |
| L曲げ（片持ち） | 板を押さえて片側を曲げ下ろす | 順送型・専用型で使う |
| ロール曲げ | 3本のローラで丸く曲げる | 円筒・大きな R（[ベンディングロール](https://ygms3208.github.io/equipment/plate-bending-roll/)） |

## V幅と曲げ力の計算

- P ≒ 1.33 × b × t² × σB ÷ V（P：曲げ力（N）、b：曲げ長さ（mm）、t：板厚、σB：引張強さ（N/mm²）、V：V 幅（mm））
- 内R ≒ V ÷ 6、最小フランジ ≒ 0.7 × V（エアベンド・軟鋼の目安）

（計算ツール：ページ上で値を入れて試せます）

係数はプレスブレーキのメーカーの曲げ力表で違う。表がある場合は表を優先する。ステンレスは軟鋼の約1.5倍、アルミは約半分の力が目安。

## スプリングバック（曲げた後の戻り）

曲げた板は、力を抜くと弾性の分だけ少し開く。**引張強さが高いほど、板が薄いほど、曲げ半径が大きいほど**戻りは大きい。軟鋼のエアベンドで1〜3°前後、ステンレス・高張力鋼はそれ以上が目安。対策は、戻る分だけ深く曲げる（角度の補正）、ボトミング、角度を測って自動で補正するプレスブレーキ。

## 展開長と Kファクタ

曲げると外側は伸び、内側は縮む。伸びも縮みもしない面（中立軸）の位置を板厚に対する比で表したものが Kファクタで、**0.3〜0.5 前後**（目安）。展開長は「まっすぐな部分の長さ＋曲げ部の中立軸の長さ」で求める。

- 曲げ部の長さ ＝ π × (内R ＋ K × t) × 曲げ角 ÷ 180（曲げ角は度。実際は材料と設備で曲げて測った値（曲げ代の表）で合わせる）

## 曲げのトラブル

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 角度がばらつく | 板厚・強さのばらつき、スプリングバック | 角度補正、ロットごとの確認、ボトミング |
| 外側が割れる | 曲げ半径が小さい、圧延方向 | 最小曲げ半径（軟鋼で板厚の0.5〜1倍、6061-T6は2〜3倍が目安）を守る、圧延方向と直角に曲げる |
| 寸法（フランジの長さ）がずれる | 展開長・突き当て | 曲げ代の表を材料ごとに持つ、突き当ての確認 |
| 穴が変形する | 穴が曲げ線に近い | 穴を曲げ線から板厚の2〜3倍以上離す（目安） |

## 曲げを使う部品

この図鑑の部品のうち、工程でこれらの設備を使うもの（24件、最大12件を表示）。部品ごとに、工程の順番と設備を図解している。

- [アルミ外板（フード・ドア）](https://ygms3208.github.io/parts/aluminum-closure-panels/)ヘミング装置
- [車体溶接工場（ボデー）](https://ygms3208.github.io/parts/body-shop/)ヘミング装置
- [台車枠](https://ygms3208.github.io/parts/bogie-frame/)プレスブレーキ（曲げ加工機）
- [排気系・触媒コンバータ](https://ygms3208.github.io/parts/catalytic-converter/)パイプベンダー
- [データセンター用低圧配電盤（発電機盤・閉鎖形）](https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/)プレスブレーキ（曲げ加工機）
- [データセンター用主燃料タンク・移送ポンプユニット](https://ygms3208.github.io/parts/data-center-main-fuel-tank/)ベンディングロール（板曲げロール）
- [データセンター用高圧配電盤（メタルクラッド形）](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/)プレスブレーキ（曲げ加工機）
- [データセンター用大容量UPS（インバータ盤・蓄電池盤）](https://ygms3208.github.io/parts/data-center-ups/)プレスブレーキ（曲げ加工機）
- [ブーム（油圧ショベル）](https://ygms3208.github.io/parts/excavator-boom/)プレスブレーキ（曲げ加工機）
- [ガスタービン 燃焼器（ライナ・尾筒）](https://ygms3208.github.io/parts/gas-turbine-combustor/)ベンディングロール（板曲げロール）
- [データセンター用発電機並列盤（同期・負荷分担）](https://ygms3208.github.io/parts/generator-paralleling-switchgear/)プレスブレーキ（曲げ加工機）
- [同期発電機 固定子フレーム](https://ygms3208.github.io/parts/generator-stator-frame/)ベンディングロール（板曲げロール）・プレスブレーキ（曲げ加工機）

## 曲げのよくある質問

**Q. V 幅を小さくするとどうなる？**

内 R が小さくなり、短いフランジも曲げられるが、必要な力が大きくなり（V 幅に反比例）、型と板に跡が付きやすい。

**Q. 板金の図面の寸法は内寸？外寸？**

会社と図面で違う。曲げの寸法が外寸か内寸かを図面で確かめ、展開の計算に合わせる。

## ほかのガイド

- [塑性加工とは：種類・冷間と熱間・切削との違いと選び方 METAL FORMING BASICS](https://ygms3208.github.io/machine-tools/guide/forming-basics/)

- [せん断・打抜き：クリアランス・切り口・抜き力の計算とファインブランキング SHEARING & BLANKING](https://ygms3208.github.io/machine-tools/guide/shearing/)

- [深絞り：絞り比・ブランク径・しわと割れ・再絞りとしごき DEEP DRAWING](https://ygms3208.github.io/machine-tools/guide/deep-drawing/)

- [プレス機械と金型：機械式・サーボ・油圧の違い、能力・ダイハイト・SPM、順送とトランスファ PRESS MACHINES & DIES](https://ygms3208.github.io/machine-tools/guide/press-machines/)

- [板金加工の流れ：展開・切断（レーザ・タレパン）・曲げ・溶接と精度の目安 SHEET METAL](https://ygms3208.github.io/machine-tools/guide/sheet-metal/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「曲げ加工：プレスブレーキの V 幅・曲げ力・スプリングバック・展開長」https://ygms3208.github.io/machine-tools/guide/bending/（更新 2026-12-03、CC BY-NC 4.0）
