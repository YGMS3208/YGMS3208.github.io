---
title: "Ti-6Al-4Vとは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-ti64/
description: "Ti-6Al-4V（α+β形チタン合金）の特徴と削り方。航空機エンジンのファン・圧縮機、機体の構造、人工関節・骨ねじ・歯科インプラントに使う。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# Ti-6Al-4V（64チタン）：特徴と削り方（切削条件の目安・トラブル対策）

Ti-6Al-4V はアルミニウム6%・バナジウム4%を含むチタン合金で、鋼に近い強さ（約900 MPa 以上）を、鋼の約6割の重さで持ち、さびにくく体にもなじむ。航空機エンジンのファン・圧縮機、機体の構造、人工関節・骨ねじ・歯科インプラントに使う。熱が逃げず、刃先に熱が集まるため、低い切削速度と高圧クーラントで削る代表的な難削材。

**答え：**Ti-6Al-4V はアルミニウム6%・バナジウム4%を含むチタン合金で、鋼に近い強さ（約900 MPa 以上）を、鋼の約6割の重さで持ち、さびにくく体にもなじむ。航空機エンジンのファン・圧縮機、機体の構造、人工関節・骨ねじ・歯科インプラントに使う。熱が逃げず、刃先に熱が集まるため、低い切削速度と高圧クーラントで削る代表的な難削材。

## Ti-6Al-4Vとは

| 項目 | 内容 |
|---|---|
| 分類 | α+β形チタン合金 |
| 規格 | JIS H 4650（棒）など・ASTM B348 Grade 5 |
| 呼び方・別名 | 64チタン・チタン合金 |
| 削りやすさ（目安） | ●○○○○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| Al | 5.5〜6.75 |
| V | 3.5〜4.5 |
| Fe | 0.30以下 |
| O | 0.20以下 |
| Ti | 残り |

| 性質 | 値（目安） |
|---|---|
| 引張強さ | 895 MPa 以上 |
| 0.2%耐力 | 825 MPa 以上 |
| 密度 | 約4.43 g/cm³ |
| 熱伝導率 | 約7 W/(m·K)（鋼の約1/7） |
| 縦弾性係数 | 約114 GPa（鋼の約半分） |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## Ti-6Al-4Vの削り方のポイント

- 熱が逃げない：熱伝導率は鋼の約1/7。熱の大半が刃先に入るので、切削速度は鋼の 1/3〜1/4（40〜80 m/min が目安）。
- 高圧クーラント（7 MPa 以上が目安）を刃先に当て、切りくずと熱を飛ばす。
- ヤング率が鋼の約半分で、薄い所はたわむ。びびりやすいので、工具の突出しを短く、壁を支える順番で削る。
- 切りくずが燃えることがある（特に細かい切りくずと研削の粉）。乾式の研削・切りくずのため込みに注意する。
- 刃先は鋭く、送りを止めない（こすると加工硬化と熱で一気に摩耗する）。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| 旋削 | 超硬（ノンコート・PVD） | 40〜80 | 送り 0.1〜0.25 mm/rev |
| エンドミル（φ10） | 超硬（チタン用） | 30〜70 | 1刃 0.03〜0.08 mm（トロコイドは高送り） |
| ドリル（φ10） | 超硬ドリル（内部給油） | 20〜40 | 送り 0.08〜0.15 mm/rev |
| タップ | チタン用タップ | 3〜8 | 同期タップ、油性・高濃度 |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 刃先が急に欠ける・溶ける | 熱の集中、こすり | 速度を下げる、高圧クーラント、送りを止めない |
| びびる | 低いヤング率・薄肉 | 突出しを短く、削る順番、可変ピッチ工具 |
| 切りくずが絡む・燃える | 長い切りくず | ブレーカ、高圧クーラント、こまめに除去 |

## 熱処理と仕上げ

焼なまし（ミルアニール）で使うことが多い。溶体化・時効で強くすることもある。表面に酸化層（アルファケース）ができると疲労強度が落ちるので、真空で熱処理し、できたら取り除く。

## Ti-6Al-4V（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にTi-6Al-4Vかその仲間（チタン）を含むもの（10件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

- [ブリスク（一体翼車）](https://ygms3208.github.io/parts/blisk/)チタン合金（Ti-6Al-4V など）・ニッケル基合金
- [骨接合スクリュー](https://ygms3208.github.io/parts/bone-screw/)チタン合金（Ti-6Al-4V ELI）・ステンレス鋼（SUS316L）
- [歯科インプラント](https://ygms3208.github.io/parts/dental-implant/)純チタン（JIS 4種）・チタン合金
- [ガスタービン 圧縮機翼（動翼・静翼）](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/)12Cr系ステンレス鋼・析出硬化系ステンレス鋼（17-4PH相当）／チタン合金（Ti-6Al-4V）
- [人工股関節ステム](https://ygms3208.github.io/parts/hip-stem/)チタン合金（Ti-6Al-4V など）・コバルトクロム合金
- [ランディングギア（主脚）](https://ygms3208.github.io/parts/landing-gear/)超高強度鋼（300M・4340M など）・チタン合金
- [舶用SCR脱硝装置（反応器・触媒）](https://ygms3208.github.io/parts/marine-scr-denox-system/)反応器：鋼板（耐熱鋼・ステンレス鋼）／触媒：酸化チタン・バナジウム系のハニカムなど
- [舶用過給機コンプレッサ羽根車](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/)耐熱アルミ合金（鍛造）・チタン合金
- [椎弓根スクリュー（脊椎固定）](https://ygms3208.github.io/parts/pedicle-screw/)チタン合金（Ti-6Al-4V）
- [チタンファスナ（航空機用ボルト）](https://ygms3208.github.io/parts/titanium-fastener/)チタン合金（Ti-6Al-4V）

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [インコネル718](https://ygms3208.github.io/machine-tools/guide/material-inconel718/) | もっと熱に強く、もっと削りにくいニッケル合金 |
| [A7075](https://ygms3208.github.io/machine-tools/guide/material-a7075/) | 軽くて削りやすいが、強さと熱に弱い |

## Ti-6Al-4Vのよくある質問

**Q. 純チタンと64チタンの違いは？**

純チタン（JIS 1〜4種）は強さが低い（270〜550 MPa 前後）が、粘りと耐食性がよく、板・配管に使う。64チタンは強さが要る部品に。削りにくさは 64 のほうが上（目安）。

**Q. チタンの切りくずは危ない？**

細かい切りくずや研削粉は燃えやすい。火気・乾式研削を避け、切りくずはためずに処理し、消火には金属火災用の消火剤を用意する。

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
出典：製造工程図鑑「Ti-6Al-4V（64チタン）：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-ti64/（更新 2026-12-03、CC BY-NC 4.0）
