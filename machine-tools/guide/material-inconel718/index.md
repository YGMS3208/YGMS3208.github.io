---
title: "インコネル718とは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-inconel718/
description: "インコネル718（析出強化形のニッケル基耐熱合金）の特徴と削り方。ジェットエンジンのディスク・ケース・シャフト、ガスタービン、ロケットの部品に使う。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# インコネル718（Ni基耐熱合金）：特徴と削り方（切削条件の目安・トラブル対策）

インコネル718 はニッケル約52%・クロム約19%に、ニオブ・モリブデンなどを加えたニッケル基の耐熱合金で、650℃前後まで強さを保つ。ジェットエンジンのディスク・ケース・シャフト、ガスタービン、ロケットの部品に使う。高温でも強いことがそのまま削りにくさになり、切削速度は鋼の 1/5 前後。もっとも削りにくい材料のひとつ。

**答え：**インコネル718 はニッケル約52%・クロム約19%に、ニオブ・モリブデンなどを加えたニッケル基の耐熱合金で、650℃前後まで強さを保つ。ジェットエンジンのディスク・ケース・シャフト、ガスタービン、ロケットの部品に使う。高温でも強いことがそのまま削りにくさになり、切削速度は鋼の 1/5 前後。もっとも削りにくい材料のひとつ。

## インコネル718とは

| 項目 | 内容 |
|---|---|
| 分類 | 析出強化形のニッケル基耐熱合金 |
| 規格 | （材料メーカーの規格・AMS 5662/5663 など） |
| 呼び方・別名 | Inconel 718・Alloy 718 |
| 削りやすさ（目安） | ●○○○○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| Ni | 50.0〜55.0 |
| Cr | 17.0〜21.0 |
| Nb（＋Ta） | 4.75〜5.50 |
| Mo | 2.80〜3.30 |
| Ti | 0.65〜1.15 |
| Fe | 残り |

| 性質 | 値（目安） |
|---|---|
| 引張強さ（時効後） | 1,275 MPa 以上（規格の最小値の例） |
| 密度 | 約8.19 g/cm³ |
| 熱伝導率 | 約11 W/(m·K) |
| 使用温度 | 約650℃まで |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## インコネル718の削り方のポイント

- 高温でも強いので、刃先の温度が上がっても材料がやわらかくならない。切削速度は超硬で 20〜50 m/min（目安）。
- 加工硬化が強い。刃先でこすらず、切込みは前の加工で硬くなった層より深くとる。
- 荒加工はセラミック（SiAlON・ウィスカ強化）で 150〜300 m/min の高速、仕上げは超硬で低速、という使い分けがある。
- 刃先の境界摩耗（切込みの境目のノッチ）が出やすい。切込みを少しずつ変える、丸駒チップで負荷を分散する。
- 仕上げ面に残る応力・変質層が部品の寿命に関わる。航空機部品は工具の摩耗の上限を決めて管理する。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| 旋削（仕上げ） | 超硬（PVD） | 20〜50 | 送り 0.1〜0.2 mm/rev |
| 旋削（荒・高速） | セラミック（SiAlON 等） | 150〜300 | 送り 0.1〜0.25 mm/rev、丸駒 |
| エンドミル（φ10） | 超硬（耐熱合金用） | 15〜40 | 1刃 0.02〜0.05 mm |
| ドリル（φ10） | 超硬ドリル（内部給油） | 10〜20 | 送り 0.05〜0.1 mm/rev |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 境界摩耗（ノッチ） | 加工硬化層・切込みの境目 | 切込みを変える、丸駒、材種を替える |
| 工具寿命が短い | 熱と強さ | 速度を下げる、高圧クーラント、セラミックで荒 |
| 仕上げ面の変質 | 熱・摩耗した刃先 | 工具摩耗の上限を管理、仕上げは新しい刃で |

## 熱処理と仕上げ

溶体化（約980℃）→ 時効（約720℃＋約620℃の2段）で強くする。荒加工は溶体化の状態、仕上げは時効後に行うことが多い。

## インコネル718（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にインコネル718かその仲間（ニッケル合金）を含むもの（12件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

- [ブリスク（一体翼車）](https://ygms3208.github.io/parts/blisk/)チタン合金（Ti-6Al-4V など）・ニッケル基合金
- [エンジンケース（燃焼器・タービンケース）](https://ygms3208.github.io/parts/engine-case/)ニッケル基耐熱合金（Inconel 718 など）
- [エンジンシャフト（低圧タービン軸）](https://ygms3208.github.io/parts/engine-shaft/)超高強度鋼・ニッケル基合金（Inconel 718 など）
- [吸排気バルブ](https://ygms3208.github.io/parts/engine-valve/)耐熱鋼（SUH35・SUH11）・Ni基合金（NCF751）
- [ガスエンジン 副室・ガス供給弁](https://ygms3208.github.io/parts/gas-engine-prechamber-gas-valve/)耐熱鋼・Ni基耐熱合金（副室）、ステンレス鋼・焼入れ鋼（ガス供給弁）、電磁コイル
- [ガスタービン 燃焼器（ライナ・尾筒）](https://ygms3208.github.io/parts/gas-turbine-combustor/)固溶強化形のNi基・Co基耐熱合金板・遮熱コーティング（ジルコニア系）
- [ガスタービン タービンディスク](https://ygms3208.github.io/parts/gas-turbine-disk/)Ni基超合金（718合金相当など）／耐熱低合金鋼（CrMoV・NiCrMoV系）
- [ガスタービン タービン動翼（一方向凝固・単結晶）](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/)Ni基超合金（一方向凝固・単結晶用の鋳造合金）・セラミック中子・MCrAlY皮膜・ジルコニア系遮熱コーティング
- [低速機関排気弁（油圧駆動）](https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/)弁棒（スピンドル）：Ni基耐熱合金・耐熱鋼／弁座（ボトムピース）：鋼＋硬化肉盛り／弁箱：鋳鉄・鋳鋼
- [舶用過給機（ケーシング・組立・試験）](https://ygms3208.github.io/parts/marine-turbocharger-assembly-test/)ケーシング：ダクタイル鋳鉄・耐熱鋳鋼・アルミ合金鋳物／ノズルリング：Ni基合金
- [舶用過給機タービン翼車・ロータ](https://ygms3208.github.io/parts/marine-turbocharger-turbine-rotor/)Ni基超合金（精密鋳造）・耐熱鋼（軸）
- [ターボチャージャー](https://ygms3208.github.io/parts/turbocharger/)タービン：Ni基超合金（713C相当の鋳造合金）／コンプレッサ：アルミ合金／ハウジング：耐熱鋳鋼・高Si-Mo鋳鉄

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [Ti-6Al-4V](https://ygms3208.github.io/machine-tools/guide/material-ti64/) | 軽く、インコネルよりは削りやすい（それでも難削材） |
| [SUS316](https://ygms3208.github.io/machine-tools/guide/material-sus316/) | 削りにくさの性質（粘り・加工硬化）が似ているが、程度はずっと軽い |

## インコネル718のよくある質問

**Q. インコネルを削るときにまず確かめることは？**

材料の状態（溶体化か時効後か）、工具メーカーの推奨条件、高圧クーラントの有無、機械の剛性。条件は試し加工で詰める。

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
出典：製造工程図鑑「インコネル718（Ni基耐熱合金）：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-inconel718/（更新 2026-12-03、CC BY-NC 4.0）
