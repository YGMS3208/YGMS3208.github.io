---
title: "圧延・押出し・引抜き・転造とは｜鋼板・アルミ形材・管・線とねじ転造のしくみと違い｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/rolling-extrusion/
description: "素材をつくる塑性加工の基本。熱間圧延と冷間圧延（鋼板・形鋼）、押出し（アルミ形材）、引抜き（管・線・磨き棒）、転造（ねじ・スプライン・フィレット）のしくみと特徴、削る前の素材の状態（残留応力・黒皮・加工硬化）との関係。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-04
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 圧延・押出し・引抜き・転造：素材と形材をつくる塑性加工

鋼板・形鋼・アルミの形材・管・線の多くは、圧延・押出し・引抜きでつくられる。ボルトのねじやスプラインは、転造で押し込んでつくると削るより速く、疲れにも強い。削る前の「素材」がどうつくられたかを知ると、材料の選び方と加工の注意点が分かる。

**答え：****圧延**はローラの間を通して薄く長く（鋼板・形鋼）、**押出し**はダイの穴から押し出して断面の形をつくり（アルミ形材）、**引抜き**はダイを通して細く精度よく（管・線・磨き棒）、**転造**はダイスで転がして表面に形を押し込む（ねじ・スプライン）。転造ねじは、削ったねじより速く、金属の流れが切れず、疲れに強い。

## 種類と特徴

| 加工 | しくみ | 代表的な製品 | 削る側から見た注意 |
|---|---|---|---|
| 熱間圧延 | 加熱した厚い材料をローラで薄く | 厚板・形鋼・SS400 の板 | 黒皮、残留応力でそる |
| 冷間圧延 | 常温で薄く、表面と精度を整える | SPCC などの薄板・コイル | 加工硬化、方向で性質が違う |
| 押出し | 加熱した材料をダイの穴から押し出す | アルミ形材（A6063 など）・管 | 長手方向にそりやねじれ |
| 引抜き | ダイを通して引っ張り、細く精度よく | 管・ワイヤ・磨き棒（みがき丸棒） | 表面と寸法がよく、そのまま使える |
| 転造 | ダイスで挟んで転がし、表面を押し込む | ボルトのねじ・スプライン・ローレット | 転造前の素材の径が仕上がりを決める |

## 転造（ねじ・スプライン・フィレット）

転造は、切りくずを出さずに表面を押し込んで形をつくる。**金属の流れが途切れず、表面が加工硬化し、圧縮の残留応力が残る**ので、削ったねじより疲れに強い。航空機のボルトは、熱処理の後に転造するのが決まり（[チタン合金](https://ygms3208.github.io/machine-tools/guide/material-ti64/)のページ・[チタンファスナ](https://ygms3208.github.io/parts/titanium-fastener/)）。クランクシャフトの軸の付け根の丸みを押し固めるフィレットロールも同じ考え方。

（図：削ったねじは、素材の組織の流れ（青の線）が山の側面で切れる（左）。転造は表面を押し込んで山をつくるので、流れが途切れず形に沿い、表面が加工硬化して圧縮の残留応力が残る（右）。そのため削ったねじより疲れに強い。）

| 項目 | 目安 |
|---|---|
| 転造前の素材径 | おおよそ、ねじの有効径（並目） |
| 向く材料 | 伸びのある材料（硬すぎると割れる） |
| 速さ | 1本あたり数秒（量産） |

設備は[転造盤](https://ygms3208.github.io/equipment/form-rolling-machine/)・[フィレットロール機](https://ygms3208.github.io/equipment/fillet-rolling-machine/)・[伸線機](https://ygms3208.github.io/equipment/wire-drawing-machine/)・[引抜き機（管）](https://ygms3208.github.io/equipment/tube-drawing-machine/)。

## 圧延・引抜き・転造を使う部品

この図鑑の部品のうち、工程でこれらの設備を使うもの（14件、最大12件を表示）。部品ごとに、工程の順番と設備を図解している。

- [コイルスプリング](https://ygms3208.github.io/parts/coil-spring/)伸線機
- [クランクシャフト](https://ygms3208.github.io/parts/crankshaft/)フィレットロール機
- [ドライブシャフト（等速ジョイント）](https://ygms3208.github.io/parts/driveshaft-cv-joint/)転造盤
- [発電機セット排気系（サイレンサ・伸縮継手）](https://ygms3208.github.io/parts/genset-exhaust-silencer/)ロール成形機
- [発電機セット用大型ラジエータ](https://ygms3208.github.io/parts/genset-radiator/)ロール成形機・引抜き・造管機
- [高強度ボルト](https://ygms3208.github.io/parts/high-strength-bolt/)転造盤・伸線機
- [モータシャフト（中空）・レゾルバ](https://ygms3208.github.io/parts/motor-shaft-resolver/)転造盤
- [精密ボールねじ（研削ボールねじ）](https://ygms3208.github.io/parts/precision-ball-screw/)転造盤
- [ラジエータ・熱交換器](https://ygms3208.github.io/parts/radiator-heat-exchanger/)ロール成形機
- [フォーミングロール（ロール成形用）](https://ygms3208.github.io/parts/roll-forming-rolls/)ロール成形機
- [ショックアブソーバ](https://ygms3208.github.io/parts/shock-absorber/)引抜き・造管機
- [タイロッド・ボールジョイント](https://ygms3208.github.io/parts/tie-rod-ball-joint/)転造盤

## よくある質問

**Q. みがき丸棒と黒皮の丸棒の違いは？**

みがき丸棒は引抜きや研削で表面と寸法を整えたもの。黒皮は熱間圧延のままで、表面が硬く寸法も粗い。自動旋盤やそのまま使う軸にはみがき棒を使う。

**Q. 転造ねじは削ったねじと何が違う？**

形は同じでも、金属の流れが切れず、表面が硬くなり、圧縮の残留応力が残るので、疲れに強い。速く、切りくずも出ない。

## ほかのガイド

- [塑性加工とは：種類・冷間と熱間・切削との違いと選び方 METAL FORMING BASICS](https://ygms3208.github.io/machine-tools/guide/forming-basics/)

- [せん断・打抜き：クリアランス・切り口・抜き力の計算とファインブランキング SHEARING & BLANKING](https://ygms3208.github.io/machine-tools/guide/shearing/)

- [曲げ加工：プレスブレーキの V 幅・曲げ力・スプリングバック・展開長 BENDING](https://ygms3208.github.io/machine-tools/guide/bending/)

- [深絞り：絞り比・ブランク径・しわと割れ・再絞りとしごき DEEP DRAWING](https://ygms3208.github.io/machine-tools/guide/deep-drawing/)

- [プレス機械と金型：機械式・サーボ・油圧の違い、能力・ダイハイト・SPM、順送とトランスファ PRESS MACHINES & DIES](https://ygms3208.github.io/machine-tools/guide/press-machines/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「圧延・押出し・引抜き・転造：素材と形材をつくる塑性加工」https://ygms3208.github.io/machine-tools/guide/rolling-extrusion/（更新 2026-12-04、CC BY-NC 4.0）
