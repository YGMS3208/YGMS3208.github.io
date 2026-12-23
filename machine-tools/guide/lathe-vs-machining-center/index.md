---
title: "旋盤とマシニングセンタの違い｜比較表と選び分けの目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/lathe-vs-machining-center/
description: "旋盤とマシニングセンタの最大の違いは、何を回すかである。旋盤はワーク（工作物）を回して丸い形を削り、マシニングセンタは工具を回して平面・穴・溝のある角形や箱形の部品を削る。丸い部品は旋盤、角い部品はマシニングセンタが基本である。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-02
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 旋盤とマシニングセンタの違い

旋盤とマシニングセンタの最大の違いは、何を回すかである。旋盤はワーク（工作物）を回して丸い形を削り、マシニングセンタは工具を回して平面・穴・溝のある角形や箱形の部品を削る。丸い部品は旋盤、角い部品はマシニングセンタが基本である。

[**NC旋盤**](https://ygms3208.github.io/machine-tools/cnc-lathe/)[**立形マシニングセンタ**](https://ygms3208.github.io/machine-tools/vertical-machining-center/)

## ひと目でわかる違い

| 比べる点 | 旋盤 | マシニングセンタ |
|---|---|---|
| 回転するもの | ワーク | 工具 |
| 得意な形 | 軸・円板・リングなどの回転体 | 箱形・板形など角のある部品 |
| 代表的な加工 | 外径・内径・端面・ねじ・溝の旋削 | 平面削り、穴あけ、ねじ立て、ポケット削り |
| 主な工具 | バイト（固定して使う刃物） | エンドミル、ドリル、正面フライス（回転させて使う刃物） |
| ワークの保持 | [チャック](https://ygms3208.github.io/machine-tools/components/chuck/)でつかんで回す | テーブル上の治具やバイスで固定する |
| 工具の交換 | [タレット](https://ygms3208.github.io/machine-tools/components/turret/)を割り出して切り替える | [ATC](https://ygms3208.github.io/machine-tools/components/atc/)で[主軸](https://ygms3208.github.io/machine-tools/components/spindle/)の工具を自動交換する |
| 自動車部品の例 | [変速機シャフト](https://ygms3208.github.io/parts/transmission-shaft/)、ハブベアリング、[ブレーキディスクロータ](https://ygms3208.github.io/parts/brake-rotor/) | [シリンダーヘッド](https://ygms3208.github.io/parts/cylinder-head/)、[トランスミッションケース](https://ygms3208.github.io/parts/transmission-case/)、[ステアリングナックル](https://ygms3208.github.io/parts/steering-knuckle/) |

## 回すのはワークか工具か

旋盤は、チャックでつかんだワークを主軸で回転させ、刃物台に固定したバイトを当てて削る。刃先が回転するワークの表面をなぞるため、断面が円になる形を効率よく作れる。工具の動きは、径方向（X軸）と軸方向（Z軸）の2軸が基本である。現在の量産で使われるのは、この2軸を[NC装置](https://ygms3208.github.io/machine-tools/components/cnc/)で制御する[NC旋盤](https://ygms3208.github.io/machine-tools/cnc-lathe/)が中心である。

マシニングセンタは、主軸に取り付けた工具を回転させ、テーブルに固定したワークに対して工具をX・Y・Zの3方向に動かして削る。工具の通り道に沿って平面や溝、輪郭ができ、ドリルを下ろせば穴があく。ATC（自動工具交換装置）で多数の工具を自動で取り替え、1回の取付けで多くの加工を続けられる点が、従来のフライス盤との大きな違いである。

## 得意な形状と精度

旋盤は、真円度（どれだけ真円に近いか）や同軸度（複数の円の中心がそろっているか）を出しやすい。ワーク自身が回転の中心になるため、外径と内径を同じ取付けのまま削れば、中心のずれが小さくなる。一方、平面に穴を何か所もあける、側面に溝を彫るといった加工は苦手である。

マシニングセンタは、穴の位置や、面同士の直角・平行など、位置関係の精度を出しやすい。複雑な輪郭や3次元の曲面も、工具の経路しだいで削れる。ただし、大きな円筒面を仕上げるには工具を円に沿って動かす必要があり、旋盤ほど効率よく真円を出すのは難しい。

## 中間にある機械

実際の部品には、丸い部分と角い部分が混ざっていることが多い。そこで、NC旋盤のタレットに回転工具を取り付けて穴あけや溝削りもできるようにした機械や、旋盤とマシニングセンタの機能を1台にまとめた[複合加工機](https://ygms3208.github.io/machine-tools/turn-mill/)がある。逆に、マシニングセンタのテーブルでワークを高速回転させ、旋削もできるようにした機械もある。

1台で両方を加工できれば、取付けの回数が減り、基準のずれも小さくなる。その代わり機械は高価になり、プログラムも複雑になる。量産では、旋削はNC旋盤、穴や面はマシニングセンタと工程を分けた方が、1台ごとの作業が単純になり、全体の効率がよい場合も多い。

## 自動車部品での使い分け

自動車部品では、部品の形に合わせて両方の機械が使い分けられている。変速機シャフト、ハブベアリング、ブレーキディスクロータのような回転体は、NC旋盤で外径・内径・端面を削り、必要に応じて焼入れ後に研削盤で仕上げる。シリンダーヘッド、トランスミッションケース、ステアリングナックルのような複雑な形の部品は、マシニングセンタで取付け面を削り、穴あけやねじ立てを行う。

1つの部品が両方の機械を通ることも多い。たとえば[変速機ギヤ](https://ygms3208.github.io/parts/transmission-gear/)は、歯を切る前のブランク（素形材）をNC旋盤で削ってから歯車加工機へ送る。[モータ・e-Axleハウジング](https://ygms3208.github.io/parts/e-axle-housing/)では、大きな円筒の内面を[立形旋盤](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)で削り、取付け穴や面をマシニングセンタで加工するという工程の組み方がある。

## 選び分けの目安

- 断面が円の部品（軸、フランジ、リング、円板）が中心なら、NC旋盤が第一候補である。
- 平面、穴、溝が中心の角形・箱形部品なら、マシニングセンタを選ぶ。
- 丸い部品に穴や平面を少し加える程度なら、回転工具付きのNC旋盤で工程をまとめられる。
- 丸と角の加工がどちらも多く、取付けを1回で済ませたい少量多品種なら、複合加工機を検討する。
- 大量生産では、1台に機能を詰め込むより、旋盤とマシニングセンタで工程を分ける方が効率的なこともある。

## ほかのガイド

- [工作機械の選び方 GUIDE](https://ygms3208.github.io/machine-tools/guide/)

- [立形と横形マシニングセンタの違い COMPARE](https://ygms3208.github.io/machine-tools/guide/vertical-vs-horizontal-mc/)

- [3軸と5軸マシニングセンタの違い COMPARE](https://ygms3208.github.io/machine-tools/guide/3-axis-vs-5-axis/)

- [汎用工作機械とNC工作機械の違い COMPARE](https://ygms3208.github.io/machine-tools/guide/nc-vs-conventional/)

- [工作機械の精度の見方 COMPARE](https://ygms3208.github.io/machine-tools/guide/machine-accuracy/)

---
出典：製造工程図鑑「旋盤とマシニングセンタの違い」https://ygms3208.github.io/machine-tools/guide/lathe-vs-machining-center/（更新 2026-10-19、CC BY-NC 4.0）
