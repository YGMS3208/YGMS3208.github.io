---
title: "段取り替えの短縮（SMED）｜内段取りと外段取り・動画で測る・調整をなくす・効果の計算｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/setup-reduction/
description: "工作機械の段取り替え時間を短縮する方法（SMED、シングル段取り）を解説。内段取りと外段取りの区別、動画で作業を測って分ける手順、外段取りにする道具（ツールプリセッタ・ゼロポイントクランプ・工具セット・台車）、調整をなくして1個目で合格させる考え方、標準書と安全、段取り短縮の効果の計算。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-28
updated: 2026-12-04
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 段取り替えの短縮：内段取りを外段取りに

段取り替えの時間は、多品種の工場の稼働を最も大きく左右する。内段取りと外段取り、動画で測って分ける方法、外段取りにする道具（プリセット・ゼロポイント・工具セット）、調整をなくす考え方、標準書と安全、効果の計算まで。

## 内段取りと外段取り

- **内段取り**：機械を止めないとできない作業（治具の載せ替え、工具の入れ替え、原点の設定、試し削り）。
- **外段取り**：機械が動いている間にできる作業（次の治具・工具・プログラム・材料の準備、工具の測定）。

（図：機械を止めないとできない作業が内段取り（赤）、機械が動いている間にできる作業が外段取り。治具や工具の準備を加工中に済ませておけば（外段取りに移す）、機械が止まる時間が短くなる。目標の一つは段取り10分未満（シングル段取り）。）

段取り短縮の基本は、**内段取りを外段取りに移す**ことと、残った内段取りを速くすることである。段取り時間を10分未満（シングル段取り）にすることが一つの目標とされる。

## 動画で測って分ける

1. 段取り替えを最初から最後まで動画で撮る。
2. 作業を細かく書き出し、時間を付ける。
3. それぞれを「内」「外」に分け、外にできるものに印を付ける。
4. 「探す」「取りに行く」「待つ」「調整する」の時間を見つける。多くの職場で、**調整（試し削りと補正の繰り返し）**が段取り時間の半分近くを占めている。

## 外段取りにする道具

| 道具 | 外に出せる作業 | 関連ページ |
|---|---|---|
| ツールプリセッタ | 工具の長さ・径の測定 | [ツールプリセッタ](https://ygms3208.github.io/machine-tools/guide/tool-presetter/) |
| ゼロポイントクランプ・パレット | 工作物の治具への取付け、治具の芯出し | [ゼロポイント](https://ygms3208.github.io/machine-tools/guide/workholding/#w-zero) |
| 工具セット（品種ごとのホルダ一式） | 工具の組付け | [ツールホルダ](https://ygms3208.github.io/machine-tools/guide/tool-holders/) |
| 段取り台車・置き場の表示 | 治具・工具・材料を取りに行く | — |
| プログラムの事前確認 | シミュレーション、プログラムの転送 | [動かす前の確かめ方](https://ygms3208.github.io/machine-tools/guide/nc-programming/#n-check) |

## 調整をなくす

- 治具とバイスの位置を、ピンやゼロポイントで決まる構造にし、芯出しをなくす。
- 工具長はプリセッタで測った値を送り、試し削りで補正を探さない。
- ワーク座標は治具ごとに固定値として登録し、品種を替えても入れ直さない。
- ボルトは「回す回数」を減らす（クランプレバー、ワンタッチの締結）。
- 目標は「1個目で合格」。1個目の確認の手順は標準書にする。

## 標準書と安全

- 手順・順番・確認点を写真付きの標準書にし、誰がやっても同じ時間で終わるようにする。
- 段取り中は機械の運転モードを段取りモードにし、インタロックを外さない（[運転モードと扉](https://ygms3208.github.io/machine-tools/guide/safety/#s-mode)）。急ぐほど事故が起きやすい。

## 効果の計算

段取りの時間が短くなると、同じ稼働時間でつくれる数が増えるか、ロットを小さくして在庫を減らせる。

- 1日に増える稼働時間 ＝（いまの段取り時間 − 改善後の時間）× 1日の段取り回数
- 可動率の改善 ＝ 増える稼働時間 ÷ 計画稼働時間（OEEの計算は設備計画のガイドへ）

可動率とOEEの計算は[設備計画の基本](https://ygms3208.github.io/machine-tools/guide/line-planning/#l-oee)の計算ツールで確かめられる。

## ほかのガイド

- [ワーク保持と治具の基本：3-2-1・バイス・ゼロポイント WORKHOLDING](https://ygms3208.github.io/machine-tools/guide/workholding/)

- [5軸で稼ぐ使い方：多数個取り・夜間の無人運転・素材と治具の共通化 USING A 5-AXIS MACHINE TO EARN](https://ygms3208.github.io/machine-tools/guide/five-axis-utilization/)

- [つかみ代と素材費：5軸バイス・アリ溝・下から引くクランプで素材を減らす GRIP ALLOWANCE AND MATERIAL COST](https://ygms3208.github.io/machine-tools/guide/stock-grip/)

- [設備計画の基本：タクト・必要台数・OEE・投資回収 PLANNING](https://ygms3208.github.io/machine-tools/guide/line-planning/)

- [AM複合加工機：盛ってから削る HYBRID AM](https://ygms3208.github.io/machine-tools/guide/hybrid-am/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「段取り替えの短縮：内段取りを外段取りに」https://ygms3208.github.io/machine-tools/guide/setup-reduction/（更新 2026-12-04、CC BY-NC 4.0）
