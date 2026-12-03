---
title: "SUS303とは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-sus303/
description: "SUS303（快削ステンレス鋼（オーステナイト系））の特徴と削り方。主軸移動形自動旋盤で削るねじ・シャフト・継手など、大量に削る小物に使う。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# SUS303：特徴と削り方（切削条件の目安・トラブル対策）

SUS303 は SUS304 に硫黄（0.15%以上）などを加えて削りやすくした快削ステンレスで、硫化物が切りくずを分断し、構成刃先を減らす。主軸移動形自動旋盤で削るねじ・シャフト・継手など、大量に削る小物に使う。その代わり、さびにくさ・溶接性・冷間加工性は SUS304 より劣る。

**答え：**SUS303 は SUS304 に硫黄（0.15%以上）などを加えて削りやすくした快削ステンレスで、硫化物が切りくずを分断し、構成刃先を減らす。主軸移動形自動旋盤で削るねじ・シャフト・継手など、大量に削る小物に使う。その代わり、さびにくさ・溶接性・冷間加工性は SUS304 より劣る。

## SUS303とは

| 項目 | 内容 |
|---|---|
| 分類 | 快削ステンレス鋼（オーステナイト系） |
| 規格 | JIS G 4303 |
| 呼び方・別名 | 快削ステンレス |
| 削りやすさ（目安） | ●●●○○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| C | 0.15以下 |
| Mn | 2.00以下 |
| P | 0.20以下 |
| S | 0.15以上 |
| Ni | 8.00〜10.00 |
| Cr | 17.00〜19.00 |

| 性質 | 値（目安） |
|---|---|
| 引張強さ | 520 MPa 以上 |
| 硬さ | HB 187 以下 |
| 密度 | 約7.93 g/cm³ |
| 熱伝導率 | 約16 W/(m·K) |
| 溶接性 | よくない（硫黄で割れやすい） |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## SUS303の削り方のポイント

- SUS304 より切削速度を 2〜3割上げられ、切りくずも切れやすい。自動旋盤での連続加工に向く。
- 加工硬化と熱の問題は SUS304 と同じ。送りを小さくしすぎない。
- 硫化物が並ぶ向き（圧延方向）でさびが出やすい。端面に耐食性が要る部品は避ける。
- 溶接・冷間で曲げる部品には向かない。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| 旋削（自動旋盤） | コーテッド超硬 M10〜M20 | 150〜250 | 送り 0.05〜0.2 mm/rev |
| エンドミル（φ6） | 超硬 | 80〜150 | 1刃 0.02〜0.05 mm |
| ドリル（φ5） | 超硬ドリル | 40〜80 | 送り 0.05〜0.12 mm/rev |
| ねじ切り・転造 | 超硬・転造ダイス | — | 転造は SUS303 でも可 |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 端面にさびが出る | 硫化物 | 耐食性が要るなら SUS304 に |
| 小径ドリルが折れる | 切りくずの詰まり | ステップ送り・高圧クーラント |

## 熱処理と仕上げ

焼入れでは硬くならない。固溶化熱処理で使う。

## SUS303（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にSUS303かその仲間（ステンレス）を含むもの（13件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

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
| [SUS304](https://ygms3208.github.io/machine-tools/guide/material-sus304/) | 削りにくいが、さびにくく溶接もできる |
| [C3604（快削黄銅）](https://ygms3208.github.io/machine-tools/guide/material-c3604/) | もっと削りやすいが、強さと耐食性の性質が違う |

## SUS303のよくある質問

**Q. SUS303 は食品機械に使える？**

部品と用途による。耐食性が SUS304 より劣るので、洗浄・薬品にさらされる部品は SUS304・SUS316 を選ぶことが多い。規格・顧客の指定で確かめる。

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
出典：製造工程図鑑「SUS303：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-sus303/（更新 2026-12-03、CC BY-NC 4.0）
