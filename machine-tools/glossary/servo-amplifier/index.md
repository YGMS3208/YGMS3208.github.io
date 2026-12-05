---
title: "サーボアンプとは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/servo-amplifier/
description: "指令とエンコーダの信号を比べて、サーボモータに流す電流を決める装置。位置・速度・電流の制御を行う。調整（ゲイン）が合っていないと、振動したり、指令に遅れたりする。…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
FA部品・機械要素

# サーボアンプとは

さーぼあんぷServo amplifier

指令とエンコーダの信号を比べて、サーボモータに流す電流を決める装置。

## サーボアンプの仕組みと実務のポイント

位置・速度・電流の制御を行う。調整（ゲイン）が合っていないと、振動したり、指令に遅れたりする。

（図：サーボアンプは、NC からの指令と、モータのエンコーダから返ってくる今の位置・速さを比べ、その差を小さくするようにサーボモータへ流す電流を決める装置。ゲインの調整で、応答の速さと振動のしにくさが決まる。）

別名・言い換え：サーボドライブ

[サーボアンプをもっと詳しく（図解のページへ）](https://ygms3208.github.io/machine-tools/guide/fa-components/)

## 関連する用語

- [**サーボモータ**回転の角度と速さを、指令どおりに正確に制御できるモータ。](https://ygms3208.github.io/machine-tools/glossary/servo-motor/)
- [**エンコーダ**回転の角度や速さを、パルスや数値の信号に変える機器。](https://ygms3208.github.io/machine-tools/glossary/encoder/)

## サーボアンプが出てくるページ

- [NC装置とは](https://ygms3208.github.io/machine-tools/components/cnc/)NC装置はプログラムを解読し、指令された経路を細かい移動量に分ける補間（直線補間・円弧補間）を行って、各軸のサーボアンプに位置指令を送る。
- [サーボモータとリニアモータとは](https://ygms3208.github.io/machine-tools/components/servo-motor/)モータの後部にはエンコーダ（回転角度を測る検出器）が付き、サーボアンプが指令との差をなくすように電流を制御する。

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-servo-amplifier)

---
出典：製造工程図鑑「サーボアンプとは」https://ygms3208.github.io/machine-tools/glossary/servo-amplifier/（更新 None、CC BY-NC 4.0）
