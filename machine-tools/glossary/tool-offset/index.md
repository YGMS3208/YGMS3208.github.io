---
title: "工具補正とは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/tool-offset/
description: "工具ごとの長さや径、刃先の位置の違いを、NCに数値で登録して打ち消すこと。マシニングセンタでは工具長と工具径、旋盤では刃先のX・Z位置とノーズRを登録する。使ううちに減る分は摩耗補正として別に管理すると、初期値を壊さずに寸法を合わせられ…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
NC・プログラム・段取り

# 工具補正とは

こうぐほせいTool offset

工具ごとの長さや径、刃先の位置の違いを、NCに数値で登録して打ち消すこと。

## 工具補正の仕組みと実務のポイント

マシニングセンタでは工具長と工具径、旋盤では刃先のX・Z位置とノーズRを登録する。

使ううちに減る分は摩耗補正として別に管理すると、初期値を壊さずに寸法を合わせられる。補正番号の入れ間違いは衝突と不良の代表的な原因である。

別名・言い換え：工具長補正・工具径補正・摩耗補正・形状補正

## 関連する用語

- [**ツールセッタ**工具の刃先に触れて、長さや位置を測る装置。](https://ygms3208.github.io/machine-tools/glossary/tool-setter/)
- [**ワーク座標**工作物のどこを基準（0点）にして動きを指令するかを決めた座標。](https://ygms3208.github.io/machine-tools/glossary/work-coordinate/)
- [**ノーズR**旋削工具の刃先の角に付いている小さな丸み。](https://ygms3208.github.io/machine-tools/glossary/nose-radius/)

## 工具補正が出てくるページ

- [NC旋盤とは](https://ygms3208.github.io/machine-tools/cnc-lathe/)工具を刃物台に付け、ツールセッタで刃先の位置を測って工具補正に入れる。
- [NC旋盤の段取り・操作手順](https://ygms3208.github.io/machine-tools/cnc-lathe/training/)
- [NC装置とは](https://ygms3208.github.io/machine-tools/components/cnc/)主な機能に、工具の長さや径の違いを補う工具補正、加速と減速をなめらかにする加減速制御、多数のブロック（プログラムの行）を先読みして角の手前で減速する先読み制御がある。
- [門形マシニングセンタの段取り・操作手順](https://ygms3208.github.io/machine-tools/double-column-machining-center/training/)垂直の主軸で使っていた工具長補正のまま、すぐに運転する → アタッチメントの補正を切り替えずに衝突した
- [工作機械の学び方](https://ygms3208.github.io/machine-tools/guide/learning-path/)Gコード、座標系、工具補正、プログラム例。
- [Gコード・NCプログラムの基本](https://ygms3208.github.io/machine-tools/guide/nc-programming/)
- [工作機械の商談でよく聞かれる細かい質問](https://ygms3208.github.io/machine-tools/guide/sales-qa/)一般に直径で指令する。X を 0.01 動かすと半径で 0.005mm。工具補正も直径の値。…
- [旋盤・研削盤の仕様書の読み方](https://ygms3208.github.io/machine-tools/guide/spec-lathe-grinder/)旋盤の X は直径で指令するのが一般的。X を 0.01 動かすと、刃物台は半径で 0.005mm 動く。工具の摩耗補正も直径の値で入れる。半径指定に切り替えられる機種もあるので、プログラムを流用するときに確かめる。…
- [ツールプリセッタとは](https://ygms3208.github.io/machine-tools/guide/tool-presetter/)
- [主軸移動形自動旋盤の段取り・操作手順](https://ygms3208.github.io/machine-tools/swiss-type-lathe/training/)
- [複合加工機の段取り・操作手順](https://ygms3208.github.io/machine-tools/turn-mill/training/)
- [立形マシニングセンタの段取り・操作手順](https://ygms3208.github.io/machine-tools/vertical-machining-center/training/)

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-tool-offset)

---
出典：製造工程図鑑「工具補正とは」https://ygms3208.github.io/machine-tools/glossary/tool-offset/（更新 None、CC BY-NC 4.0）
