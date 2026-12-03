---
title: "SUS440Cとは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-sus440c/
description: "SUS440C（マルテンサイト系ステンレス鋼）の特徴と削り方。さびにくさと硬さが要る軸受・バルブ部品・刃物・ノズルに使う。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# SUS440C：特徴と削り方（切削条件の目安・トラブル対策）

SUS440C は炭素約1%・クロム約17%のマルテンサイト系ステンレスで、焼入れで HRC 58 以上になる。さびにくさと硬さが要る軸受・バルブ部品・刃物・ノズルに使う。焼なまし材を削り、焼入れ後は研削で仕上げる。炭化物が多く、焼なまし材でも削りにくい。

**答え：**SUS440C は炭素約1%・クロム約17%のマルテンサイト系ステンレスで、焼入れで HRC 58 以上になる。さびにくさと硬さが要る軸受・バルブ部品・刃物・ノズルに使う。焼なまし材を削り、焼入れ後は研削で仕上げる。炭化物が多く、焼なまし材でも削りにくい。

## SUS440Cとは

| 項目 | 内容 |
|---|---|
| 分類 | マルテンサイト系ステンレス鋼 |
| 規格 | JIS G 4303 |
| 呼び方・別名 | 焼入れできるステンレス |
| 削りやすさ（目安） | ●◐○○○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| C | 0.95〜1.20 |
| Cr | 16.00〜18.00 |
| Mo | 0.75以下 |

| 性質 | 値（目安） |
|---|---|
| 硬さ（焼なまし） | HB 269 以下 |
| 硬さ（焼入れ・焼戻し） | HRC 58 以上 |
| 密度 | 約7.7 g/cm³ |
| 熱伝導率 | 約24 W/(m·K) |
| 磁性 | あり |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## SUS440Cの削り方のポイント

- 焼なまし材でも大きな炭化物が刃先を摩耗させる。速度は SUS304 よりさらに低めから。
- 焼入れ後は研削。研削焼けと割れに気を付ける。
- さびにくさは SUS304 より劣る（硬さと引き換え）。用途に合った表面仕上げと防錆を。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| 旋削（焼なまし材） | コーテッド超硬 | 80〜150 | 送り 0.1〜0.25 mm/rev |
| エンドミル（焼なまし材） | 超硬 | 40〜80 | 1刃 0.02〜0.05 mm |
| 研削（焼入れ後） | CBN・アルミナ砥石 | — | 焼けに注意 |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 工具の摩耗が速い | 炭化物 | 速度を下げる、硬めの材種 |
| 焼入れ後に割れる | 形状・研削の熱 | 角の丸み、研削条件 |

## 熱処理と仕上げ

焼なまし → 焼入れ（1,010〜1,070℃から油冷または空冷）→ 低温焼戻し。サブゼロ処理で残留オーステナイトを減らす。

## SUS440C（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にSUS440Cかその仲間（ステンレス）を含むもの（13件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

- [骨用ドリル（手術用）](https://ygms3208.github.io/parts/bone-drill/)マルテンサイト系ステンレス鋼（SUS420J2・SUS440C など）
- [骨接合スクリュー](https://ygms3208.github.io/parts/bone-screw/)チタン合金（Ti-6Al-4V ELI）・ステンレス鋼（SUS316L）
- [排気系・触媒コンバータ](https://ygms3208.github.io/parts/catalytic-converter/)セラミック担体（コージェライト・SiC）・貴金属・ステンレス鋼管
- [可変ピッチプロペラ（ハブ・翼・油圧機構）](https://ygms3208.github.io/parts/controllable-pitch-propeller/)ハブ：鋳鋼・ステンレス鋳鋼・銅合金／翼：ニッケルアルミ青銅・ステンレス鋳鋼／内部機構：鍛鋼
- [燃料噴射インジェクタ（直噴）](https://ygms3208.github.io/parts/fuel-injector/)高合金鋼・マルテンサイト系ステンレス
- [ガスエンジン 副室・ガス供給弁](https://ygms3208.github.io/parts/gas-engine-prechamber-gas-valve/)耐熱鋼・Ni基耐熱合金（副室）、ステンレス鋼・焼入れ鋼（ガス供給弁）、電磁コイル
- [ガスタービン 圧縮機翼（動翼・静翼）](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/)12Cr系ステンレス鋼・析出硬化系ステンレス鋼（17-4PH相当）／チタン合金（Ti-6Al-4V）
- [発電機セット排気系（サイレンサ・伸縮継手）](https://ygms3208.github.io/parts/genset-exhaust-silencer/)炭素鋼板（SS400）・ステンレス鋼（SUS304・SUS321）・ロックウール
- [発電機セット燃料デイタンク（小出槽）](https://ygms3208.github.io/parts/genset-fuel-day-tank/)鋼板（SS400）・ステンレス鋼
- [舶用排ガススクラバ（SOx洗浄塔）](https://ygms3208.github.io/parts/marine-exhaust-gas-scrubber/)高耐食ステンレス鋼（二相鋼・高モリブデン鋼）・ニッケル合金・FRP
- [舶用SCR脱硝装置（反応器・触媒）](https://ygms3208.github.io/parts/marine-scr-denox-system/)反応器：鋼板（耐熱鋼・ステンレス鋼）／触媒：酸化チタン・バナジウム系のハニカムなど
- [真空チャンバ（半導体製造装置）](https://ygms3208.github.io/parts/vacuum-chamber/)アルミ合金（A5052・A6061 など）・ステンレス鋼（SUS316L）
- [データセンター用真空遮断器（VCB）](https://ygms3208.github.io/parts/vacuum-circuit-breaker/)真空バルブ：アルミナ磁器・無酸素銅・銅クロム（CuCr）接点・ステンレスベローズ／操作機構：鋼

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [SUJ2](https://ygms3208.github.io/machine-tools/guide/material-suj2/) | さびるが安く、削りやすい軸受鋼 |
| [SUS304](https://ygms3208.github.io/machine-tools/guide/material-sus304/) | 焼入れでは硬くならないが、さびにくい |

## SUS440Cのよくある質問

**Q. SUS440C と SUS420J2 の違いは？**

SUS420J2 は炭素が少なく（0.26〜0.40%）、焼入れ硬さは HRC 50 前後。刃物・ノズル・シャフトなど、SUS440C ほどの硬さが要らない所に使う。

ほかの材料との比べ方は[被削材の選び方と削りやすさ比較](https://ygms3208.github.io/machine-tools/guide/work-materials/)、工具の材種とコーティングは[切削工具の種類・材種と傷み方](https://ygms3208.github.io/machine-tools/guide/cutting-tools/)へ。

## ほかのガイド

- [被削材の選び方と削りやすさ比較：鋼・ステンレス・アルミ・チタン・樹脂 WORK MATERIALS](https://ygms3208.github.io/machine-tools/guide/work-materials/)

- [S45C：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: S45C](https://ygms3208.github.io/machine-tools/guide/material-s45c/)

- [SS400：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SS400](https://ygms3208.github.io/machine-tools/guide/material-ss400/)

- [SCM435：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SCM435](https://ygms3208.github.io/machine-tools/guide/material-scm435/)

- [SCM415・SCM420（浸炭鋼）：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SCM415](https://ygms3208.github.io/machine-tools/guide/material-scm415/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「SUS440C：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-sus440c/（更新 2026-12-03、CC BY-NC 4.0）
