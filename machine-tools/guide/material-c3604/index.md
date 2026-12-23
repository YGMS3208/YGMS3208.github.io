---
title: "C3604とは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-c3604/
description: "C3604（快削黄銅（真ちゅう））の特徴と削り方。切りくずが細かく切れ、工具の摩耗も少ないので、自動旋盤で継手・バルブ部品・ねじ・電子部品のピンを大量に削る。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-05
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# C3604（快削黄銅）：特徴と削り方（切削条件の目安・トラブル対策）

**答え：**C3604 は銅約60%・亜鉛約37%に鉛を加えた快削黄銅で、金属の中でもっとも削りやすい材料のひとつ。切りくずが細かく切れ、工具の摩耗も少ないので、自動旋盤で継手・バルブ部品・ねじ・電子部品のピンを大量に削る。鉛の規制（RoHS など）に合わせて、鉛を減らした材料に替える動きがある。

## C3604とは

| 項目 | 内容 |
|---|---|
| 分類 | 快削黄銅（真ちゅう） |
| 規格 | JIS H 3250 |
| 呼び方・別名 | 真ちゅう・BsBM |
| 削りやすさ（目安） | ●●●●● （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| Cu | 57.0〜61.0 |
| Pb | 1.8〜3.7 |
| Fe | 0.50以下 |
| Zn | 残り |

| 性質 | 値（目安） |
|---|---|
| 密度 | 約8.5 g/cm³ |
| 熱伝導率 | 約120 W/(m·K) |
| 引張強さ（目安） | 約340〜450 MPa（質別による） |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## C3604の削り方のポイント

- すくい角 0°前後の刃先が合う（すくい角が大きいと、工具が材料に食い込む）。ドリルは黄銅用（すくい角を落としたもの）を使う。
- 切削速度は工具より機械の回転数で決まることが多い。切りくずは粉状で、チップの巻き付きはほとんどない。
- 鉛レス（ビスマス系など）の黄銅は、C3604 より削りにくく、切りくずが伸びやすい。条件を見直す。
- やわらかく、チャックの爪痕・打痕がつきやすい。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| 旋削（自動旋盤） | 超硬（ノンコート）・ハイス | 150〜400 | 送り 0.05〜0.2 mm/rev |
| ドリル（φ5） | 黄銅用ドリル | 60〜150 | 送り 0.05〜0.15 mm/rev |
| ねじ・ローレット | 超硬・転造 | — | — |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| ドリルが食い込む・折れる | すくい角が大きい | 黄銅用のドリル（すくい角0°前後） |
| 打痕・爪痕 | やわらかさ | 生爪・コレット、搬送の当たり |

## 熱処理と仕上げ

熱処理で強くはしない。応力除去の焼なまし（割れ防止）をすることがある。

## C3604（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にC3604かその仲間（銅合金）を含むもの（7件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

- [コネクタ（端子・ハウジング）](https://ygms3208.github.io/parts/connector/)銅合金（黄銅・りん青銅）・PBT・PA
- [可変ピッチプロペラ（ハブ・翼・油圧機構）](https://ygms3208.github.io/parts/controllable-pitch-propeller/)ハブ：鋳鋼・ステンレス鋳鋼・銅合金／翼：ニッケルアルミ青銅・ステンレス鋳鋼／内部機構：鍛鋼
- [固定ピッチプロペラ](https://ygms3208.github.io/parts/fixed-pitch-propeller/)ニッケルアルミ青銅（Cu-Al-Ni-Fe系）・マンガンアルミ青銅
- [同期発電機 突極形回転子](https://ygms3208.github.io/parts/generator-salient-pole-rotor/)電磁鋼板または薄鋼板（磁極）・平角銅線（界磁巻線）・銅または銅合金（ダンパバー）・機械構造用鋼（軸）
- [発電機セット用大型ラジエータ](https://ygms3208.github.io/parts/genset-radiator/)コア：銅・黄銅（はんだ付け）、アルミ合金（ろう付け）、または銅管とプレートフィン（機械拡管）／タンク・枠：鋼板
- [油圧ポンプ（斜板式ピストンポンプ）](https://ygms3208.github.io/parts/hydraulic-pump-block/)鋳鉄・鍛鋼（シリンダブロック）、浸炭鋼（ピストン）、銅合金（摺動面）
- [ワイヤハーネス](https://ygms3208.github.io/parts/wire-harness/)銅（アルミ）電線・圧着端子（黄銅・Cu合金）・樹脂コネクタ

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [SUS303](https://ygms3208.github.io/machine-tools/guide/material-sus303/) | 削りやすいステンレス。強くさびにくいが、黄銅よりずっと削りにくい |

## C3604のよくある質問

**Q. 鉛入りの黄銅は使えなくなる？**

用途と規制による。電気電子機器（RoHS）は除外項目の期限、飲み水に触れる部品は水道の基準があるので、最新の規制と顧客の指定で確かめる。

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
出典：製造工程図鑑「C3604（快削黄銅）：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-c3604/（更新 2026-12-05、CC BY-NC 4.0）
