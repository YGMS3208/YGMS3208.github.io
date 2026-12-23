---
title: "試運転とは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/dry-run/
description: "実際に削る前に、工具を浮かせるなどして動きだけを確かめる運転。方法は3つあり、区別して使う。エアカット：ワーク座標（G54のZや外部ワーク座標）をZ+方向にずらし、空中で実際の速さで動かす。ドライラン：プログラムの送り速度を、操作盤で決…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
NC・プログラム・段取り

# 試運転とは

しうんてんDry run / prove-out

実際に削る前に、工具を浮かせるなどして動きだけを確かめる運転。

## 試運転の仕組みと実務のポイント

方法は3つあり、区別して使う。

（図：試運転（ドライラン）は、実際に削る前に、工具を工作物から浮かせたり、工作物を外したりして、動きだけを確かめる運転。座標の入れ間違い、工具の順番、治具との干渉を、ぶつける前に見つける。）

エアカット：ワーク座標（G54のZや外部ワーク座標）をZ+方向にずらし、空中で実際の速さで動かす。

ドライラン：プログラムの送り速度を、操作盤で決めた一定の速さに置き換える機能。

マシンロック：軸を動かさず、NCの中だけで座標を進めてプログラムの文法や軌跡を確かめる。研削盤では、砥石を交換したときや作業開始前に、空転させて異常がないか確かめる試運転が法令で定められている。

別名・言い換え：ドライラン・空運転

## 関連する用語

- [**シングルブロック**プログラムを1行ずつ実行し、行ごとに止める運転モード。](https://ygms3208.github.io/machine-tools/glossary/single-block/)
- [**オーバライド**プログラムの速さを、操作盤のダイヤルで一時的に上げ下げする機能。](https://ygms3208.github.io/machine-tools/glossary/override/)
- [**砥石の試運転**砥石を使う前に空転させ、割れなどの異常がないか確かめること。](https://ygms3208.github.io/machine-tools/glossary/wheel-trial-run/)

## 試運転が出てくるページ

- [5軸マシニングセンタの段取り・操作手順](https://ygms3208.github.io/machine-tools/5-axis-machining-center/training/)
- [放電加工機の段取り・操作手順](https://ygms3208.github.io/machine-tools/edm/training/)加工の前に、プログラムの範囲を放電させずに動かして（ドライラン）干渉を確かめる。
- [ホブ盤の段取り・操作手順](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/training/)始業時にコンベヤを空運転して、詰まりがないかを見る。
- [汎用工作機械とNC工作機械の違い](https://ygms3208.github.io/machine-tools/guide/nc-vs-conventional/)作ったプログラムは、画面上の描画や、ワークを削らずに動かす空運転で確かめてから実際に削る。
- [立形旋盤の段取り・操作手順](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/training/)ドライラン（プログラムの送り速度の代わりに、別に決めた速い送りで動かす機能）は、ワークを載せずに動きを確かめるときのもの。

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-dry-run)

---
出典：製造工程図鑑「試運転とは」https://ygms3208.github.io/machine-tools/glossary/dry-run/（更新 None、CC BY-NC 4.0）
