---
title: "送りとは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/feed/
description: "工具を材料に対して進める速さ。旋削では1回転あたり、ミーリングでは1刃あたりの量で考える。旋削では1回転あたりの送り（mm/rev）、ミーリングでは1刃あたりの送り（mm/tooth）を基準にし、機械の指令は1分あたりの送り速度（mm/…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
切削加工と工具

# 送りとは

おくりFeed

工具を材料に対して進める速さ。旋削では1回転あたり、ミーリングでは1刃あたりの量で考える。

## 送りの仕組みと実務のポイント

旋削では1回転あたりの送り（mm/rev）、ミーリングでは1刃あたりの送り（mm/tooth）を基準にし、機械の指令は1分あたりの送り速度（mm/min）になる。送りを上げると能率は上がるが、仕上げ面の粗さは送りとノーズRで理論的に決まるため、仕上げでは送りを落とす。

（図：送りは、工具を材料に対して進める量。旋削では1回転あたりの送り f（mm/rev）、ミーリングでは1刃あたりの送り fz（mm/刃）で考え、機械には送り速度 F（mm/min）で指令する。送りを上げると能率は上がるが、面は荒れる（理論粗さは送りの2乗に比例）。）

別名・言い換え：送り速度・送り量

## 関連する用語

- [**切削速度**刃先が材料をこする速さ。回転数ではなく、刃先が1分間に進む距離（m/min）で表す。](https://ygms3208.github.io/machine-tools/glossary/cutting-speed/)
- [**切込み**1回の加工で削り取る厚さ。](https://ygms3208.github.io/machine-tools/glossary/depth-of-cut/)
- [**ノーズR**旋削工具の刃先の角に付いている小さな丸み。](https://ygms3208.github.io/machine-tools/glossary/nose-radius/)
- [**面粗さ**加工した面の細かな凹凸の大きさ。](https://ygms3208.github.io/machine-tools/glossary/surface-roughness/)

## 送りが出てくるページ

- [バーフィーダとは](https://ygms3208.github.io/machine-tools/automation/bar-feeder/)送り量は、機内のストッパに棒材の先端を当てるか、プッシャの移動量で決める。
- [センタレス研削盤とは](https://ygms3208.github.io/machine-tools/centerless-grinder/)
- [センタレス研削盤の段取り・操作手順](https://ygms3208.github.io/machine-tools/centerless-grinder/training/)
- [ボールねじとは](https://ygms3208.github.io/machine-tools/components/ball-screw/)リード（1回転で進む距離）は送り速度と分解能を決め、工作機械の送り軸では一般に10〜20mm程度が多い。
- [NC装置とは](https://ygms3208.github.io/machine-tools/components/cnc/)
- [工作機械の精度検査の読み方](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/)送り速度を変えて2回測る：形が変わらない誤差は機械の幾何（直角度・スケール）、送り速度で変わる誤差はサーボ（追従の遅れ、反転時の補正）による。
- [切削条件の計算と決め方](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)条件は1刃あたりの送り fz で考え、刃数 z と回転数 n を掛けて送り速度にする。
- [工作機械の精度の見方](https://ygms3208.github.io/machine-tools/guide/machine-accuracy/)送り速度や円の半径で値が変わる。測定条件を確認する…
- [Gコード・NCプログラムの基本](https://ygms3208.github.io/machine-tools/guide/nc-programming/)
- [マシニングセンタの仕様書の読み方](https://ygms3208.github.io/machine-tools/guide/spec-machining-center/)
- [複合加工機の段取り・操作手順](https://ygms3208.github.io/machine-tools/turn-mill/training/)
- [立形マシニングセンタの段取り・操作手順](https://ygms3208.github.io/machine-tools/vertical-machining-center/training/)

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-feed)

---
出典：製造工程図鑑「送りとは」https://ygms3208.github.io/machine-tools/glossary/feed/（更新 None、CC BY-NC 4.0）
