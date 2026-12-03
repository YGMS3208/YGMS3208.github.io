---
title: "深絞り加工とは｜絞り比の目安・ブランク径の計算・しわと割れの対策・再絞りとしごき｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/deep-drawing/
description: "深絞り加工の基本。絞り比（限界絞り比、軟鋼の1回目で1.8〜2.0）、円筒容器のブランク径の計算、絞り力、しわと割れの原因と対策（しわ押さえ・潤滑・パンチとダイの肩R）、再絞りの回数、しごき加工。ブランク径と絞り回数の計算ツール付き。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-03
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 深絞り：絞り比・ブランク径・しわと割れ・再絞りとしごき

深絞りは、平らな板をダイに押し込んで継ぎ目のない容器にする加工。1回で絞れる深さは絞り比（ブランク径÷パンチ径）で決まり、軟鋼の1回目は1.8〜2.0前後が目安。それを超える深さは再絞りを重ねる。しわはしわ押さえ、割れは潤滑と型の角の半径で防ぐ。

**答え：**円筒の容器のブランク（素板）の直径は **D ≒ √(d² ＋ 4dh)**（d：容器の内径、h：深さ、角の丸みを除く）で求める。**絞り比 D÷d が 1.8〜2.0 前後（軟鋼の1回目の目安）を超えるなら、1回では絞れない**ので、再絞りを重ねて少しずつ細く深くする（2回目以降は1回あたり1.2〜1.3前後）。

## 深絞りのしくみ

パンチが板の中央を押し込むと、外側の板（フランジ）は円周方向に縮みながらダイの中へ引き込まれる。縮む力でフランジが波打つのが**しわ**、引き込む力にパンチの肩の部分が耐えられずに切れるのが**割れ**。しわ押さえ（ブランクホルダ）でフランジを押さえる力のさじ加減が、絞りの要。

## ブランク径・絞り比・回数の計算

- D ≒ √(d² ＋ 4 d h)（平らな底の円筒容器（角の丸みと板厚の変化は無視））
- 絞り比 β ＝ D ÷ d、絞り率 m ＝ d ÷ D（1回目の限界の目安：軟鋼 1.8〜2.0、ステンレス 1.8〜2.0、アルミ 1.7〜1.9）
- 絞り力 P ≒ π × d × t × σB × k（k は絞りの厳しさで 0.6〜1.0 前後（目安））

（計算ツール：ページ上で値を入れて試せます）

## しわと割れの対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| フランジ・側面のしわ | しわ押さえの力が弱い | しわ押さえ力を上げる（ダイクッション）、ビードを付ける |
| 底の角（パンチの肩）の割れ | 絞り比が大きすぎる、しわ押さえが強すぎる、パンチの肩Rが小さい | 再絞りを増やす、潤滑、パンチ肩R を板厚の4〜10倍（目安） |
| 口の部分の割れ | ダイの肩R が小さい、加工硬化 | ダイ肩R を板厚の5〜10倍（目安）、中間焼なまし |
| 耳（口の高さが波打つ） | 板の異方性（方向で伸びが違う） | トリムの代を見込む、材料の選定 |
| かじり・傷 | 潤滑不足、型の面 | 絞り油、型の表面処理（コーティング） |

## 再絞りと、しごき

**再絞り**は、1回目の容器をさらに細く深くする工程。1回あたりの絞り比は1.2〜1.3前後（目安）で、ステンレスなど加工硬化しやすい材料は、途中で焼なましを入れることがある。**しごき**は、パンチとダイのすき間を板厚より狭くして側面を薄く伸ばす加工で、肉厚がそろった深い容器（飲料缶・電池の缶）をつくる。

## 絞りを使う部品

この図鑑の部品のうち、工程でこれらの設備を使うもの（15件、最大12件を表示）。部品ごとに、工程の順番と設備を図解している。

- [データセンター用気中遮断器（ACB）](https://ygms3208.github.io/parts/air-circuit-breaker/)順送プレス
- [アルミ外板（フード・ドア）](https://ygms3208.github.io/parts/aluminum-closure-panels/)タンデムプレスライン
- [データセンター用自動切替開閉器（ATS）](https://ygms3208.github.io/parts/automatic-transfer-switch/)順送プレス
- [ブレーキパッド](https://ygms3208.github.io/parts/brake-pad/)順送プレス
- [超ハイテン骨格部品（冷間プレス）](https://ygms3208.github.io/parts/cold-stamped-uhss-parts/)サーボプレス・トランスファープレス
- [ドライブシャフト（等速ジョイント）](https://ygms3208.github.io/parts/driveshaft-cv-joint/)順送プレス
- [ホットスタンプ部品（Bピラー等）](https://ygms3208.github.io/parts/hot-stamped-parts/)ホットスタンプライン
- [中速機関主軸受メタル](https://ygms3208.github.io/parts/medium-speed-engine-main-bearing/)サーボプレス
- [精密プレス金型（順送金型）](https://ygms3208.github.io/parts/precision-press-die/)順送プレス
- [プレス工場](https://ygms3208.github.io/parts/press-shop/)タンデムプレスライン・トランスファープレス
- [シートベルト](https://ygms3208.github.io/parts/seat-belt/)順送プレス
- [シート](https://ygms3208.github.io/parts/seat/)順送プレス・トランスファープレス

## 深絞りのよくある質問

**Q. 角形の容器も同じ計算でよい？**

角の部分は円筒の絞り、辺の部分は曲げに近いので、計算は角の半径ごとに分けて見積もる。最終的には成形シミュレーションと試し打ちで決める。

**Q. サーボプレスは絞りに有利？**

パンチの速さを、絞り始めは遅く・それ以外は速く、とストロークの途中で変えられるので、割れとサイクルタイムの両立がしやすい。

## ほかのガイド

- [塑性加工とは：種類・冷間と熱間・切削との違いと選び方 METAL FORMING BASICS](https://ygms3208.github.io/machine-tools/guide/forming-basics/)

- [せん断・打抜き：クリアランス・切り口・抜き力の計算とファインブランキング SHEARING & BLANKING](https://ygms3208.github.io/machine-tools/guide/shearing/)

- [曲げ加工：プレスブレーキの V 幅・曲げ力・スプリングバック・展開長 BENDING](https://ygms3208.github.io/machine-tools/guide/bending/)

- [プレス機械と金型：機械式・サーボ・油圧の違い、能力・ダイハイト・SPM、順送とトランスファ PRESS MACHINES & DIES](https://ygms3208.github.io/machine-tools/guide/press-machines/)

- [板金加工の流れ：展開・切断（レーザ・タレパン）・曲げ・溶接と精度の目安 SHEET METAL](https://ygms3208.github.io/machine-tools/guide/sheet-metal/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「深絞り：絞り比・ブランク径・しわと割れ・再絞りとしごき」https://ygms3208.github.io/machine-tools/guide/deep-drawing/（更新 2026-12-03、CC BY-NC 4.0）
