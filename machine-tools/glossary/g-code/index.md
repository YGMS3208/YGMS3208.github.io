---
title: "Gコードとは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/g-code/
description: "NCプログラムの中で、機械の動き方（早送り・直線・円弧・座標系など）を指定する、Gで始まる指令。準備機能ともいう。G00（早送り）、G01（直線切削）、G02/G03（円弧）、G54（ワーク座標の選択）などがある。Mコードは主軸の起動や…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
NC・プログラム・段取り

# Gコードとは

じーこーどG-code

NCプログラムの中で、機械の動き方（早送り・直線・円弧・座標系など）を指定する、Gで始まる指令。準備機能ともいう。

## Gコードの仕組みと実務のポイント

G00（早送り）、G01（直線切削）、G02/G03（円弧）、G54（ワーク座標の選択）などがある。

（図：Gコードは、NCプログラムで機械の動き方を指定する指令（準備機能）。G00 は早送り、G01 は直線で削る、G02・G03 は円弧（時計回り・反時計回り）、G54 などは座標系を選ぶ。X・Y・Z の数値と組み合わせて、工具の通り道を1行ずつ書く。）

Mコードは主軸の起動やクーラント、工具交換などの補助機能、Sは回転数、Fは送り、Tは工具を指定する。メーカーによって細部の書式や拡張機能が違う。

別名・言い換え：準備機能

[Gコードをもっと詳しく（図解のページへ）](https://ygms3208.github.io/machine-tools/guide/nc-programming/)

## 関連する用語

- [**NC装置**プログラムの数値に従って、機械の各軸を自動で動かす制御装置。](https://ygms3208.github.io/machine-tools/glossary/nc-unit/)
- [**ワーク座標**工作物のどこを基準（0点）にして動きを指令するかを決めた座標。](https://ygms3208.github.io/machine-tools/glossary/work-coordinate/)
- [**CAM**3Dの形状データから工具の通り道（工具経路）を計算し、NCプログラムをつくるソフトウェア。](https://ygms3208.github.io/machine-tools/glossary/cam/)

## Gコードが出てくるページ

- [NC装置とは](https://ygms3208.github.io/machine-tools/components/cnc/)加工プログラムは、移動や加工の種類を指令するGコード、クーラントのオン・オフなどを指令するMコード、送り速度のF、主軸回転数のS、工具番号のTなどで書かれる。
- [工作機械の学び方](https://ygms3208.github.io/machine-tools/guide/learning-path/)Gコード、座標系、工具補正、プログラム例。

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-g-code)

---
出典：製造工程図鑑「Gコードとは」https://ygms3208.github.io/machine-tools/glossary/g-code/（更新 None、CC BY-NC 4.0）
