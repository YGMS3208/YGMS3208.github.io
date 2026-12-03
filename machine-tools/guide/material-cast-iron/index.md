---
title: "鋳鉄とは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-cast-iron/
description: "鋳鉄（ねずみ鋳鉄（FC）・球状黒鉛鋳鉄（FCD））の特徴と削り方。エンジンブロック・ブレーキ部品・工作機械のベッドやコラムに使う。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 鋳鉄（FC・FCD）：特徴と削り方（切削条件の目安・トラブル対策）

鋳鉄は炭素を 2%以上含む鉄の鋳物で、ねずみ鋳鉄（FC）は黒鉛が片状、球状黒鉛鋳鉄（FCD、ダクタイル鋳鉄）は球状になっている。エンジンブロック・ブレーキ部品・工作機械のベッドやコラムに使う。FC は切りくずが粉状に細かく切れて削りやすく、振動を吸収する。FCD は強く粘りがあるぶん、FC より削りにくい。

**答え：**鋳鉄は炭素を 2%以上含む鉄の鋳物で、ねずみ鋳鉄（FC）は黒鉛が片状、球状黒鉛鋳鉄（FCD、ダクタイル鋳鉄）は球状になっている。エンジンブロック・ブレーキ部品・工作機械のベッドやコラムに使う。FC は切りくずが粉状に細かく切れて削りやすく、振動を吸収する。FCD は強く粘りがあるぶん、FC より削りにくい。

## 鋳鉄とは

| 項目 | 内容 |
|---|---|
| 分類 | ねずみ鋳鉄（FC）・球状黒鉛鋳鉄（FCD） |
| 規格 | JIS G 5501（FC）・G 5502（FCD） |
| 呼び方・別名 | FC250・FC300・FCD450・FCD600 など |
| 削りやすさ（目安） | ●●●●○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| C | 約3.0〜3.8（材種による） |
| Si | 約1.5〜2.8 |
| 規定 | FC・FCD は主に強さで規定 |

| 性質 | 値（目安） |
|---|---|
| 引張強さ（FC250） | 250 MPa 以上 |
| 引張強さ（FCD450） | 450 MPa 以上（伸び 10%以上） |
| 硬さ（目安） | FC250 は HB 180〜240、FCD450 は HB 140〜210 |
| 密度 | 約7.0〜7.3 g/cm³ |
| 振動減衰 | FC は鋼より大きい（工作機械のベッドに使う理由） |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## 鋳鉄の削り方のポイント

- FC は切りくずが細かい粉になり、乾式（クーラントなし）で削ることが多い。粉じんが機械のしゅう動面に入らないよう、集じんとカバーを。
- 鋳肌（表面の砂や硬い層）は工具を傷める。1回目の切込みは鋳肌の下まで入れる。
- 高速加工にはセラミック（窒化けい素）や CBN が使え、FC の正面フライスは数百 m/min（目安）で削れる。FCD には CBN が合わないことがあり、メーカーの推奨で選ぶ。
- 鋳巣（内部の空洞）が加工面に出ることがある。加工後の目視・漏れ試験で見つける。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| 旋削（FC） | コーテッド超硬 K10〜K20 | 150〜300 | 送り 0.2〜0.5 mm/rev |
| 旋削（FC・高速） | セラミック（窒化けい素） | 400〜800 | 送り 0.2〜0.4 mm/rev（乾式） |
| 旋削（FCD） | コーテッド超硬 K・P 兼用 | 120〜250 | 送り 0.15〜0.35 mm/rev |
| ドリル（φ10） | 超硬ドリル | 70〜120 | 送り 0.2〜0.3 mm/rev |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 刃先が早く摩耗する | 鋳肌・硬い組織（チル） | 鋳肌の下を削る、K種の材種 |
| 角が欠ける（エッジの欠け） | もろさ | 抜け側の面取り、送りを落とす |
| 鋳巣が出る | 鋳造の欠陥 | 鋳造側への対策、加工後の検査 |

## 熱処理と仕上げ

応力除去焼なまし（加工後のひずみを減らす）、FCD の焼ならし・焼入れ（オーステンパで ADI にする）など。工作機械のベッドは、荒加工後に寝かせる・焼鈍してから仕上げる。

## 鋳鉄（またはその仲間）でつくる部品

この図鑑の部品のうち、材料に鋳鉄かその仲間（鋳鉄）を含むもの（29件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

- [軸箱（軸受箱）](https://ygms3208.github.io/parts/axle-box/)鋳鋼・ダクタイル鋳鉄・アルミ合金鋳物
- [ブレーキキャリパ](https://ygms3208.github.io/parts/brake-caliper/)ダクタイル鋳鉄（FCD450〜500）／アルミ合金
- [ブレーキディスクロータ](https://ygms3208.github.io/parts/brake-rotor/)ねずみ鋳鉄（FC250・高炭素鋳鉄）
- [カムシャフト](https://ygms3208.github.io/parts/camshaft/)組立式（鋼管＋鍛造・焼結カム）／チルド鋳鉄
- [クランクシャフト](https://ygms3208.github.io/parts/crankshaft/)炭素鋼（S45C・S50C）・非調質鋼／ダクタイル鋳鉄（FCD700）
- [シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)アルミ合金（ADC12・AC2B等）／ねずみ鋳鉄（FC250）
- [デフケース](https://ygms3208.github.io/parts/differential-case/)ダクタイル鋳鉄（FCD450〜600）
- [走行減速機（遊星歯車式）](https://ygms3208.github.io/parts/final-drive/)歯車：肌焼鋼（SCM420H など）／ハウジング：ダクタイル鋳鉄
- [ガスタービン ケーシング](https://ygms3208.github.io/parts/gas-turbine-casing/)ダクタイル鋳鉄・鋳鋼（圧縮機側）／耐熱鋳鋼（タービン側）
- [同期発電機 組立・試験](https://ygms3208.github.io/parts/generator-assembly-testing/)固定子・回転子・エンドブラケット（鋳鉄・鋼板溶接）・軸受・端子箱
- [同期発電機 固定子フレーム](https://ygms3208.github.io/parts/generator-stator-frame/)一般構造用圧延鋼板（SS400相当）の溶接構造（小容量では鋳鉄製もある）
- [発電機セット用高速ディーゼル機関（組立・試運転）](https://ygms3208.github.io/parts/genset-high-speed-diesel-engine/)鋳鉄・鋳鋼（ブロック）・鍛鋼（クランク軸）・各機関部品
- [油圧ポンプ（斜板式ピストンポンプ）](https://ygms3208.github.io/parts/hydraulic-pump-block/)鋳鉄・鍛鋼（シリンダブロック）、浸炭鋼（ピストン）、銅合金（摺動面）
- [シリンダフレーム（掃気室一体）](https://ygms3208.github.io/parts/low-speed-engine-cylinder-frame/)ねずみ鋳鉄（片状黒鉛鋳鉄）／鋼板溶接構造

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [S45C](https://ygms3208.github.io/machine-tools/guide/material-s45c/) | 強く粘る。削ると連続した切りくずが出る |

## 鋳鉄のよくある質問

**Q. 鋳鉄はクーラントを使わない？**

FC は乾式が多いが、粉じんと熱変位の対策でミストや水溶性を使うこともある。FCD は水溶性クーラントを使うことが多い（目安）。

**Q. 工作機械のベッドがなぜ鋳鉄？**

形の自由度が高く、振動を吸収し（減衰）、熱で変形しにくく、案内面をきさげで仕上げられるため。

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
出典：製造工程図鑑「鋳鉄（FC・FCD）：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-cast-iron/（更新 2026-12-03、CC BY-NC 4.0）
