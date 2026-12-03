---
title: "SUS304とは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-sus304/
description: "SUS304（オーステナイト系ステンレス鋼）の特徴と削り方。粘りが強く、削った所が硬くなる（加工硬化）うえに熱が逃げにくいので、炭素鋼より削りにくい。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# SUS304：特徴と削り方（切削条件の目安・トラブル対策）

SUS304 は Cr 18%・Ni 8% を含むオーステナイト系ステンレス鋼（18-8ステンレス）で、さびにくく、溶接しやすく、もっとも多く使われるステンレス。粘りが強く、削った所が硬くなる（加工硬化）うえに熱が逃げにくいので、炭素鋼より削りにくい。送りを小さくしすぎず、鋭い刃先で一気に削るのがこつ。

**答え：**SUS304 は Cr 18%・Ni 8% を含むオーステナイト系ステンレス鋼（18-8ステンレス）で、さびにくく、溶接しやすく、もっとも多く使われるステンレス。粘りが強く、削った所が硬くなる（加工硬化）うえに熱が逃げにくいので、炭素鋼より削りにくい。送りを小さくしすぎず、鋭い刃先で一気に削るのがこつ。

## SUS304とは

| 項目 | 内容 |
|---|---|
| 分類 | オーステナイト系ステンレス鋼 |
| 規格 | JIS G 4303（棒）・G 4304/4305（板） |
| 呼び方・別名 | 18-8ステンレス |
| 削りやすさ（目安） | ●●○○○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| C | 0.08以下 |
| Si | 1.00以下 |
| Mn | 2.00以下 |
| Ni | 8.00〜10.50 |
| Cr | 18.00〜20.00 |

| 性質 | 値（目安） |
|---|---|
| 引張強さ | 520 MPa 以上 |
| 0.2%耐力 | 205 MPa 以上 |
| 硬さ | HB 187 以下 |
| 密度 | 約7.93 g/cm³ |
| 熱伝導率 | 約16 W/(m·K)（炭素鋼の約1/3） |
| 線膨張係数 | 約17×10⁻⁶ /K |
| 磁性 | なし（冷間加工で少し付く） |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## SUS304の削り方のポイント

- 加工硬化：刃が通った面が硬くなる。送りや切込みが小さすぎると、硬くなった層を刃先がこすって摩耗が進む。送り 0.1 mm/rev 以上、切込みは硬化層より深く。
- 熱が逃げない：熱伝導率が炭素鋼の約1/3で、熱が刃先に集まる。切削速度を炭素鋼の 6〜7割にし、クーラントを刃先にしっかり当てる。
- 粘る：構成刃先と切りくずの溶着が起きやすい。すくい角の大きい M 種（ステンレス用）の材種とブレーカを使う。
- 寸法：線膨張が大きく（炭素鋼の約1.5倍）、加工直後の熱い状態で測ると寸法がずれる。冷えてから測る。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| 旋削 | コーテッド超硬 M15〜M25 | 120〜200 | 送り 0.1〜0.3 mm/rev |
| エンドミル（φ10） | 超硬（ステンレス用） | 60〜120 | 1刃 0.03〜0.06 mm |
| ドリル（φ10） | 超硬ドリル（内部給油） | 40〜70 | 送り 0.08〜0.15 mm/rev |
| タップ（M10） | ステンレス用タップ | 5〜10 | 同期タップ、油性・高濃度クーラント |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 刃先がすぐ欠ける・溶着する | 加工硬化した面のこすり、構成刃先 | 送りを上げる、M種の鋭い刃先、クーラントを刃先に |
| ドリルが焼き付く・折れる | 熱と切りくずの詰まり | 内部給油ドリル、ステップ送り、速度を下げる |
| バリが大きい | 粘り | 鋭い刃先、抜け際の送りを落とす |
| 寸法が測るたびに違う | 熱膨張 | 冷えてから測る、仕上げの切込みを一定に |

## 熱処理と仕上げ

焼入れでは硬くならない（オーステナイト系）。固溶化熱処理（1,010〜1,150℃から急冷）でやわらかく、耐食性のよい状態にする。溶接した後に耐食性が落ちる（鋭敏化）のを避けたいときは、炭素の少ない SUS304L を使う。

## SUS304（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にSUS304かその仲間（ステンレス）を含むもの（13件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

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
| [SUS303](https://ygms3208.github.io/machine-tools/guide/material-sus303/) | 硫黄を入れた快削ステンレス。削りやすいが、さびにくさと溶接性は劣る |
| [SUS316・316L](https://ygms3208.github.io/machine-tools/guide/material-sus316/) | Mo 入りで塩分・薬品に強い。削りにくさは同程度〜少し悪い |
| [SUS440C](https://ygms3208.github.io/machine-tools/guide/material-sus440c/) | 焼入れで硬くなるマルテンサイト系 |

## SUS304のよくある質問

**Q. SUS304 は磁石につく？**

基本的にはつかない。冷間加工（曲げ・絞り・削り）でマルテンサイトができると、少し磁性が出る。

**Q. SUS304 と SUS303、どちらを削る部品に使う？**

さびにくさ・溶接が要るなら SUS304、旋盤で大量に削る小物で耐食性の要求が強くなければ SUS303。図面の指示が優先。

**Q. 切削油は何がよい？**

高圧の水溶性クーラントでも削れるが、タップやリーマなど低速の加工は、油性か高濃度の水溶性のほうが溶着が少ない（目安）。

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
出典：製造工程図鑑「SUS304：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-sus304/（更新 2026-12-03、CC BY-NC 4.0）
