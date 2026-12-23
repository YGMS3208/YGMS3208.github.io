---
title: "立形と横形マシニングセンタの違い｜比較表と選び分けの目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/vertical-vs-horizontal-mc/
description: "立形と横形マシニングセンタの違いは主軸の向きである。主軸が垂直な立形マシニングセンタは上から削り、段取りしやすく導入しやすい。主軸が水平な横形マシニングセンタは割出しテーブルで複数の面を続けて削れ、切りくずが落ちやすく…"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-02
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 立形と横形マシニングセンタの違い

立形と横形マシニングセンタの違いは主軸の向きである。主軸が垂直な立形マシニングセンタは上から削り、段取りしやすく導入しやすい。主軸が水平な横形マシニングセンタは割出しテーブルで複数の面を続けて削れ、切りくずが落ちやすく、量産や自動化に向く。

[**立形マシニングセンタ**](https://ygms3208.github.io/machine-tools/vertical-machining-center/)[**横形マシニングセンタ**](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)

## ひと目でわかる違い

| 比べる点 | 立形マシニングセンタ | 横形マシニングセンタ |
|---|---|---|
| [主軸](https://ygms3208.github.io/machine-tools/components/spindle/)の向き | 垂直（上から下へ削る） | 水平（横から削る） |
| テーブル | 水平の固定テーブルが基本 | 向きを変えられる割出しテーブルが基本 |
| 1回の取付けで削れる面 | 基本は上面の1面 | テーブルを回して側面の4面など |
| 切りくずの排出 | ワークの上にたまりやすい | 下へ落ちやすい |
| 自動化 | [ロボット](https://ygms3208.github.io/machine-tools/automation/robot-loading/)や後付けのパレット装置で対応 | [パレットチェンジャ](https://ygms3208.github.io/machine-tools/automation/pallet-changer/)（[APC](https://ygms3208.github.io/machine-tools/automation/pallet-changer/)）付きが一般的 |
| 設置面積・価格 | 比較的小さく、導入しやすい | 大きく、高価になりやすい |
| 得意なワーク | 板物、小型の金型、比較的単純な部品 | 箱物、多面に加工がある部品 |

## 主軸の向きが生む違い

[立形マシニングセンタ](https://ygms3208.github.io/machine-tools/vertical-machining-center/)では、主軸が上にあり、工具が真下を向く。ワーク（工作物）はテーブルの上に寝かせて固定し、上面を削る。作業者は機械の前から加工面を直接見られるため、ワークの取付けや工具の位置合わせ、試し削りがしやすい。構造が比較的簡単で、設置面積も小さく済む。

[横形マシニングセンタ](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)では、主軸が水平に置かれ、工具が横を向く。テーブルは角度を割り出せる回転テーブルになっていることが多く、テーブルを回すと、ワークの前後左右の面を1回の取付けで順に削れる。立形で同じ加工をするには、ワークを付け替えるか、回転テーブルを追加する必要がある。

## 切りくずと精度への影響

立形では、削った切りくずがワークの上面や穴の中にたまりやすい。たまった切りくずを再び削ると工具の寿命が縮み、加工面を傷つけることもある。深いポケットや穴の多い加工では、[クーラント](https://ygms3208.github.io/machine-tools/components/coolant/)やエアで切りくずを流す工夫が必要になる。

横形では加工面が垂直になるため、切りくずは重力で下へ落ちる。切りくずが機内にとどまりにくく、熱がこもりにくい点は、長時間の連続運転で寸法を安定させるうえでも有利である。

また、横形で複数の面を同じ取付けのまま削ると、面と面の位置関係（穴の同軸度や面の直角度）がそろいやすい。[トランスミッションケース](https://ygms3208.github.io/parts/transmission-case/)のように、両側の壁にある軸受の穴の中心をそろえる必要がある部品で、この利点が生きる。

## 自動化との相性

横形マシニングセンタは、テーブルの前にパレットチェンジャ（APC）を置きやすく、2枚のパレットを入れ換えて段取り時間を加工時間の裏に隠すのが一般的である。複数の機械とパレットストッカをつなげば、多品種を自動で流す[FMS](https://ygms3208.github.io/machine-tools/automation/fms-cell/)（フレキシブル生産システム）も組める。[シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)、[シリンダーヘッド](https://ygms3208.github.io/parts/cylinder-head/)、[モータ・e-Axleハウジング](https://ygms3208.github.io/parts/e-axle-housing/)などの量産ラインで横形が多く使われるのは、このためである。

立形でも、ロボットによるワーク着脱や、後から付けるパレット装置で自動化はできる。ただし、上から作業する構造のため、ワークの出し入れの経路や切りくずの処理に工夫が要る。

## 導入費用と設置条件

同じくらいの大きさのワークを扱う場合、横形は立形より機械の価格が高く、設置面積も大きくなりやすい。割出しテーブルやAPCを持ち、水平な主軸を支える構造が必要になるためである。立形は機種の数が多く、小型から大型まで選びやすい。

ただし、比較は機械1台の価格だけでは決まらない。横形1台で済む加工を立形で行うと、取付けの回数が増えて段取りの人手がかかり、治具も面ごとに必要になる。生産量が多いほど、1個あたりの加工時間と人手の差が大きく効いてくる。導入費用は、必要な治具や自動化装置、作業者の手間まで含めて比べるとよい。

## 選び分けの目安

- 上面の加工が中心の板物、小型の金型、治具部品なら、立形マシニングセンタで足りることが多い。
- 4面以上に穴や面がある箱物で、面同士の位置関係が重要なら、横形マシニングセンタが向く。
- 試作や少量生産で、段取りのしやすさや導入費用を重視するなら立形を検討する。
- 量産や長時間の無人運転を前提にするなら、APCを付けやすい横形が有利である。
- 切りくずが多く出る鋳物の加工や深い穴の加工では、切りくずの排出性も比べる。
- 斜めの面や曲面が多い部品は、[5軸マシニングセンタ](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)も候補に入れる。

## ほかのガイド

- [工作機械の選び方 GUIDE](https://ygms3208.github.io/machine-tools/guide/)

- [旋盤とマシニングセンタの違い COMPARE](https://ygms3208.github.io/machine-tools/guide/lathe-vs-machining-center/)

- [3軸と5軸マシニングセンタの違い COMPARE](https://ygms3208.github.io/machine-tools/guide/3-axis-vs-5-axis/)

- [汎用工作機械とNC工作機械の違い COMPARE](https://ygms3208.github.io/machine-tools/guide/nc-vs-conventional/)

- [工作機械の精度の見方 COMPARE](https://ygms3208.github.io/machine-tools/guide/machine-accuracy/)

---
出典：製造工程図鑑「立形と横形マシニングセンタの違い」https://ygms3208.github.io/machine-tools/guide/vertical-vs-horizontal-mc/（更新 2026-10-19、CC BY-NC 4.0）
