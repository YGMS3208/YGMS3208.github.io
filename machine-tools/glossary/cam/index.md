---
title: "CAMとは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/cam/
description: "3Dの形状データから工具の通り道（工具経路）を計算し、NCプログラムをつくるソフトウェア。工具、切削条件、削る順番を設定して工具経路をつくり、ポストプロセッサで機械用のプログラムに変換する。機械・治具・工具を含めたシミュレーションまで行…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
NC・プログラム・段取り

# CAMとは

きゃむComputer-aided manufacturing

3Dの形状データから工具の通り道（工具経路）を計算し、NCプログラムをつくるソフトウェア。

## CAMの仕組みと実務のポイント

工具、切削条件、削る順番を設定して工具経路をつくり、ポストプロセッサで機械用のプログラムに変換する。機械・治具・工具を含めたシミュレーションまで行うことで、干渉と削り残しを事前に確認できる。

（図：CAM は、3Dの形状データから工具の通り道（工具経路）を計算し、NCプログラムをつくるソフトウェア。工具・切削条件・削り方を選び、画面で削った結果と干渉を確かめてから、ポストプロセッサで機械用のプログラムに変換する。）

## 関連する用語

- [**ポストプロセッサ**CAMの計算結果を、特定の機械とNC装置が読める形のプログラムに変換する部分。](https://ygms3208.github.io/machine-tools/glossary/post-processor/)
- [**Gコード**NCプログラムの中で、機械の動き方（早送り・直線・円弧・座標系など）を指定する、Gで始まる指令。準備機能ともいう。](https://ygms3208.github.io/machine-tools/glossary/g-code/)
- [**干渉**工具や主軸、治具、工作物が、意図しない場所でぶつかること。](https://ygms3208.github.io/machine-tools/glossary/interference/)

## CAMが出てくるページ

- [5軸マシニングセンタとは](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)同時5軸加工にはCAMが欠かせない。
- [5軸マシニングセンタの段取り・操作手順](https://ygms3208.github.io/machine-tools/5-axis-machining-center/training/)
- [NC装置とは](https://ygms3208.github.io/machine-tools/components/cnc/)プログラムは、画面で質問に答えて作る対話形プログラミングや、設計データから工具経路を作るCAD/CAMで作成する。
- [3軸と5軸マシニングセンタの違い](https://ygms3208.github.io/machine-tools/guide/3-axis-vs-5-axis/)
- [CAMと工具経路の種類](https://ygms3208.github.io/machine-tools/guide/cam-toolpaths/)
- [5軸マシニングセンタの活用法](https://ygms3208.github.io/machine-tools/guide/five-axis-utilization/)形はプログラムで変える：CAM で品種ごとのプログラムを作っておき、素材を載せたら呼び出すだけにする（CAMと工具経路）。
- [幾何公差とデータムの基本](https://ygms3208.github.io/machine-tools/guide/gdt/)
- [Gコード・NCプログラムの基本](https://ygms3208.github.io/machine-tools/guide/nc-programming/)画面で軌跡を見る：NC装置やCAMのシミュレーションで、工具の経路が図面どおりか、早送りで工作物やクランプに当たらないかを見る。
- [汎用工作機械とNC工作機械の違い](https://ygms3208.github.io/machine-tools/guide/nc-vs-conventional/)
- [フィジカルAIとは](https://ygms3208.github.io/machine-tools/guide/physical-ai-trends/)
- [つかみ代とは](https://ygms3208.github.io/machine-tools/guide/stock-grip/)
- [無人運転の寸法精度](https://ygms3208.github.io/machine-tools/guide/unattended-accuracy/)

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-cam)

---
出典：製造工程図鑑「CAMとは」https://ygms3208.github.io/machine-tools/glossary/cam/（更新 None、CC BY-NC 4.0）
