---
title: "SCM415・SCM420とは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-scm415/
description: "SCM415・SCM420（浸炭用の機械構造用合金鋼（肌焼鋼））の特徴と削り方。変速機の歯車・シャフト・等速ジョイントなど、自動車の駆動系の多くがこの材料。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# SCM415・SCM420（浸炭鋼）：特徴と削り方（切削条件の目安・トラブル対策）

SCM415・SCM420 は炭素を 0.2%前後に抑えた浸炭用の合金鋼（肌焼鋼）で、表面に炭素をしみ込ませて焼入れすると、表面は HRC 58〜62、中は粘い状態になる。変速機の歯車・シャフト・等速ジョイントなど、自動車の駆動系の多くがこの材料。浸炭前のやわらかい状態で削り、浸炭後は研削や焼入れ鋼旋削で仕上げる。

**答え：**SCM415・SCM420 は炭素を 0.2%前後に抑えた浸炭用の合金鋼（肌焼鋼）で、表面に炭素をしみ込ませて焼入れすると、表面は HRC 58〜62、中は粘い状態になる。変速機の歯車・シャフト・等速ジョイントなど、自動車の駆動系の多くがこの材料。浸炭前のやわらかい状態で削り、浸炭後は研削や焼入れ鋼旋削で仕上げる。

## SCM415・SCM420とは

| 項目 | 内容 |
|---|---|
| 分類 | 浸炭用の機械構造用合金鋼（肌焼鋼） |
| 規格 | JIS G 4053 |
| 呼び方・別名 | 肌焼鋼（はだやきこう）・SCr420・SNCM420 など |
| 削りやすさ（目安） | ●●●○○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| C | 0.13〜0.23（鋼種で異なる） |
| Mn | 0.60〜0.90 |
| Cr | 0.90〜1.20 |
| Mo | 0.15〜0.25（SCM） |

| 性質 | 値（目安） |
|---|---|
| 硬さ（浸炭前・焼ならし） | HB 150〜200 前後 |
| 表面硬さ（浸炭焼入れ・焼戻し後） | HRC 58〜62 |
| 有効硬化層深さ | 部品により 0.5〜1.5 mm 程度 |
| 密度 | 約7.85 g/cm³ |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## SCM415・SCM420の削り方のポイント

- 浸炭前の素材はやわらかく粘る。切りくずが伸びやすいので、ブレーカと送りで切る。歯切り（ホブ）の前の旋削は、面の荒れが歯切りの基準を狂わせないよう、基準面をきれいに仕上げる。
- 鍛造後の組織がばらつくと、削りやすさも浸炭のひずみもばらつく。等温焼なましで組織をそろえた素材が、量産ではよく使われる。
- 浸炭後（HRC 60前後）は、CBN による焼入れ鋼旋削か研削で仕上げる。焼入れ鋼旋削は切込み 0.1〜0.2mm、仕上げ代は浸炭のひずみに合わせる。
- 浸炭しない部分（ねじなど）は、防炭処理をするか、浸炭後に削り取る代を残す。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| 旋削（浸炭前） | コーテッド超硬 P15〜P25 | 150〜250 | 送り 0.15〜0.35 mm/rev |
| ホブ切り（浸炭前） | ハイス・超硬ホブ | 80〜200（ハイス〜超硬） | メーカーの推奨による |
| 焼入れ鋼旋削（浸炭後） | CBN | 100〜200 | 送り 0.05〜0.15 mm/rev、切込み 0.1〜0.2 mm |
| 研削（浸炭後） | CBN・アルミナ砥石 | 砥石周速 30〜60 m/s（CBN は 80〜120） | 研削焼けに注意 |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 浸炭後に歯車がゆがむ | 素材の組織のばらつき、焼入れの冷え方 | 等温焼なまし材、焼入れの置き方、研削代 |
| 研削焼け | 研削の熱、砥石の目つぶれ | ドレス、切込みを下げる、クーラントの当て方。ナイタルエッチで検査 |
| ホブの寿命がばらつく | 素材硬さのばらつき | 受入れで硬さを確かめる |

## 熱処理と仕上げ

浸炭焼入れ・焼戻しが基本（ガス浸炭・真空浸炭）。浸炭窒化や、浸炭後のショットピーニングで疲労強度を上げることもある。

## SCM415・SCM420（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にSCM415・SCM420かその仲間（鋼）を含むもの（17件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

- [CVTプーリ](https://ygms3208.github.io/parts/cvt-pulley/)肌焼鋼（SCM420H等）
- [e-Axle減速機ギヤ](https://ygms3208.github.io/parts/e-axle-reduction-gear/)肌焼鋼（SCr420H・SCM420H）
- [走行減速機（遊星歯車式）](https://ygms3208.github.io/parts/final-drive/)歯車：肌焼鋼（SCM420H など）／ハウジング：ダクタイル鋳鉄
- [大型歯車（一品生産）](https://ygms3208.github.io/parts/gear-large-one-off/)肌焼鋼・調質鋼（Ni-Cr-Mo系の鍛鋼）
- [量産歯車（はすば歯車）](https://ygms3208.github.io/parts/gear-mass-production/)肌焼鋼（SCr420H・SCM420H）
- [油圧ポンプ（斜板式ピストンポンプ）](https://ygms3208.github.io/parts/hydraulic-pump-block/)鋳鉄・鍛鋼（シリンダブロック）、浸炭鋼（ピストン）、銅合金（摺動面）
- [ディファレンシャルギヤ（ハイポイド）](https://ygms3208.github.io/parts/hypoid-gear/)肌焼鋼（SCM420H・SNCM420H）
- [舶用減速機歯車](https://ygms3208.github.io/parts/marine-reduction-gear/)肌焼鋼（Ni-Cr-Mo系の浸炭用鍛鋼）
- [中速機関カム軸](https://ygms3208.github.io/parts/medium-speed-engine-camshaft/)浸炭鋼・窒化鋼など（鍛造）
- [中速機関燃料弁（ノズル・電子制御噴射弁）](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/)浸炭鋼・工具鋼など（焼入れ）
- [モータシャフト（中空）・レゾルバ](https://ygms3208.github.io/parts/motor-shaft-resolver/)機械構造用鋼（SCM440）・肌焼鋼、電磁鋼板（レゾルバ）
- [動力分割機構（遊星歯車）](https://ygms3208.github.io/parts/power-split-device/)肌焼鋼（SCr420H・SCM420H）・焼結合金（キャリア）
- [精密ボールねじ（研削ボールねじ）](https://ygms3208.github.io/parts/precision-ball-screw/)ねじ軸：クロムモリブデン鋼・軸受鋼（SCM・SUJ2）／ナット：肌焼鋼
- [駆動歯車装置（大歯車・小歯車）](https://ygms3208.github.io/parts/railway-drive-gear/)浸炭鋼（SNCM など）の鍛造品

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [SCM435](https://ygms3208.github.io/machine-tools/guide/material-scm435/) | 調質して全体を強くする材料。表面だけ硬くするなら浸炭鋼 |
| [SUJ2](https://ygms3208.github.io/machine-tools/guide/material-suj2/) | 全体を焼入れして硬くする軸受鋼 |

## SCM415・SCM420のよくある質問

**Q. SCM415 と SCM420 はどう使い分ける？**

炭素の多い SCM420 は心部が強くなる。歯車の大きさ・荷重で選び、小物は SCM415、大きな荷重には SCM420 や SNCM 系が目安。

**Q. 浸炭した後でも削れる？**

削れるが、HRC 60 前後なので CBN 工具の焼入れ鋼旋削か研削になる。穴あけ・タップは浸炭前に済ませるのが原則。

ほかの材料との比べ方は[被削材の選び方と削りやすさ比較](https://ygms3208.github.io/machine-tools/guide/work-materials/)、工具の材種とコーティングは[切削工具の種類・材種と傷み方](https://ygms3208.github.io/machine-tools/guide/cutting-tools/)へ。

## ほかのガイド

- [被削材の選び方と削りやすさ比較：鋼・ステンレス・アルミ・チタン・樹脂 WORK MATERIALS](https://ygms3208.github.io/machine-tools/guide/work-materials/)

- [S45C：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: S45C](https://ygms3208.github.io/machine-tools/guide/material-s45c/)

- [SS400：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SS400](https://ygms3208.github.io/machine-tools/guide/material-ss400/)

- [SCM435：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SCM435](https://ygms3208.github.io/machine-tools/guide/material-scm435/)

- [SUJ2：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SUJ2](https://ygms3208.github.io/machine-tools/guide/material-suj2/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「SCM415・SCM420（浸炭鋼）：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-scm415/（更新 2026-12-03、CC BY-NC 4.0）
