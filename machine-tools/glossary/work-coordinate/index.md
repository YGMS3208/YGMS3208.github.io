---
title: "ワーク座標とは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/work-coordinate/
description: "工作物のどこを基準（0点）にして動きを指令するかを決めた座標。プログラムは図面の基準に合わせたワーク座標で書き、その基準が機械原点からどれだけ離れているかをNCに設定する（G54〜G59など）。設定の誤りはすべての位置をずらすため、衝突…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
NC・プログラム・段取り

# ワーク座標とは

わーくざひょうWork coordinate system

工作物のどこを基準（0点）にして動きを指令するかを決めた座標。

## ワーク座標の仕組みと実務のポイント

プログラムは図面の基準に合わせたワーク座標で書き、その基準が機械原点からどれだけ離れているかをNCに設定する（G54〜G59など）。設定の誤りはすべての位置をずらすため、衝突事故の大きな原因になる。タッチプローブで自動設定する方法が広く使われる。

（図：ワーク座標は、工作物のどこを0点にして動きを指令するかを決めた座標。プログラムは図面の寸法どおりにワーク座標で書き、機械原点からその0点までの距離を G54〜G59 などに登録する。段取りで工作物の位置が変わっても、登録値を直すだけで済む。）

別名・言い換え：ワーク座標系・ワーク原点・G54

## 関連する用語

- [**機械原点**機械ごとに決まっている、動きの基準となる位置。](https://ygms3208.github.io/machine-tools/glossary/machine-origin/)
- [**タッチプローブ**主軸に付けて工作物に触れさせ、その位置を測るセンサ。](https://ygms3208.github.io/machine-tools/glossary/touch-probe/)
- [**工具補正**工具ごとの長さや径、刃先の位置の違いを、NCに数値で登録して打ち消すこと。](https://ygms3208.github.io/machine-tools/glossary/tool-offset/)

## ワーク座標が出てくるページ

- [5軸マシニングセンタとは](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)ワーク座標の設定タッチプローブでワークの位置を測る。
- [5軸マシニングセンタの段取り・操作手順](https://ygms3208.github.io/machine-tools/5-axis-machining-center/training/)
- [NC旋盤とは](https://ygms3208.github.io/machine-tools/cnc-lathe/)ワーク座標の設定端面を基準にZ方向の原点を決める。
- [NC旋盤の段取り・操作手順](https://ygms3208.github.io/machine-tools/cnc-lathe/training/)補正ハンドル送りで刃物をワークに近づける、工具の補正値（X方向）を入力する、ワーク座標の原点（Z0）を決める、主軸の最高回転数を制限する
- [穴あけ・タップの不良の原因と対策](https://ygms3208.github.io/machine-tools/guide/defects-drilling/)まず疑う：センタドリルを使わない・入り口でドリルが滑る、または工具長・ワーク座標のずれ。
- [工作機械の学び方](https://ygms3208.github.io/machine-tools/guide/learning-path/)工具を回して削る機械。ATC、ワーク座標、3軸と5軸。…
- [Gコード・NCプログラムの基本](https://ygms3208.github.io/machine-tools/guide/nc-programming/)
- [段取り替えの短縮（SMED）](https://ygms3208.github.io/machine-tools/guide/setup-reduction/)ワーク座標は治具ごとに固定値として登録し、品種を替えても入れ直さない。
- [横形マシニングセンタとは](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)
- [横形マシニングセンタの段取り・操作手順](https://ygms3208.github.io/machine-tools/horizontal-machining-center/training/)
- [複合加工機とは](https://ygms3208.github.io/machine-tools/turn-mill/)
- [立形マシニングセンタとは](https://ygms3208.github.io/machine-tools/vertical-machining-center/)

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-work-coordinate)

---
出典：製造工程図鑑「ワーク座標とは」https://ygms3208.github.io/machine-tools/glossary/work-coordinate/（更新 None、CC BY-NC 4.0）
