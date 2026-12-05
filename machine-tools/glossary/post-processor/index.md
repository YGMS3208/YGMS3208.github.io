---
title: "ポストプロセッサとは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/post-processor/
description: "CAMの計算結果を、特定の機械とNC装置が読める形のプログラムに変換する部分。軸の構成、回転軸の向き、NCの書式は機械ごとに違うため、機械専用のポストプロセッサが必要になる。ここに誤りがあると全部のプログラムに影響するため、導入時にテス…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
NC・プログラム・段取り

# ポストプロセッサとは

ぽすとぷろせっさPost processor

CAMの計算結果を、特定の機械とNC装置が読める形のプログラムに変換する部分。

## ポストプロセッサの仕組みと実務のポイント

軸の構成、回転軸の向き、NCの書式は機械ごとに違うため、機械専用のポストプロセッサが必要になる。ここに誤りがあると全部のプログラムに影響するため、導入時にテストピースとシミュレーションで検証する。

（図：ポストプロセッサは、CAM が計算した工具経路を、特定の機械と NC 装置が読める書き方に変換する部分。軸の名前、回転軸の向き、工具交換やクーラントの M コードなどは機械ごとに違うので、機械に合ったものを使い、試運転で確かめる。）

## 関連する用語

- [**CAM**3Dの形状データから工具の通り道（工具経路）を計算し、NCプログラムをつくるソフトウェア。](https://ygms3208.github.io/machine-tools/glossary/cam/)
- [**工具先端点制御**工具の向きを変えても、刃先の位置がずれないように各軸を自動で動かすNCの機能。](https://ygms3208.github.io/machine-tools/glossary/tcp/)

## ポストプロセッサが出てくるページ

- [5軸マシニングセンタとは](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)
- [5軸マシニングセンタの段取り・操作手順](https://ygms3208.github.io/machine-tools/5-axis-machining-center/training/)CAMの出力（ポストプロセッサ）が、その機械とNC装置の設定に合っているかを確かめる。
- [CAMと工具経路の種類](https://ygms3208.github.io/machine-tools/guide/cam-toolpaths/)
- [複合加工機とは](https://ygms3208.github.io/machine-tools/turn-mill/)

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-post-processor)

---
出典：製造工程図鑑「ポストプロセッサとは」https://ygms3208.github.io/machine-tools/glossary/post-processor/（更新 None、CC BY-NC 4.0）
