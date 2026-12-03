---
title: "SUJ2とは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-suj2/
description: "SUJ2（高炭素クロム軸受鋼）の特徴と削り方。軸受の内輪・外輪・玉・ころのほか、リニアガイドのレール、ゲージ、ピンにも使う。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# SUJ2：特徴と削り方（切削条件の目安・トラブル対策）

SUJ2 は炭素約1%・クロム約1.5%の軸受鋼で、焼入れ・焼戻しで HRC 58〜64 になり、転がり疲れに強い。軸受の内輪・外輪・玉・ころのほか、リニアガイドのレール、ゲージ、ピンにも使う。焼なまし（球状化）した状態で削り、焼入れ後は研削・超仕上げで仕上げる。

**答え：**SUJ2 は炭素約1%・クロム約1.5%の軸受鋼で、焼入れ・焼戻しで HRC 58〜64 になり、転がり疲れに強い。軸受の内輪・外輪・玉・ころのほか、リニアガイドのレール、ゲージ、ピンにも使う。焼なまし（球状化）した状態で削り、焼入れ後は研削・超仕上げで仕上げる。

## SUJ2とは

| 項目 | 内容 |
|---|---|
| 分類 | 高炭素クロム軸受鋼 |
| 規格 | JIS G 4805 |
| 呼び方・別名 | 軸受鋼（ベアリング鋼） |
| 削りやすさ（目安） | ●●○○○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| C | 0.95〜1.10 |
| Si | 0.15〜0.35 |
| Mn | 0.50以下 |
| Cr | 1.30〜1.60 |

| 性質 | 値（目安） |
|---|---|
| 硬さ（球状化焼なまし） | HB 201 以下 |
| 硬さ（焼入れ・焼戻し） | HRC 58〜64 |
| 密度 | 約7.83 g/cm³ |
| 熱伝導率 | 約40 W/(m·K) |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## SUJ2の削り方のポイント

- 焼なまし材でも炭素が多く、炭化物が刃先をこする。S45C より切削速度を 2割前後下げる。
- 焼入れ後は CBN の焼入れ鋼旋削か研削。軸受の軌道面は、研削→超仕上げで面粗さ Ra 0.1 μm 以下（目安）にする。
- 研削焼けは転がり疲れの寿命を大きく縮める。研削条件とクーラントを管理し、焼けの検査（エッチング・バルクハウゼンノイズ）をする。
- 焼入れ後は時間とともに寸法が変わる（残留オーステナイト）。精密な部品はサブゼロ処理や安定化の焼戻しをする。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| 旋削（焼なまし材） | コーテッド超硬 P10〜P20 | 120〜200 | 送り 0.1〜0.3 mm/rev |
| 焼入れ鋼旋削 | CBN | 100〜200 | 送り 0.05〜0.15 mm/rev |
| 研削（焼入れ後） | アルミナ・CBN 砥石 | 砥石周速 30〜60 m/s（CBN は 80〜120） | 焼けを出さない |
| 超仕上げ | 砥石（目の細かいもの） | — | 面粗さを仕上げる |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 研削焼け・研削割れ | 研削の熱 | ドレス、切込み・送りを下げる、クーラント |
| 焼入れ後に寸法が動く | 残留オーステナイト | サブゼロ処理・焼戻しの条件 |
| 工具の摩耗が速い | 炭化物 | 速度を下げる、硬めの材種 |

## 熱処理と仕上げ

球状化焼なまし（削れる硬さにする）→ 焼入れ（油）・低温焼戻し（HRC 58〜64）。精密品はサブゼロ処理を加える。

## SUJ2（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にSUJ2かその仲間（鋼）を含むもの（7件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

- [転がり軸受（深溝玉軸受）](https://ygms3208.github.io/parts/ball-bearing/)軸受鋼（SUJ2）
- [ドライブシャフト（等速ジョイント）](https://ygms3208.github.io/parts/driveshaft-cv-joint/)機械構造用鋼（S53C等）・軸受鋼（ボール）
- [ハブベアリング（第3世代）](https://ygms3208.github.io/parts/hub-bearing/)機械構造用炭素鋼（S55C等）・軸受鋼（SUJ2）
- [中速機関燃料噴射ポンプ（プランジャ・バレル）](https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/)プランジャ・バレル：工具鋼・軸受鋼など（焼入れ）／本体：鍛鋼
- [精密ボールねじ（研削ボールねじ）](https://ygms3208.github.io/parts/precision-ball-screw/)ねじ軸：クロムモリブデン鋼・軸受鋼（SCM・SUJ2）／ナット：肌焼鋼
- [フォーミングロール（ロール成形用）](https://ygms3208.github.io/parts/roll-forming-rolls/)冷間工具鋼（SKD11）・軸受鋼（SUJ2）
- [精密減速機（RV形）](https://ygms3208.github.io/parts/rv-reducer/)歯車・クランク軸：軸受鋼・肌焼鋼／ケース：鋳鉄・鋼

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [SUS440C](https://ygms3208.github.io/machine-tools/guide/material-sus440c/) | さびにくいステンレスの軸受材。硬さは近いが、削りにくく値段も高い |
| [浸炭鋼](https://ygms3208.github.io/machine-tools/guide/material-scm415/) | 表面だけ硬く、心部が粘い。衝撃のかかる軸受には浸炭鋼を使うこともある |

## SUJ2のよくある質問

**Q. SUJ2 はさびる？**

さびる（ステンレスではない）。防錆油や、さびが問題になる場所では SUS440C などを使う。

**Q. SUJ2 の丸棒を焼入れしたまま削れる？**

CBN で焼入れ鋼旋削すれば削れる。ドリルやタップは難しいので、穴は焼入れ前にあける。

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
出典：製造工程図鑑「SUJ2：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-suj2/（更新 2026-12-03、CC BY-NC 4.0）
