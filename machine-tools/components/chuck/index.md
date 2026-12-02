---
title: "チャックとワーク保持とは｜仕組み・種類と工作機械での役割｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/components/chuck/
description: "チャックとは、旋盤などの主軸先端に取り付け、爪で工作物をつかんで主軸とともに回転させる保持具である。ワーク保持にはチャックのほか、コレット、治具、センタなどの方式があり、加工精度を大きく左右する。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-02
updated: 2026-11-29
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# チャックとワーク保持

チャックとは、旋盤などの主軸先端に取り付け、爪で工作物をつかんで主軸とともに回転させる保持具である。ワーク保持にはチャックのほか、コレット、治具、センタなどの方式があり、加工精度を大きく左右する。

（図：チャックとワーク保持の主な部位（模式図））

1. 1
**チャック本体**主軸の先端に取り付ける
2. 2
**油圧シリンダ**ドローチューブを引いて爪を閉じる
3. 3
**マスタージョー**本体の溝を半径方向に動く
4. 4
**生爪（トップジョー）**工作物に合わせて削って使う柔らかい爪
5. 5
**工作物**爪で外径をつかむ

## 仕組み

[NC旋盤](https://ygms3208.github.io/machine-tools/cnc-lathe/)で一般的なパワーチャックは、[主軸](https://ygms3208.github.io/machine-tools/components/spindle/)後端の油圧シリンダが中空の主軸を通るドローチューブを引き、くさびやレバーで3つの爪を半径方向に同時に動かす。爪がそろって動くため、工作物の中心が自動で主軸中心に合う。爪には焼入れした硬爪と、軟らかい鋼の生爪がある。生爪は機械に付けたまま工作物の形に合わせて削れるため、振れを小さくできる。把持力は油圧シリンダの圧力で調整するが、外径をつかむ場合は、高速回転の遠心力で爪が外へ引かれて把持力が下がる。

コレットは、すり割りを入れたスリーブをテーパで締めて、棒材を全周から均一につかむ。治具は、マシニングセンタで工作物を基準面や基準穴で位置決めし、油圧クランプなどで固定する。位置決めでは、3方向の移動と3方向の回転の6つの自由度を過不足なく拘束するのが基本である。センタは、軸の両端に開けたセンタ穴を円すい形のセンタで支える方式で、回転は端面ドライバなどで伝える。このほか、薄い板ばねのたわみを使って変形を抑えながらつかむダイヤフラムチャックは、[歯車研削盤](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)や[内面研削盤](https://ygms3208.github.io/machine-tools/internal-grinder/)で歯車を保持するときに使われる。

## 種類と特徴

| 種類 | 特徴 | 主な用途 |
|---|---|---|
| パワーチャック | 油圧で爪を自動開閉し、ローダや[ロボット](https://ygms3208.github.io/machine-tools/automation/robot-loading/)と組み合わせやすい | NC旋盤の量産加工 |
| スクロールチャック | うず巻き状のねじで爪を同時に動かす手動式 | 単品・少量の旋削 |
| コレットチャック | 全周を均一につかみ振れが小さいが、つかめる径の範囲は狭い | [主軸移動形自動旋盤](https://ygms3208.github.io/machine-tools/swiss-type-lathe/)、棒材の加工 |
| 油圧クランプ治具 | 基準で位置決めし、複数か所を同時に締める | [横形マシニングセンタ](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)での[シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)、[トランスミッションケース](https://ygms3208.github.io/parts/transmission-case/) |
| センタと端面ドライバ | 両端を支えるため同軸度が出やすい | [円筒研削盤](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)での[クランクシャフト](https://ygms3208.github.io/parts/crankshaft/)、[変速機シャフト](https://ygms3208.github.io/parts/transmission-shaft/) |
| マグネットチャック | 磁力で工作物を吸着する | [平面研削盤](https://ygms3208.github.io/machine-tools/surface-grinder/) |

## 工作機械での役割と精度への影響

保持の繰返し精度と、つかんだことによる変形が、真円度や同軸度に直結する。マシニングセンタの治具では、位置決めの基準を前工程とそろえることが穴位置の精度を保つ基本で、シリンダーブロックやトランスミッションケースでは、最初に基準面と基準穴を加工して以降の工程の基準にする。薄肉のアルミ部品は把持力でたわみ、加工後に外すと元に戻って真円度が悪化する。そのため、[モータ・e-Axleハウジング](https://ygms3208.github.io/parts/e-axle-housing/)や[アルミホイール](https://ygms3208.github.io/parts/aluminum-wheel/)の旋削では、把持力を調整したり、つかむ点を増やして力を分散させたりする。[ブレーキディスクロータ](https://ygms3208.github.io/parts/brake-rotor/)やハブベアリングの量産旋削では、2工程目で1工程目の加工面をつかみ、表裏の同軸度を確保する。自動化ラインでは、工作物が正しく着座したかをエアの流れで確かめ、着座不良による不良品を防ぐ。

## 点検・保守とトラブルの兆候

- 把持力を専用の測定器で定期的に測る。爪の摺動部の給脂不足は、把持力低下の主な原因である。
- 切りくずやスラッジ（細かい削りかすの泥）が入ると爪の動きが重くなるため、定期的に分解清掃する。
- チャックごとに決められた許容回転数を超えて使わない。
- 治具の位置決めピンや着座面の摩耗、クランプの押付け力も定期的に確認する。
- 生爪を成形するときは、実加工と同じ把持圧と把持径で削る。
- 油圧の低下や、回転部に油を送るロータリージョイントからの漏れは、把持力不足の兆候である。

## 参考

- JIS B 6151:2015 スクロールチャック

詳しく：[ワーク保持と治具の基本](https://ygms3208.github.io/machine-tools/guide/workholding/)／[油圧・空圧ユニット](https://ygms3208.github.io/machine-tools/guide/hydraulics/)

## チャックとワーク保持が使われる主な機種

- [NC旋盤 NC旋盤とは、チャックでつかんだ工作物を主軸で回転させ、刃物台の工具をNC装置の指令で径方向と軸方向に動かして、外径・内径・端面・溝・ねじな…](https://ygms3208.github.io/machine-tools/cnc-lathe/)

- [立形旋盤 立形旋盤とは、主軸を垂直に置き、水平に回転するテーブル上に工作物を載せて回し、上方の刃物台の工具で外径・内径・端面を削る工作機械である。大径…](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)

- [複合加工機 複合加工機とは、工作物を回して削る旋削と、工具を回して削るミーリング・穴あけを1台で行える工作機械である。旋削主体の機種では、旋削主軸に加え…](https://ygms3208.github.io/machine-tools/turn-mill/)

- [主軸移動形自動旋盤 主軸移動形自動旋盤とは、棒材をつかんだ主軸が軸方向に動いて材料を送り出し、ガイドブッシュで支えたすぐ近くの位置で工具が削っていく自動旋盤であ…](https://ygms3208.github.io/machine-tools/swiss-type-lathe/)

- [円筒研削盤 円筒研削盤とは、センタで支えたりチャックでつかんだりして回転させた工作物に、高速で回る砥石を押し当て、軸の外径や端面をμm単位の寸法精度と滑…](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

- [内面研削盤 内面研削盤とは、チャックなどで保持して回転させた工作物の穴に、穴より小さな砥石を差し込んで高速回転させ、穴の内周面や奥の端面を高い寸法精度と…](https://ygms3208.github.io/machine-tools/internal-grinder/)

[平面研削盤](https://ygms3208.github.io/machine-tools/surface-grinder/)[センタレス研削盤](https://ygms3208.github.io/machine-tools/centerless-grinder/)

---
出典：製造工程図鑑「チャックとワーク保持」https://ygms3208.github.io/machine-tools/components/chuck/（更新 2026-11-29、CC BY-NC 4.0）
