---
title: "SCM435とは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-scm435/
description: "SCM435（クロムモリブデン鋼（機械構造用合金鋼））の特徴と削り方。高強度ボルト・軸・歯車・コネクティングロッドなどに使う。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# SCM435：特徴と削り方（切削条件の目安・トラブル対策）

SCM435 は Cr と Mo を加えた機械構造用合金鋼（クロモリ）で、焼入れ・焼戻し（調質）で 900 MPa 級の強さと粘りを両立する。高強度ボルト・軸・歯車・コネクティングロッドなどに使う。調質後に削ることが多く、硬いぶん S45C より切削速度を下げる。

**答え：**SCM435 は Cr と Mo を加えた機械構造用合金鋼（クロモリ）で、焼入れ・焼戻し（調質）で 900 MPa 級の強さと粘りを両立する。高強度ボルト・軸・歯車・コネクティングロッドなどに使う。調質後に削ることが多く、硬いぶん S45C より切削速度を下げる。

## SCM435とは

| 項目 | 内容 |
|---|---|
| 分類 | クロムモリブデン鋼（機械構造用合金鋼） |
| 規格 | JIS G 4053 |
| 呼び方・別名 | クロモリ鋼 |
| 削りやすさ（目安） | ●●◐○○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| C | 0.33〜0.38 |
| Si | 0.15〜0.35 |
| Mn | 0.60〜0.90 |
| Cr | 0.90〜1.20 |
| Mo | 0.15〜0.30 |

| 性質 | 値（目安） |
|---|---|
| 引張強さ（焼入れ・焼戻し） | 930 MPa 以上 |
| 硬さ（同） | HB 269〜331（HRC 28〜35 前後） |
| 密度 | 約7.85 g/cm³ |
| 熱伝導率 | 約40 W/(m·K) |
| 焼入れ性 | S45C より深くまで焼きが入る |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## SCM435の削り方のポイント

- 調質材（HRC 30前後）は、切削速度を S45C の 7〜8割に下げ、刃先の強い材種（P20〜P30）を使う。
- 熱がこもりやすく、刃先の摩耗が速い。工具寿命は切削速度に強く効くので、速度を少し下げるだけで寿命が大きく延びる（テイラーの寿命式）。
- ねじ・細い穴は工具が欠けやすい。タップは下穴をきちんとあけ、同期タップで送りを合わせる。
- 焼入れ後の寸法変化を見込んで、精度の要る面は研削で仕上げる。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| 旋削（調質材） | コーテッド超硬 P20〜P30 | 120〜200 | 送り 0.15〜0.3 mm/rev |
| エンドミル（φ10） | 超硬（TiAlN系） | 60〜120 | 1刃 0.03〜0.06 mm |
| ドリル（φ10） | 超硬ドリル（内部給油） | 50〜80 | 送り 0.1〜0.2 mm/rev |
| タップ（M10） | 粉末ハイス・超硬 | 8〜15 | ピッチ送り（同期） |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 工具寿命が短い | 調質で硬い、速度が高すぎる | 速度を 1〜2割下げる、材種を硬めに、クーラントを十分に |
| タップが折れる | 下穴が小さい・曲がっている、切りくずが詰まる | 下穴径を確かめる、止まり穴はスパイラル、ペック |
| 焼入れで曲がる | 細長い部品の焼入れひずみ | 焼入れ後の矯正と研削代を見込む |

## 熱処理と仕上げ

焼入れ（油）・焼戻しで調質して使うのが基本。窒化（表面を硬くする）や高周波焼入れも使う。浸炭するなら炭素の少ない SCM415・SCM420 を使う。

## SCM435（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にSCM435かその仲間（鋼）を含むもの（8件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

- [同期発電機 回転子軸](https://ygms3208.github.io/parts/generator-rotor-shaft/)機械構造用炭素鋼（S45C相当）・低合金鋼（SCM440相当など）の鍛鋼品
- [高強度ボルト](https://ygms3208.github.io/parts/high-strength-bolt/)機械構造用合金鋼（SCM435・ボロン鋼）
- [中速機関コンロッド（斜め割り・マリン形）](https://ygms3208.github.io/parts/medium-speed-engine-connecting-rod/)Cr-Mo鋼・Ni-Cr-Mo鋼（鍛造・調質）
- [中速機関クランク軸（一体鍛造）](https://ygms3208.github.io/parts/medium-speed-engine-crankshaft/)Cr-Mo鋼・Ni-Cr-Mo鋼（調質）
- [中速機関ピストン（組立式）](https://ygms3208.github.io/parts/medium-speed-engine-piston/)クラウン：鍛鋼（Cr-Mo鋼）／スカート：ダクタイル鋳鉄・鍛造アルミ合金
- [モータシャフト（中空）・レゾルバ](https://ygms3208.github.io/parts/motor-shaft-resolver/)機械構造用鋼（SCM440）・肌焼鋼、電磁鋼板（レゾルバ）
- [精密ボールねじ（研削ボールねじ）](https://ygms3208.github.io/parts/precision-ball-screw/)ねじ軸：クロムモリブデン鋼・軸受鋼（SCM・SUJ2）／ナット：肌焼鋼
- [タイロッド・ボールジョイント](https://ygms3208.github.io/parts/tie-rod-ball-joint/)機械構造用鋼（S45C・SCM435）

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [S45C](https://ygms3208.github.io/machine-tools/guide/material-s45c/) | 安いが焼きが入る深さが浅い。細い部品なら代わりになることも |
| [SCM415・SCM420](https://ygms3208.github.io/machine-tools/guide/material-scm415/) | 炭素が少ない浸炭用。表面だけ硬くする歯車・軸に |

## SCM435のよくある質問

**Q. SCM435 と SCM440 の違いは？**

炭素量の違いで、SCM440 のほうが強い。どちらも調質して使い、削り方は似ている。

**Q. 生材と調質材、どちらで削る？**

精度と寸法の安定を重視するなら、調質材を削って仕上げる（焼入れによるひずみが出ない）。生材で荒加工→調質→仕上げ加工、という順も多い。

ほかの材料との比べ方は[被削材の選び方と削りやすさ比較](https://ygms3208.github.io/machine-tools/guide/work-materials/)、工具の材種とコーティングは[切削工具の種類・材種と傷み方](https://ygms3208.github.io/machine-tools/guide/cutting-tools/)へ。

## ほかのガイド

- [被削材の選び方と削りやすさ比較：鋼・ステンレス・アルミ・チタン・樹脂 WORK MATERIALS](https://ygms3208.github.io/machine-tools/guide/work-materials/)

- [S45C：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: S45C](https://ygms3208.github.io/machine-tools/guide/material-s45c/)

- [SS400：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SS400](https://ygms3208.github.io/machine-tools/guide/material-ss400/)

- [SCM415・SCM420（浸炭鋼）：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SCM415](https://ygms3208.github.io/machine-tools/guide/material-scm415/)

- [SUJ2：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SUJ2](https://ygms3208.github.io/machine-tools/guide/material-suj2/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「SCM435：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-scm435/（更新 2026-12-03、CC BY-NC 4.0）
