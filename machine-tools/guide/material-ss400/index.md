---
title: "SS400とは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-ss400/
description: "SS400（一般構造用圧延鋼材）の特徴と削り方。成分ではなく強さで規定される材料なので、焼入れで強くする部品には使わない。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-05
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# SS400：特徴と削り方（切削条件の目安・トラブル対策）

**答え：**SS400 は引張強さ 400〜510 MPa を保証する一般構造用の圧延鋼材で、鋼板・形鋼・平鋼として、架台・フレーム・ブラケット・溶接構造物にもっとも多く使われる。成分ではなく強さで規定される材料なので、焼入れで強くする部品には使わない。

## SS400とは

| 項目 | 内容 |
|---|---|
| 分類 | 一般構造用圧延鋼材 |
| 規格 | JIS G 3101 |
| 呼び方・別名 | 一般構造用の鋼板・形鋼（エスエスヨンヒャク） |
| 削りやすさ（目安） | ●●●○○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| 規定 | 主に機械的性質で規定（P・S などの上限。成分の規定は最新の JIS で確かめる） |

| 性質 | 値（目安） |
|---|---|
| 引張強さ | 400〜510 MPa |
| 降伏点（厚さ16mm以下） | 245 MPa 以上 |
| 密度 | 約7.85 g/cm³ |
| 熱伝導率 | 約50 W/(m·K) |
| 溶接性 | よい（板厚が厚いときは予熱を検討） |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## SS400の削り方のポイント

- やわらかく粘るので、構成刃先とバリが出やすい。すくい角の大きい刃先と、十分な切削速度で切る。
- 溶接した後の構造物は、溶接ひずみで寸法が動く。溶接の後に基準面と穴を機械加工で仕上げる（溶接→加工の順）。
- 厚板は内部に圧延の残留応力があり、片面だけ大きく削るとそる。両面を交互に削る、荒加工の後にクランプを緩める。
- 炭素量が保証されないので、焼入れしても硬さが安定しない。硬さが要る部品は S45C などを選ぶ。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| 旋削 | コーテッド超硬 P15〜P25 | 150〜280 | 送り 0.15〜0.35 mm/rev |
| 正面フライス | コーテッド超硬 | 150〜250 | 1刃 0.1〜0.2 mm |
| エンドミル（φ10） | 超硬 | 90〜160 | 1刃 0.03〜0.08 mm |
| ドリル（φ10） | 超硬ドリル | 60〜100 | 送り 0.15〜0.25 mm/rev |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| バリが大きい | やわらかく粘る材料、刃先の摩耗 | 抜け側の送りを落とす、面取り工具で取る、刃先を早めに替える |
| 加工後にそる | 圧延・溶接の残留応力 | 両面を交互に削る、荒加工後にクランプを緩める、焼鈍で応力を抜く |
| 溶接部だけ硬くて欠ける | 溶接の熱で硬くなった部分 | 溶接部の切込みを避ける順番、じん性の高い材種 |

## 熱処理と仕上げ

焼入れで強くする用途には使わない。大きな溶接構造物は、溶接後に応力除去焼鈍（600℃前後が目安）をしてから仕上げ加工をすることがある。

## SS400（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にSS400かその仲間（鋼）を含むもの（8件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

- [データセンター用主燃料タンク・移送ポンプユニット](https://ygms3208.github.io/parts/data-center-main-fuel-tank/)鋼板（SS400）・ガラス繊維強化プラスチック（二重殻の外殻）・配管用炭素鋼鋼管・ポンプ
- [同期発電機 固定子フレーム](https://ygms3208.github.io/parts/generator-stator-frame/)一般構造用圧延鋼板（SS400相当）の溶接構造（小容量では鋳鉄製もある）
- [発電機セット防音パッケージ（エンクロージャ）](https://ygms3208.github.io/parts/genset-acoustic-enclosure/)鋼板（SS400・溶融亜鉛めっき鋼板）・形鋼・グラスウール／ロックウール・多孔板
- [発電機セット共通台床（ベースフレーム）](https://ygms3208.github.io/parts/genset-base-frame/)一般構造用・溶接構造用圧延鋼材（SS400・SM490級）の厚板・形鋼
- [発電機セット排気系（サイレンサ・伸縮継手）](https://ygms3208.github.io/parts/genset-exhaust-silencer/)炭素鋼板（SS400）・ステンレス鋼（SUS304・SUS321）・ロックウール
- [発電機セット燃料デイタンク（小出槽）](https://ygms3208.github.io/parts/genset-fuel-day-tank/)鋼板（SS400）・ステンレス鋼
- [主機台板（溶接構造）](https://ygms3208.github.io/parts/low-speed-engine-bedplate/)圧延鋼板（厚板）＋鋳鋼製の主軸受台
- [架構（フレームボックス）](https://ygms3208.github.io/parts/low-speed-engine-frame-box/)圧延鋼板（溶接構造）

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [S45C](https://ygms3208.github.io/machine-tools/guide/material-s45c/) | 炭素量が決まっていて焼入れできる。軸や歯車など強さが要る部品向け |

## SS400のよくある質問

**Q. SS400 と S45C、どちらを使う？**

フレーム・架台・ブラケットのように溶接してつくる構造物は SS400、軸や歯車のように削り出して強さ・硬さが要る部品は S45C が基本。

**Q. SS400 の旧称や海外の相当材は？**

SS41 が旧称。海外では ASTM A36 などが近い用途で使われるが、規定の内容が違うので図面の指示と最新の規格で確かめる。

ほかの材料との比べ方は[被削材の選び方と削りやすさ比較](https://ygms3208.github.io/machine-tools/guide/work-materials/)、工具の材種とコーティングは[切削工具の種類・材種と傷み方](https://ygms3208.github.io/machine-tools/guide/cutting-tools/)へ。

## ほかのガイド

- [被削材の選び方と削りやすさ比較：鋼・ステンレス・アルミ・チタン・樹脂 WORK MATERIALS](https://ygms3208.github.io/machine-tools/guide/work-materials/)

- [S45C：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: S45C](https://ygms3208.github.io/machine-tools/guide/material-s45c/)

- [SCM435：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SCM435](https://ygms3208.github.io/machine-tools/guide/material-scm435/)

- [SCM415・SCM420（浸炭鋼）：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SCM415](https://ygms3208.github.io/machine-tools/guide/material-scm415/)

- [SUJ2：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SUJ2](https://ygms3208.github.io/machine-tools/guide/material-suj2/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「SS400：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-ss400/（更新 2026-12-05、CC BY-NC 4.0）
