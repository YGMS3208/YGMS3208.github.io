---
title: "A5052とは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-a5052/
description: "A5052（Al-Mg 系アルミニウム合金（非熱処理形））の特徴と削り方。板材としてもっとも多く使われ、カバー・パネル・ブラケット・装置の部品に使う。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# A5052：特徴と削り方（切削条件の目安・トラブル対策）

A5052 は Mg 約2.5%を含むアルミ合金で、強さが中くらい、さびにくく、溶接・曲げがしやすい。板材としてもっとも多く使われ、カバー・パネル・ブラケット・装置の部品に使う。熱処理では強くならず、圧延の加工硬化（H32・H34 など）で強さを決める。やわらかく粘るので、切りくずの溶着とバリに気を付ける。

**答え：**A5052 は Mg 約2.5%を含むアルミ合金で、強さが中くらい、さびにくく、溶接・曲げがしやすい。板材としてもっとも多く使われ、カバー・パネル・ブラケット・装置の部品に使う。熱処理では強くならず、圧延の加工硬化（H32・H34 など）で強さを決める。やわらかく粘るので、切りくずの溶着とバリに気を付ける。

## A5052とは

| 項目 | 内容 |
|---|---|
| 分類 | Al-Mg 系アルミニウム合金（非熱処理形） |
| 規格 | JIS H 4000（板） |
| 呼び方・別名 | 5052 |
| 削りやすさ（目安） | ●●●●○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| Mg | 2.2〜2.8 |
| Cr | 0.15〜0.35 |
| Al | 残り |

| 性質 | 値（目安） |
|---|---|
| 引張強さ（H34） | 約235〜285 MPa |
| 密度 | 約2.68 g/cm³ |
| 熱伝導率 | 約137 W/(m·K) |
| 線膨張係数 | 約24×10⁻⁶ /K |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## A5052の削り方のポイント

- アルミは高い切削速度で削れる（主軸の回転数で決まることが多い）。すくい角の大きい鋭い刃先、2〜3枚刃のアルミ用エンドミル、DLC コーティングを使う。
- A5052 はやわらかく、6061 より溶着とバリが出やすい。刃先をきれいに保ち、クーラント（エマルション）で溶着を防ぐ。
- 薄板は削ると反る。クランプを強くしすぎない、真空チャック、両面を交互に削る。
- 線膨張が鋼の約2倍。精密な寸法は温度をそろえて測る。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| エンドミル（φ10） | 超硬（アルミ用・DLC） | 300〜800（主軸による） | 1刃 0.05〜0.12 mm |
| 旋削 | 超硬（アルミ用・ノンコート/DLC） | 300〜1000 | 送り 0.1〜0.3 mm/rev |
| ドリル（φ10） | 超硬ドリル（アルミ用） | 100〜250 | 送り 0.15〜0.3 mm/rev |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 刃先に溶着して面が荒れる | 粘り、刃先の鈍り | 鋭い刃先、DLC、クーラント、速度を上げる |
| バリが大きい | やわらかさ | 鋭い刃先、抜け際の工夫、バリ取り工程 |
| 板が反る | 残留応力・クランプ | 両面交互、クランプ力を下げる |

## 熱処理と仕上げ

熱処理では強くならない（非熱処理形）。焼なまし（O材）でやわらかくして曲げやすくすることはある。

## A5052（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にA5052かその仲間（アルミ）を含むもの（39件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

- [ABS・ESC油圧ユニット](https://ygms3208.github.io/parts/abs-esc-hydraulic-unit/)アルミ押出材（6061）
- [アルミ外板（フード・ドア）](https://ygms3208.github.io/parts/aluminum-closure-panels/)6000系アルミ合金板（6016・6022等）
- [アルミホイール](https://ygms3208.github.io/parts/aluminum-wheel/)アルミ合金（AC4CH）
- [軸箱（軸受箱）](https://ygms3208.github.io/parts/axle-box/)鋳鋼・ダクタイル鋳鉄・アルミ合金鋳物
- [バッテリケース（電池パック筐体）](https://ygms3208.github.io/parts/battery-case/)アルミ押出形材（6000系）・アルミダイカスト・超ハイテン鋼板
- [電池モジュール・パック](https://ygms3208.github.io/parts/battery-pack/)セル・アルミ押出材またはダイカスト・鋼板
- [ブレーキキャリパ](https://ygms3208.github.io/parts/brake-caliper/)ダクタイル鋳鉄（FCD450〜500）／アルミ合金
- [可変ピッチプロペラ（ハブ・翼・油圧機構）](https://ygms3208.github.io/parts/controllable-pitch-propeller/)ハブ：鋳鋼・ステンレス鋳鋼・銅合金／翼：ニッケルアルミ青銅・ステンレス鋳鋼／内部機構：鍛鋼
- [シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)アルミ合金（ADC12・AC2B等）／ねずみ鋳鉄（FC250）
- [シリンダーヘッド](https://ygms3208.github.io/parts/cylinder-head/)アルミ合金（AC4B・AC2B等）
- [モータ・e-Axleハウジング](https://ygms3208.github.io/parts/e-axle-housing/)アルミ合金（ADC12）
- [ECU（電子制御ユニット）](https://ygms3208.github.io/parts/ecu/)ガラスエポキシ基板・電子部品・はんだ・アルミ筐体
- [電動コンプレッサ（スクロール）](https://ygms3208.github.io/parts/electric-compressor/)アルミ合金（スクロール・ハウジング）
- [電動パワーステアリング（ラック＆ピニオン）](https://ygms3208.github.io/parts/electric-power-steering/)機械構造用鋼（ラック・ピニオン）・アルミ（ハウジング）

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [A6061](https://ygms3208.github.io/machine-tools/guide/material-a6061/) | 熱処理で強くなり、削りやすい。ブロックからの削り出しに多い |
| [A7075](https://ygms3208.github.io/machine-tools/guide/material-a7075/) | もっと強い。航空機・治具 |

## A5052のよくある質問

**Q. A5052 と A6061、削り出しにはどちら？**

ブロックから削り出すなら、切りくずが切れやすく強い A6061-T6 が多い。板金・溶接・さびにくさなら A5052。

**Q. アルマイトはできる？**

できる。A5052 は色むらが少なく、アルマイトの仕上がりがよいほうとされる（目安）。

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
出典：製造工程図鑑「A5052：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-a5052/（更新 2026-12-03、CC BY-NC 4.0）
