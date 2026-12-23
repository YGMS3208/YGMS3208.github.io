---
title: "早送りとは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/rapid-traverse/
description: "削らないときに、工具やテーブルを最高速で移動させる動き。最近の機械では毎分数十mに達する。サイクルタイムを短くする一方、位置を間違えたときの衝突の被害も大きい。G00では各軸が別々の速さで動き、直線にならない機種もあるため、障害物を避け…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
NC・プログラム・段取り

# 早送りとは

はやおくりRapid traverse

削らないときに、工具やテーブルを最高速で移動させる動き。

## 早送りの仕組みと実務のポイント

最近の機械では毎分数十mに達する。

（図：早送りは、削らないときに工具やテーブルを最高速で移動させる動き（G00）。今の機械では 30〜60 m/min 程度（目安）。速いぶん、座標を間違えると一瞬でぶつかるので、試運転では早送りのオーバライドを下げる。）

サイクルタイムを短くする一方、位置を間違えたときの衝突の被害も大きい。G00では各軸が別々の速さで動き、直線にならない機種もあるため、障害物を避ける経路を考えて指令する。

## 関連する用語

- [**オーバライド**プログラムの速さを、操作盤のダイヤルで一時的に上げ下げする機能。](https://ygms3208.github.io/machine-tools/glossary/override/)
- [**サイクルタイム**1個の加工にかかる時間。](https://ygms3208.github.io/machine-tools/glossary/cycle-time/)

## 早送りが出てくるページ

- [5軸マシニングセンタとは](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)早送りを落とし、回転軸の動き始めと戻りで当たらないかを目で確かめる。
- [5軸マシニングセンタの段取り・操作手順](https://ygms3208.github.io/machine-tools/5-axis-machining-center/training/)新しいプログラムは、シミュレーションで干渉を確かめ、初回はシングルブロックと早送りオーバーライドを下げて流す。
- [NC旋盤とは](https://ygms3208.github.io/machine-tools/cnc-lathe/)
- [NC旋盤の段取り・操作手順](https://ygms3208.github.io/machine-tools/cnc-lathe/training/)
- [リニアガイドとは](https://ygms3208.github.io/machine-tools/components/linear-guide/)摩擦が小さいため、目安として毎分数十mの早送りと高い加減速ができ、アルミ製のシリンダーヘッドやトランスミッションケースを加工する量産ラインのサイクルタイム短縮に役立つ。
- [円筒研削盤の段取り・操作手順](https://ygms3208.github.io/machine-tools/cylindrical-grinder/training/)古い値のままだと、NC装置は外周がまだ遠いと思い込み、早送りで工作物に突っ込む。
- [門形マシニングセンタの段取り・操作手順](https://ygms3208.github.io/machine-tools/double-column-machining-center/training/)クロスレールを下げてラムを短くするのが基本だが、工具交換や早送りで工具がクランプやワークの上を通る高さを確かめておく。
- [ギヤスカイビング盤の段取り・操作手順](https://ygms3208.github.io/machine-tools/gear-skiving-machine/training/)
- [CAMと工具経路の種類](https://ygms3208.github.io/machine-tools/guide/cam-toolpaths/)
- [研削条件と砥石の選び方](https://ygms3208.github.io/machine-tools/guide/grinding-conditions/)
- [すべり案内とリニアガイドの違い](https://ygms3208.github.io/machine-tools/guide/guideways/)
- [ミーリング付き立旋盤の仕様の決め方](https://ygms3208.github.io/machine-tools/guide/meeting-vertical-lathe/)

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-rapid-traverse)

---
出典：製造工程図鑑「早送りとは」https://ygms3208.github.io/machine-tools/glossary/rapid-traverse/（更新 None、CC BY-NC 4.0）
