---
title: "SKD61とは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-skd61/
description: "SKD61（熱間金型用の合金工具鋼）の特徴と削り方。ダイカスト型・熱間鍛造型・押出し型に使う。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-05
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# SKD61：特徴と削り方（切削条件の目安・トラブル対策）

**答え：**SKD61 は Cr 約5%・Mo・V を含む熱間金型用ダイス鋼で、高温でも強さが落ちにくく、熱割れ（ヒートチェック）に強い。ダイカスト型・熱間鍛造型・押出し型に使う。焼入れ・焼戻しで HRC 45〜52 にして使い、荒加工は焼なまし材、仕上げは焼入れ後に行うことが多い。

## SKD61とは

| 項目 | 内容 |
|---|---|
| 分類 | 熱間金型用の合金工具鋼 |
| 規格 | JIS G 4404 |
| 呼び方・別名 | ダイス鋼（熱間） |
| 削りやすさ（目安） | ●●○○○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| C | 0.35〜0.42 |
| Si | 0.80〜1.20 |
| Cr | 4.80〜5.50 |
| Mo | 1.00〜1.50 |
| V | 0.80〜1.15 |

| 性質 | 値（目安） |
|---|---|
| 硬さ（焼なまし） | HB 229 以下 |
| 硬さ（焼入れ・焼戻し） | HRC 45〜52 |
| 密度 | 約7.8 g/cm³ |
| 熱伝導率 | 約25〜30 W/(m·K) |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## SKD61の削り方のポイント

- 焼なまし材は S45C より少し削りにくい程度。型の荒加工は大径の工具で高送り。
- 焼入れ後（HRC 48前後）は高硬度用のエンドミルで仕上げられる。型の彫りは等高線で、残り代を均一にしてから仕上げる。
- 冷却水の穴（深穴）はガンドリルで焼入れ前にあける。
- 型の表面は窒化処理で硬くし、溶損・かじりを防ぐことが多い。窒化の前に仕上げを済ませる。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| エンドミル（焼なまし材） | 超硬 | 80〜150 | 1刃 0.05〜0.1 mm（高送りは別） |
| エンドミル（HRC 45〜50） | 高硬度用コーテッド超硬 | 50〜120 | 1刃 0.02〜0.05 mm |
| 深穴（冷却穴） | ガンドリル | 50〜80 | 送り 0.01〜0.03 mm/rev（φ8前後） |
| 放電加工 | 銅・グラファイト電極 | — | 仕上げで白層を減らす |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 型の表面にヒートチェック | 加熱・冷却の繰り返し | 型温の管理、窒化、硬さの選び方 |
| 焼入れで割れる | 冷却穴・角の応力集中 | 穴の位置、角の丸み |
| 工具寿命がばらつく | 焼入れ後の硬さのむら | 受入れで硬さを測る |

## 熱処理と仕上げ

焼なまし → 焼入れ（真空・ガス冷却）→ 焼戻し2回以上（HRC 45〜52）。表面は窒化・PVD 処理。

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [SKD11](https://ygms3208.github.io/machine-tools/guide/material-skd11/) | 冷間用。より硬く摩耗に強いが、熱割れには弱い |

## SKD61のよくある質問

**Q. ダイカスト型の硬さはどのくらい？**

HRC 44〜48 前後が目安。高くすると摩耗に強いが割れやすくなる。型メーカー・材料メーカーの推奨で決める。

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
出典：製造工程図鑑「SKD61：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-skd61/（更新 2026-12-05、CC BY-NC 4.0）
