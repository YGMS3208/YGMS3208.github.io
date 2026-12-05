---
title: "工具径補正とは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/tool-radius-comp/
description: "工具の半径の分だけ経路をずらし、図面の形どおりに削る機能（G41・G42）。プログラムは図面の形で書き、工具の半径は補正番号の値で与える。G41は進行方向の左に、G42は右にずらす。入れるときと消すとき（G40）は、工具の半径より長い直…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
NC・プログラム・段取り

# 工具径補正とは

こうぐけいほせいCutter radius compensation

工具の半径の分だけ経路をずらし、図面の形どおりに削る機能（G41・G42）。

## 工具径補正の仕組みと実務のポイント

プログラムは図面の形で書き、工具の半径は補正番号の値で与える。

（図：プログラムは図面の形（青）のまま書き、工具の半径の分は径補正で外へずらす（点線が工具中心の通り道）。G41 は進む向きの左に工具を寄せる。主軸を正転させ、外側の輪郭を時計回りに G41 で削るとダウンカットになる。）

G41は進行方向の左に、G42は右にずらす。

入れるときと消すとき（G40）は、工具の半径より長い直線の動きで行い、円弧の途中で入れたり消したりしない。旋盤のノーズR補正も同じ考え方で、刃先の向き（仮想刃先番号）を設定する。

別名・言い換え：径補正

[工具径補正をもっと詳しく（図解のページへ）](https://ygms3208.github.io/machine-tools/guide/nc-programming/)

## 関連する用語

- [**工具補正**工具ごとの長さや径、刃先の位置の違いを、NCに数値で登録して打ち消すこと。](https://ygms3208.github.io/machine-tools/glossary/tool-offset/)
- [**Gコード**NCプログラムの中で、機械の動き方（早送り・直線・円弧・座標系など）を指定する、Gで始まる指令。準備機能ともいう。](https://ygms3208.github.io/machine-tools/glossary/g-code/)
- [**ノーズR**旋削工具の刃先の角に付いている小さな丸み。](https://ygms3208.github.io/machine-tools/glossary/nose-radius/)

## 工具径補正が出てくるページ

- [エンドミル加工の不良の原因と対策](https://ygms3208.github.io/machine-tools/guide/defects-milling/)工具径補正の値を上下で分けて段階的に削る

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-tool-radius-comp)

---
出典：製造工程図鑑「工具径補正とは」https://ygms3208.github.io/machine-tools/glossary/tool-radius-comp/（更新 None、CC BY-NC 4.0）
