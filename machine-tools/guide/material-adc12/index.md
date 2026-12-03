---
title: "ADC12とは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-adc12/
description: "ADC12（ダイカスト用アルミニウム合金）の特徴と削り方。トランスミッションケース・エンジン部品・モータケース・家電の筐体など、ダイカスト品の大半がこの材料。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# ADC12（アルミダイカスト）：特徴と削り方（切削条件の目安・トラブル対策）

ADC12 は Si 約11%・Cu 約2.5%を含むダイカスト用のアルミ合金で、湯流れがよく、薄く複雑な形を高速で鋳造できる。トランスミッションケース・エンジン部品・モータケース・家電の筐体など、ダイカスト品の大半がこの材料。硬い Si 粒子が工具を摩耗させるので、量産では PCD（ダイヤモンド焼結体）工具を使う。

**答え：**ADC12 は Si 約11%・Cu 約2.5%を含むダイカスト用のアルミ合金で、湯流れがよく、薄く複雑な形を高速で鋳造できる。トランスミッションケース・エンジン部品・モータケース・家電の筐体など、ダイカスト品の大半がこの材料。硬い Si 粒子が工具を摩耗させるので、量産では PCD（ダイヤモンド焼結体）工具を使う。

## ADC12とは

| 項目 | 内容 |
|---|---|
| 分類 | ダイカスト用アルミニウム合金 |
| 規格 | JIS H 5302 |
| 呼び方・別名 | アルミダイカスト材 |
| 削りやすさ（目安） | ●●●●○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| Si | 9.6〜12.0 |
| Cu | 1.5〜3.5 |
| Fe | 1.3以下 |
| Zn | 1.0以下 |

| 性質 | 値（目安） |
|---|---|
| 引張強さ（参考値） | 約230 MPa |
| 密度 | 約2.7 g/cm³ |
| 熱伝導率 | 約96 W/(m·K) |
| 特徴 | 鋳巣が内部にあり、熱処理（T6）は基本しない |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## ADC12の削り方のポイント

- Si 粒子が刃先を削るように摩耗させる。量産は PCD 工具で、超硬なら摩耗を見て早めに替える。
- 鋳巣（ガス・引け）が加工面に出る。重要なシール面の位置と鋳造方案を、加工側と鋳造側で一緒に決める。
- 薄肉のケースはクランプで変形する。治具の受けと押さえの位置を、ケースの剛性の高い所に置く。
- 加工後の洗浄と清浄度（切りくず・バリ）が、ミッションケースなどの品質を決める。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| 正面フライス | PCD | 1000〜3000（目安） | 1刃 0.05〜0.2 mm |
| エンドミル | 超硬（DLC）・PCD | 300〜1500 | 1刃 0.05〜0.12 mm |
| ドリル・リーマ | 超硬・PCD | 150〜400 | 送り 0.1〜0.3 mm/rev |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 工具の摩耗が速い | Si 粒子 | PCD 工具 |
| 加工面に穴（鋳巣） | 鋳造の欠陥 | 鋳造方案・減圧鋳造、X 線・漏れ試験 |
| ケースが変形して寸法が出ない | 薄肉・クランプ | 治具の受け・押さえの位置 |

## 熱処理と仕上げ

ADC12 は基本的に熱処理しない（鋳巣が膨れるため）。強さが要るなら AC4CH などの鋳物材を T6 で使う。

## ADC12（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にADC12かその仲間（アルミ）を含むもの（10件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

- [アルミホイール](https://ygms3208.github.io/parts/aluminum-wheel/)アルミ合金（AC4CH）
- [バッテリケース（電池パック筐体）](https://ygms3208.github.io/parts/battery-case/)アルミ押出形材（6000系）・アルミダイカスト・超ハイテン鋼板
- [電池モジュール・パック](https://ygms3208.github.io/parts/battery-pack/)セル・アルミ押出材またはダイカスト・鋼板
- [シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)アルミ合金（ADC12・AC2B等）／ねずみ鋳鉄（FC250）
- [シリンダーヘッド](https://ygms3208.github.io/parts/cylinder-head/)アルミ合金（AC4B・AC2B等）
- [モータ・e-Axleハウジング](https://ygms3208.github.io/parts/e-axle-housing/)アルミ合金（ADC12）
- [インバータ（組立）](https://ygms3208.github.io/parts/inverter/)パワーモジュール・制御基板・コンデンサ・アルミダイカストケース
- [ロボットアーム（鋳物）](https://ygms3208.github.io/parts/robot-arm/)アルミ合金鋳物（AC4CH など）・鋳鉄
- [トランスミッションケース](https://ygms3208.github.io/parts/transmission-case/)アルミ合金（ADC12）
- [バルブボディ（AT油圧制御）](https://ygms3208.github.io/parts/valve-body/)アルミ合金（ADC12）

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [A6061](https://ygms3208.github.io/machine-tools/guide/material-a6061/) | 展伸材。削り出しや鍛造に使う |

## ADC12のよくある質問

**Q. ADC12 はアルマイトできる？**

できるが、Si が多いため色が灰色っぽくむらになりやすい。外観が大事な部品は、塗装などを選ぶ（目安）。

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
出典：製造工程図鑑「ADC12（アルミダイカスト）：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-adc12/（更新 2026-12-03、CC BY-NC 4.0）
