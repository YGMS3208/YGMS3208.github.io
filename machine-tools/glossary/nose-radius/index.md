---
title: "ノーズRとは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/nose-radius/
description: "旋削工具の刃先の角に付いている小さな丸み。ノーズRが大きいほど刃先は強く、同じ送りなら仕上げ面は滑らかになる。理論粗さは Rz ≒ f²÷(8×rε)（f：送り mm/rev、rε：ノーズR mm。×1000でμm）で、Raはその約1/…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
切削加工と工具

# ノーズRとは

のーずあーるNose radius

旋削工具の刃先の角に付いている小さな丸み。

## ノーズRの仕組みと実務のポイント

ノーズRが大きいほど刃先は強く、同じ送りなら仕上げ面は滑らかになる。

（図：旋削の仕上げ面には、刃先の丸み（ノーズR）の円弧が送りの間隔で並んだ山が残る。山の高さ（理論粗さ）は送りの2乗に比例し、ノーズRに反比例する。例：f＝0.2mm、r＝0.8mm で約 6.25μm（Ra はおよそその 1/4）。）

理論粗さは Rz ≒ f²÷(8×rε)（f：送り mm/rev、rε：ノーズR mm。

×1000でμm）で、Raはその約1/4。

送り方向に平らな部分を持つワイパーチップを使うと、同じ送りで粗さを大きく下げられる。

一方、削る力が増えてびびりやすくなる。プログラムは刃先の仮想的な点で書くため、テーパや円弧ではノーズRの補正を入れないと寸法がずれる。

別名・言い換え：刃先の丸み

## 関連する用語

- [**送り**工具を材料に対して進める速さ。旋削では1回転あたり、ミーリングでは1刃あたりの量で考える。](https://ygms3208.github.io/machine-tools/glossary/feed/)
- [**工具補正**工具ごとの長さや径、刃先の位置の違いを、NCに数値で登録して打ち消すこと。](https://ygms3208.github.io/machine-tools/glossary/tool-offset/)
- [**面粗さ**加工した面の細かな凹凸の大きさ。](https://ygms3208.github.io/machine-tools/glossary/surface-roughness/)

## ノーズRが出てくるページ

- [骨用ドリルの製造工程](https://ygms3208.github.io/parts/bone-drill/)刃先の丸みと逃げ角がそろっていないと、穴が曲がる。
- [NC旋盤とは](https://ygms3208.github.io/machine-tools/cnc-lathe/)刃先の丸み（ノーズR）の値も設定する。
- [切削条件の計算と決め方](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)タップの下穴径の早見表（M3〜M30、細目・ユニファイ）とひっかかり率の計算はねじの下穴径に、送りとノーズRで決まる仕上げ面は表面粗さにまとめた。
- [切削工具の種類と選び方](https://ygms3208.github.io/machine-tools/guide/cutting-tools/)ノーズR：0.8mm（04＝0.4、12＝1.2）
- [Gコード・NCプログラムの基本](https://ygms3208.github.io/machine-tools/guide/nc-programming/)旋盤では、刃先の丸み（ノーズR）のためにテーパや円弧で削り残しや削り込みが出る。
- [表面粗さRa・Rzとは](https://ygms3208.github.io/machine-tools/guide/surface-roughness/)送りとノーズRで決まる（下の式）。ワイパーチップで 0.4 も…
- [ツールプリセッタとは](https://ygms3208.github.io/machine-tools/guide/tool-presetter/)刃先の影を撮って、長さ・径・ノーズR・角度を測る。
- [困りごとから探す](https://ygms3208.github.io/machine-tools/guide/trouble-finder/)送りとノーズR（理論粗さ）、工具の摩耗、振れ
- [超精密加工機とは](https://ygms3208.github.io/machine-tools/guide/ultra-precision/)

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-nose-radius)

---
出典：製造工程図鑑「ノーズRとは」https://ygms3208.github.io/machine-tools/glossary/nose-radius/（更新 None、CC BY-NC 4.0）
