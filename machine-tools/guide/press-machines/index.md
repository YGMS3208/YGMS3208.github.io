---
title: "プレス機械の種類と選び方｜機械式・サーボ・油圧の違い、加圧能力・ダイハイト・SPM、順送型とトランスファ型｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/press-machines/
description: "プレス機械の種類（機械式・サーボ・油圧）と選び方。加圧能力と能力発生位置、ストローク・ダイハイト・ボルスタ・SPM、順送型・トランスファ型・タンデムラインの違い、金型の構成、安全（安全装置・特定自主検査・作業主任者）。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# プレス機械と金型：機械式・サーボ・油圧の違い、能力・ダイハイト・SPM、順送とトランスファ

プレス機械は、駆動の方式で機械式（クランク・リンク）・サーボ・油圧に分かれる。選ぶときは、加圧能力（トン数）と、それが出る位置（能力発生位置）、ストローク、ダイハイト、ボルスタの大きさ、SPM を部品と金型から決める。量産の小物は順送型、大物はトランスファ型やタンデムライン。

**答え：**プレスを選ぶときは、**必要な加圧力（計算値に2〜3割の余裕、目安）が、その力が必要なストロークの位置で出るか**を確かめる。機械式のプレスは下死点の近くでしか定格の力が出ない。あわせて、**ダイハイト・ボルスタの大きさ・ストローク・SPM**が金型と生産量に合うかを見る。

## 駆動方式の違い

| 方式 | しくみ | 長所 | 向いている加工 |
|---|---|---|---|
| 機械式（クランク・リンク） | フライホイールの回転をクランクでスライドの上下に変える | 速い（高い SPM）、安い | 打抜き・浅い曲げ・順送 |
| サーボプレス | サーボモータでスライドを直接動かす | ストロークの途中で速さと位置を自由に変えられる、静か | 絞り・高張力鋼・精密な成形 |
| 油圧プレス | 油圧シリンダで押す | ストロークのどこでも定格の力、大きな力 | 深絞り・鍛造・成形・試作 |

## 仕様の読み方

| 仕様 | 意味 | 確かめること |
|---|---|---|
| 加圧能力（kN・tf） | 出せる最大の力 | 必要な力＋余裕。偏った荷重（偏心）の許容 |
| 能力発生位置 | 定格の力が出る、下死点からの高さ | 絞りなど、下死点より上で力が要る加工 |
| ストローク長さ | スライドの上下の距離 | 部品の高さと、取り出しに要る開き |
| ダイハイト | 下死点でのスライドからボルスタまでの高さ | 金型の閉じた高さが調整範囲に入るか |
| ボルスタの大きさ | 金型を載せる台の広さ | 金型の大きさ、ダイクッションの位置 |
| SPM | 1分あたりの上下の回数 | 生産量（1日の必要数÷稼働時間） |

## 金型の方式

| 方式 | やり方 | 向いている部品 |
|---|---|---|
| 単発型 | 1つの型で1つの工程 | 大物・少量 |
| 順送型 | コイル材を送りながら、1つの型の中で工程を順に | 小物・大量（端子・ブラケット・モータコア） |
| トランスファ型 | 部品を切り離して、フィンガで次の型へ運ぶ | 中物の深い絞り・複数工程 |
| タンデムライン | プレスを並べ、ロボットで部品を運ぶ | 車体のパネルなどの大物 |

金型の構成と精度出しは[プレス金型](https://ygms3208.github.io/equipment/stamping-die/)・[トライプレス](https://ygms3208.github.io/equipment/die-spotting-press/)、加工法の全体は[プレス加工とは](https://ygms3208.github.io/methods/stamping/)へ。

## プレスの安全

- **安全装置**：光線式安全装置（ライトカーテン）・両手操作式・ガードで、スライドが動く間は手が危険な所に入らないようにする。安全距離は、止まるまでの時間から計算して取り付ける。
- **特定自主検査**：動力プレスは、1年以内ごとに1回、資格を持つ人が特定自主検査を行い、記録を残す（労働安全衛生法。最新の法令を確かめる）。
- **作業主任者**：動力プレスを一定の台数以上持つ事業場では、プレス機械作業主任者を選ぶ（台数などの条件は最新の法令で確かめる）。
- **金型交換**：段取り中はスライドを安全ブロックで支え、寸動で動かす。

工作機械の安全の考え方は[工作機械の安全](https://ygms3208.github.io/machine-tools/guide/safety/)にもまとめている。

## プレスを使う部品

この図鑑の部品のうち、工程でこれらの設備を使うもの（20件、最大12件を表示）。部品ごとに、工程の順番と設備を図解している。

- [データセンター用気中遮断器（ACB）](https://ygms3208.github.io/parts/air-circuit-breaker/)順送プレス
- [アルミ外板（フード・ドア）](https://ygms3208.github.io/parts/aluminum-closure-panels/)タンデムプレスライン
- [データセンター用自動切替開閉器（ATS）](https://ygms3208.github.io/parts/automatic-transfer-switch/)順送プレス
- [ブレーキパッド](https://ygms3208.github.io/parts/brake-pad/)ファインブランキングプレス・順送プレス
- [超ハイテン骨格部品（冷間プレス）](https://ygms3208.github.io/parts/cold-stamped-uhss-parts/)サーボプレス・トランスファープレス
- [コネクタ（端子・ハウジング）](https://ygms3208.github.io/parts/connector/)高速プレス
- [CVTスチールベルト](https://ygms3208.github.io/parts/cvt-steel-belt/)ファインブランキングプレス
- [ドライブシャフト（等速ジョイント）](https://ygms3208.github.io/parts/driveshaft-cv-joint/)順送プレス
- [同期発電機 固定子鉄心](https://ygms3208.github.io/parts/generator-stator-core/)高速プレス
- [発電機セット用大型ラジエータ](https://ygms3208.github.io/parts/genset-radiator/)高速プレス
- [中速機関主軸受メタル](https://ygms3208.github.io/parts/medium-speed-engine-main-bearing/)サーボプレス
- [精密プレス金型（順送金型）](https://ygms3208.github.io/parts/precision-press-die/)順送プレス

## プレスのよくある質問

**Q. 200トンの部品に200トンのプレスでよい？**

余裕がないので避ける。計算値に2〜3割の余裕、偏った荷重の許容、能力発生位置での力を確かめる（目安）。

**Q. サーボプレスにすると何が変わる？**

ストロークの途中で速さを変えられる（ゆっくり絞り、速く戻る）、下死点で保持できる、騒音と振動が減る。高張力鋼の成形や精度の要る加工で効果が大きい。

## ほかのガイド

- [塑性加工とは：種類・冷間と熱間・切削との違いと選び方 METAL FORMING BASICS](https://ygms3208.github.io/machine-tools/guide/forming-basics/)

- [せん断・打抜き：クリアランス・切り口・抜き力の計算とファインブランキング SHEARING & BLANKING](https://ygms3208.github.io/machine-tools/guide/shearing/)

- [曲げ加工：プレスブレーキの V 幅・曲げ力・スプリングバック・展開長 BENDING](https://ygms3208.github.io/machine-tools/guide/bending/)

- [深絞り：絞り比・ブランク径・しわと割れ・再絞りとしごき DEEP DRAWING](https://ygms3208.github.io/machine-tools/guide/deep-drawing/)

- [板金加工の流れ：展開・切断（レーザ・タレパン）・曲げ・溶接と精度の目安 SHEET METAL](https://ygms3208.github.io/machine-tools/guide/sheet-metal/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「プレス機械と金型：機械式・サーボ・油圧の違い、能力・ダイハイト・SPM、順送とトランスファ」https://ygms3208.github.io/machine-tools/guide/press-machines/（更新 2026-12-03、CC BY-NC 4.0）
