---
title: "A6061とは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-a6061/
description: "A6061（Al-Mg-Si 系アルミニウム合金（熱処理形））の特徴と削り方。強さ・さびにくさ・削りやすさのバランスがよく、装置の部品・治具・自動車や半導体装置の部品など、アルミの削り出しでもっとも。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# A6061：特徴と削り方（切削条件の目安・トラブル対策）

A6061 は Mg と Si を含む熱処理形のアルミ合金で、T6（溶体化・人工時効）で引張強さ 260 MPa 以上になる。強さ・さびにくさ・削りやすさのバランスがよく、装置の部品・治具・自動車や半導体装置の部品など、アルミの削り出しでもっとも多く使われる。

**答え：**A6061 は Mg と Si を含む熱処理形のアルミ合金で、T6（溶体化・人工時効）で引張強さ 260 MPa 以上になる。強さ・さびにくさ・削りやすさのバランスがよく、装置の部品・治具・自動車や半導体装置の部品など、アルミの削り出しでもっとも多く使われる。

## A6061とは

| 項目 | 内容 |
|---|---|
| 分類 | Al-Mg-Si 系アルミニウム合金（熱処理形） |
| 規格 | JIS H 4000・H 4040 |
| 呼び方・別名 | 6061 |
| 削りやすさ（目安） | ●●●●◐ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| Mg | 0.8〜1.2 |
| Si | 0.40〜0.8 |
| Cu | 0.15〜0.40 |
| Cr | 0.04〜0.35 |

| 性質 | 値（目安） |
|---|---|
| 引張強さ（T6） | 260 MPa 以上（代表値は 300 MPa 前後） |
| 0.2%耐力（T6） | 240 MPa 以上 |
| 密度 | 約2.70 g/cm³ |
| 熱伝導率 | 約167 W/(m·K) |
| 線膨張係数 | 約23.6×10⁻⁶ /K |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## A6061の削り方のポイント

- T6 は切りくずが切れやすく、面もきれいに仕上がる。高速の主軸と、アルミ用のエンドミルで大きな除去量をとれる。
- 切削速度の上限は工具より主軸の回転数で決まることが多い（φ10 で 20,000 min⁻¹ なら 628 m/min）。
- 削り込むほど残留応力でそる。荒加工の後にクランプを緩め、仕上げ代を均一にしてから仕上げる。
- アルマイトで寸法が少し増える（膜厚の約半分が外側に成長する、目安）。はめあいの寸法は処理後を見込んで決める。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| エンドミル（φ10） | 超硬（アルミ用・DLC） | 300〜1000（主軸による） | 1刃 0.05〜0.15 mm |
| 正面フライス | 超硬・PCD | 500〜2000 | 1刃 0.1〜0.2 mm |
| 旋削 | 超硬（アルミ用） | 300〜1000 | 送り 0.1〜0.3 mm/rev |
| ドリル（φ10） | 超硬ドリル（アルミ用） | 100〜250 | 送り 0.15〜0.35 mm/rev |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 仕上げ後に反る | 残留応力の解放 | 荒→クランプ解放→仕上げ、両面交互 |
| 刃先に溶着 | 刃先の鈍り、クーラント不足 | 鋭い刃先、DLC、クーラント |
| アルマイト後に寸法が合わない | 膜の成長 | 処理後の寸法を見込む |

## 熱処理と仕上げ

溶体化（530℃前後）→ 焼入れ → 人工時効（160〜175℃前後）で T6。溶接すると熱の入った所が弱くなる。

## A6061（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にA6061かその仲間（アルミ）を含むもの（8件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

- [ABS・ESC油圧ユニット](https://ygms3208.github.io/parts/abs-esc-hydraulic-unit/)アルミ押出材（6061）
- [アルミ外板（フード・ドア）](https://ygms3208.github.io/parts/aluminum-closure-panels/)6000系アルミ合金板（6016・6022等）
- [バッテリケース（電池パック筐体）](https://ygms3208.github.io/parts/battery-case/)アルミ押出形材（6000系）・アルミダイカスト・超ハイテン鋼板
- [アルミ鍛造アーム](https://ygms3208.github.io/parts/forged-aluminum-control-arm/)アルミ合金（6061・6082）
- [プレス工場](https://ygms3208.github.io/parts/press-shop/)冷延鋼板（270〜590MPa）・合金化溶融亜鉛めっき鋼板（GA）・アルミ板（6000系）
- [シャワーヘッド（ガス分散板）](https://ygms3208.github.io/parts/showerhead/)アルミ合金（A6061 など）・シリコン・ニッケル
- [ステアリングナックル](https://ygms3208.github.io/parts/steering-knuckle/)ダクタイル鋳鉄（FCD450〜600）／アルミ鍛造（6061）
- [真空チャンバ（半導体製造装置）](https://ygms3208.github.io/parts/vacuum-chamber/)アルミ合金（A5052・A6061 など）・ステンレス鋼（SUS316L）

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [A5052](https://ygms3208.github.io/machine-tools/guide/material-a5052/) | 熱処理しない板材。溶接・曲げに向く |
| [A7075](https://ygms3208.github.io/machine-tools/guide/material-a7075/) | もっと強い（T6 で 500 MPa 超）。値段が高く、さびやすい |
| [ADC12](https://ygms3208.github.io/machine-tools/guide/material-adc12/) | ダイカスト用の鋳物 |

## A6061のよくある質問

**Q. A6061 と A6063 の違いは？**

A6063 は押出しに向き、サッシや形材に使う。強さは A6061 より低い。削り出しの部品は A6061 が多い。

**Q. A6061 を溶接してよい？**

溶接できるが、熱の入った所の強さが落ちる（T6 の効果が消える）。強さが要るならボルト結合や、溶接後の熱処理を考える。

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
出典：製造工程図鑑「A6061：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-a6061/（更新 2026-12-03、CC BY-NC 4.0）
