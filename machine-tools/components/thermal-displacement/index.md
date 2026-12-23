---
title: "熱変位とは｜仕組み・種類と工作機械での役割｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/components/thermal-displacement/
description: "熱変位とは、工作機械の各部が熱で膨張・変形し、工具と工作物の相対位置がずれる現象である。加工寸法がばらつく大きな原因で、構造、NC装置による補正、運用の3つの面から対策する。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-02
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 熱変位

熱変位とは、工作機械の各部が熱で膨張・変形し、工具と工作物の相対位置がずれる現象である。加工寸法がばらつく大きな原因で、構造、NC装置による補正、運用の3つの面から対策する。

（図：熱変位の主な部位（模式図））

1. 1
**温度センサ**各部の温度を測り、NCが補正量を計算する
2. 2
**熱源（主軸・モータ）**回転による発熱で主軸頭が膨張する
3. 3
**主軸の伸び**Z方向の寸法がずれる
4. 4
**テーブル・工作物**環境温度の変化でも伸び縮みする
5. 5
**コラムの傾き**前後の温度差で構造が反る（誇張して表示）

## なぜ起きるか（熱源）

金属は温度が上がると伸びる。鋼や鋳鉄では、目安として長さ1mあたり1℃で約0.01mm伸びるため、µm単位の精度を求める加工では、わずかな温度変化でも寸法が外れる。熱源は機械の内部と外部に分かれる。内部の熱源は、[主軸軸受](https://ygms3208.github.io/machine-tools/components/spindle/)やビルトインモータ、[ボールねじ](https://ygms3208.github.io/machine-tools/components/ball-screw/)とナット、[サーボモータ](https://ygms3208.github.io/machine-tools/components/servo-motor/)、油圧装置、そして切削熱を持った切りくずと[クーラント](https://ygms3208.github.io/machine-tools/components/coolant/)である。外部の熱源は、室温の変化、日射、空調の風、近くの炉や機械からの熱などである。

温度が均一に上がれば変位は単純だが、実際には場所によって温度差が生じるため、伸びるだけでなく反りや傾きが起きる。また熱は時間をかけて伝わるため、運転開始直後や休憩後の再開、回転数の変更のたびに変位が変化する。量産では、始業直後や昼休み明けに加工寸法がずれ、連続運転で落ち着くという形で現れやすい。

## 種類と特徴

| 種類 | 特徴 | 主な発生箇所 |
|---|---|---|
| [主軸](https://ygms3208.github.io/machine-tools/components/spindle/)の伸び | 軸受とモータの発熱で、主軸と主軸頭が軸方向に伸びる | マシニングセンタのZ方向、[NC旋盤](https://ygms3208.github.io/machine-tools/cnc-lathe/)の主軸台 |
| コラムの傾き | 前後の温度差でコラムが反り、主軸が傾く | C形構造の[立形マシニングセンタ](https://ygms3208.github.io/machine-tools/vertical-machining-center/) |
| 送り軸の伸び | ボールねじが摩擦熱で伸び、位置決め誤差になる | セミクローズドループ制御の送り軸 |
| [ベッド](https://ygms3208.github.io/machine-tools/components/bed/)の反り | 切りくずやクーラントの熱で、上下に温度差ができる | NC旋盤、大形機のベッド |
| 環境による変位 | 室温の変化で機械全体がゆっくり変形する | [門形マシニングセンタ](https://ygms3208.github.io/machine-tools/double-column-machining-center/)、研削盤 |

## 構造での対策

熱源を機械本体から離すため、油圧装置や制御盤を外に置き、主軸にベルト駆動を選ぶ方法がある。熱対称構造で伸びを左右均等にし、主軸の位置をずらさない。主軸のハウジングには冷却油を循環させ、その温度を機械本体の温度に合わせて制御する。ボールねじは中空にして冷却油を通すか、あらかじめ引っ張って取り付けるプリテンションで伸びを吸収する。送り軸にリニアスケールを使うフルクローズドループ制御にすれば、ボールねじの伸びの影響を受けにくい。切りくずとクーラントを素早く機外へ出し、熱を持ち込ませない機内の形状も対策の一つである。

## NCによる補正

温度センサによる補正では、主軸頭、コラム、ベッド、室内などに温度センサを付け、事前の試験で求めた温度と変位の関係から変位量を推定し、[NC装置](https://ygms3208.github.io/machine-tools/components/cnc/)が座標をずらして打ち消す。主軸回転数や運転の履歴から発熱を推定する方式もある。計測による補正では、機内に置いた基準や[タッチプローブ](https://ygms3208.github.io/machine-tools/automation/in-process-gauging/)（接触式の測定器）、工具長測定器で実際のずれを測り、補正値を更新する。推定だけでは表しきれない変化を計測で定期的に修正すると、効果が高まる。研削盤では、加工中の寸法を直接測るインプロセスゲージで、熱変位を含めた寸法のずれを補いながら仕上げる。

## 現場でできる対策（暖機・環境温度）

- 始業時や長い休止の後は、主軸と送り軸を実加工に近い条件で動かす暖機運転を行い、温度が安定してから加工する。
- 空調で室温の変化を小さくし、空調の吹出し口の風、日射、出入口の外気が機械に直接当たらない配置にする。
- クーラントは冷却装置で液温を一定に保つ。
- 短い休止では主軸を低速で回し続け、機械が冷えすぎないようにする。
- 回転数や加工内容を変えた直後は寸法を確認し、抜取り測定の結果で補正値を見直す。
- 切りくずを機内にためず、こまめに排出する。

## 参考

- JIS B 6190-3:2023 工作機械試験方法通則－第3部：熱変形試験

## 熱変位が使われる主な機種

- [NC旋盤 NC旋盤とは、チャックでつかんだ工作物を主軸で回転させ、刃物台の工具をNC装置の指令で径方向と軸方向に動かして、外径・内径・端面・溝・ねじな…](https://ygms3208.github.io/machine-tools/cnc-lathe/)

- [複合加工機 複合加工機とは、工作物を回して削る旋削と、工具を回して削るミーリング・穴あけを1台で行える工作機械である。旋削主体の機種では、旋削主軸に加え…](https://ygms3208.github.io/machine-tools/turn-mill/)

- [主軸移動形自動旋盤 主軸移動形自動旋盤とは、棒材をつかんだ主軸が軸方向に動いて材料を送り出し、ガイドブッシュで支えたすぐ近くの位置で工具が削っていく自動旋盤であ…](https://ygms3208.github.io/machine-tools/swiss-type-lathe/)

- [立形マシニングセンタ 立形マシニングセンタとは、主軸を垂直に置き、ATCで工具を自動で交換しながら、テーブルに固定した工作物を上から回転工具で削る工作機械である。…](https://ygms3208.github.io/machine-tools/vertical-machining-center/)

- [5軸マシニングセンタ 5軸マシニングセンタとは、X・Y・Zの直線3軸に2つの回転軸を加え、工具と工作物の向きを変えながら回転工具で削る工作機械である。曲面や多くの…](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

- [門形マシニングセンタ 門形マシニングセンタとは、ベッドの両側に立てた2本のコラムに横けた（クロスレール）を渡した門形の構造を持ち、大きく重い工作物を上から回転工具…](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

[円筒研削盤](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)[平面研削盤](https://ygms3208.github.io/machine-tools/surface-grinder/)[ホブ盤](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)

---
出典：製造工程図鑑「熱変位」https://ygms3208.github.io/machine-tools/components/thermal-displacement/（更新 2026-10-19、CC BY-NC 4.0）
