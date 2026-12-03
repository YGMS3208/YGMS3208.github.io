---
title: "S45Cとは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-s45c/
description: "S45C（機械構造用炭素鋼）の特徴と削り方。焼ならしのままでも、焼入れ・焼戻し（調質）や高周波焼入れで強くしても使える。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# S45C：特徴と削り方（切削条件の目安・トラブル対策）

S45C は炭素を約0.45%含む機械構造用の炭素鋼で、軸・歯車・ピン・型の部品など、もっとも多く削られる鋼のひとつ。焼ならしのままでも、焼入れ・焼戻し（調質）や高周波焼入れで強くしても使える。削りやすさは鋼の中では標準で、切削条件の基準にされることが多い。

**答え：**S45C は炭素を約0.45%含む機械構造用の炭素鋼で、軸・歯車・ピン・型の部品など、もっとも多く削られる鋼のひとつ。焼ならしのままでも、焼入れ・焼戻し（調質）や高周波焼入れで強くしても使える。削りやすさは鋼の中では標準で、切削条件の基準にされることが多い。

## S45Cとは

| 項目 | 内容 |
|---|---|
| 分類 | 機械構造用炭素鋼 |
| 規格 | JIS G 4051 |
| 呼び方・別名 | 炭素量0.45%の炭素鋼（エスヨンジュウゴシー） |
| 削りやすさ（目安） | ●●●○○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| C | 0.42〜0.48 |
| Si | 0.15〜0.35 |
| Mn | 0.60〜0.90 |
| P | 0.030以下 |
| S | 0.035以下 |

| 性質 | 値（目安） |
|---|---|
| 密度 | 約7.85 g/cm³ |
| 引張強さ（焼ならし） | 570 MPa 以上 |
| 硬さ（焼ならし） | HB 167〜229 |
| 引張強さ（焼入れ・焼戻し） | 690 MPa 以上（HB 201〜269） |
| 熱伝導率 | 約45〜50 W/(m·K) |
| 縦弾性係数 | 約205 GPa |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## S45Cの削り方のポイント

- 焼ならし材（HB 200前後）は、P種（鋼用）のコーテッド超硬で素直に削れる。切りくずは連続形になりやすいので、チップブレーカの選び方と送りで切りくずを切る。
- 調質材（HB 230〜270）は硬いぶん切削速度を1〜2割落とす。高周波焼入れした部分（HRC 50〜58）は研削か、CBN の焼入れ鋼旋削で仕上げる。
- 低速では構成刃先ができて面が荒れる。旋削は 100 m/min 以上で使うと面が安定しやすい。
- 黒皮（鍛造・圧延の表面）は硬く不均一なので、1回目の切込みは黒皮の下まで入れて、刃先を黒皮でこすらない。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| 旋削（外径・荒） | コーテッド超硬 P15〜P25 | 150〜250 | 送り 0.2〜0.4 mm/rev |
| 旋削（仕上げ） | コーテッド超硬・サーメット | 200〜300 | 送り 0.05〜0.2 mm/rev |
| エンドミル（φ10・側面） | 超硬（TiAlN系） | 80〜150 | 1刃 0.03〜0.08 mm |
| ドリル（φ10） | 超硬ドリル（内部給油） | 60〜100 | 送り 0.15〜0.25 mm/rev |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 面がむしれる・光らない | 構成刃先（速度が低い）、刃先の摩耗 | 速度を上げる、すくい角の大きいチップ、摩耗したら交換 |
| 切りくずが絡む | 送りが小さくブレーカに当たらない | 送りを上げる、ブレーカを替える、高圧クーラント |
| 焼入れ後に寸法が変わる | 焼入れのひずみ・残留応力 | 仕上げ代を残して、焼入れ後に研削で仕上げる |

## 熱処理と仕上げ

焼ならし（組織をそろえる）、焼入れ・焼戻し（調質、強さと粘りの両立）、高周波焼入れ（表面だけ HRC 50〜58、軸受部や歯面）がよく使われる。浸炭には向かない（炭素がもともと多い）。

## S45C（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にS45Cかその仲間（鋼）を含むもの（17件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

- [コネクティングロッド](https://ygms3208.github.io/parts/connecting-rod/)炭素鋼・非調質鋼（C70S6等）／焼結鍛造
- [クランクシャフト](https://ygms3208.github.io/parts/crankshaft/)炭素鋼（S45C・S50C）・非調質鋼／ダクタイル鋳鉄（FCD700）
- [データセンター用主燃料タンク・移送ポンプユニット](https://ygms3208.github.io/parts/data-center-main-fuel-tank/)鋼板（SS400）・ガラス繊維強化プラスチック（二重殻の外殻）・配管用炭素鋼鋼管・ポンプ
- [ドライブシャフト（等速ジョイント）](https://ygms3208.github.io/parts/driveshaft-cv-joint/)機械構造用鋼（S53C等）・軸受鋼（ボール）
- [同期発電機 回転子軸](https://ygms3208.github.io/parts/generator-rotor-shaft/)機械構造用炭素鋼（S45C相当）・低合金鋼（SCM440相当など）の鍛鋼品
- [発電機セット排気系（サイレンサ・伸縮継手）](https://ygms3208.github.io/parts/genset-exhaust-silencer/)炭素鋼板（SS400）・ステンレス鋼（SUS304・SUS321）・ロックウール
- [ハブベアリング（第3世代）](https://ygms3208.github.io/parts/hub-bearing/)機械構造用炭素鋼（S55C等）・軸受鋼（SUJ2）
- [油圧シリンダ](https://ygms3208.github.io/parts/hydraulic-cylinder/)チューブ：機械構造用炭素鋼管（STKM）／ロッド：炭素鋼（S45C）＋硬質クロムめっき
- [低速機関シリンダカバー](https://ygms3208.github.io/parts/low-speed-engine-cylinder-cover/)鍛鋼（炭素鋼・低合金鋼）
- [舶用クランク軸（組立式）](https://ygms3208.github.io/parts/marine-crankshaft-semi-built/)スロー：鍛鋼または鋳鋼（炭素鋼・低合金鋼）／主軸（ジャーナル）：鍛鋼
- [高精度治具（加工・検査治具）](https://ygms3208.github.io/parts/precision-jig/)工具鋼（SKD11・SKS3）・機械構造用鋼（S50C）・焼入れ鋼の基準ピン
- [プロペラ軸・中間軸](https://ygms3208.github.io/parts/propeller-shaft-intermediate-shaft/)炭素鋼・低合金鋼（鍛鋼）
- [鉄道車軸・輪軸](https://ygms3208.github.io/parts/railway-axle/)車軸用炭素鋼
- [鉄道車輪（一体圧延車輪）](https://ygms3208.github.io/parts/railway-wheel/)車輪用炭素鋼

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [SCM435](https://ygms3208.github.io/machine-tools/guide/material-scm435/) | Cr・Mo が入り、焼きが深くまで入る。同じ太さでより強くできる |
| [SS400](https://ygms3208.github.io/machine-tools/guide/material-ss400/) | 成分より強さで決まる一般構造用。焼入れで強くする用途には使わない |

## S45Cのよくある質問

**Q. S45C と S50C はどう違う？**

炭素量の違いで、S50C（0.47〜0.53%）のほうが少し硬く強い。削り方はほぼ同じで、硬いぶん工具寿命が少し短くなる（目安）。

**Q. S45C は焼入れできる？**

できる。水焼入れか油焼入れで、表面硬さは HRC 50 台が目安。太い材料は中心まで焼きが入りにくい（質量効果）ので、太物で強さが要るなら SCM435 などを選ぶ。

**Q. 黒皮付きの丸棒はどう削る？**

1回目の切込みを黒皮より深くとり、刃先が黒皮だけをこする条件を避ける。黒皮用のじん性の高い材種を使う。

ほかの材料との比べ方は[被削材の選び方と削りやすさ比較](https://ygms3208.github.io/machine-tools/guide/work-materials/)、工具の材種とコーティングは[切削工具の種類・材種と傷み方](https://ygms3208.github.io/machine-tools/guide/cutting-tools/)へ。

## ほかのガイド

- [被削材の選び方と削りやすさ比較：鋼・ステンレス・アルミ・チタン・樹脂 WORK MATERIALS](https://ygms3208.github.io/machine-tools/guide/work-materials/)

- [SS400：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SS400](https://ygms3208.github.io/machine-tools/guide/material-ss400/)

- [SCM435：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SCM435](https://ygms3208.github.io/machine-tools/guide/material-scm435/)

- [SCM415・SCM420（浸炭鋼）：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SCM415](https://ygms3208.github.io/machine-tools/guide/material-scm415/)

- [SUJ2：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SUJ2](https://ygms3208.github.io/machine-tools/guide/material-suj2/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「S45C：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-s45c/（更新 2026-12-03、CC BY-NC 4.0）
