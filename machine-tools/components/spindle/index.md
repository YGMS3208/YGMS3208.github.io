---
title: "主軸（スピンドル）とは｜仕組み・種類と工作機械での役割｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/components/spindle/
description: "主軸とは、工具または工作物を取り付けて回転させ、切削や研削に必要な回転と動力を与える工作機械の中心的な回転軸である。主軸軸受で支えられ、ベルトや内蔵したモータで駆動される。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-02
updated: 2026-11-28
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 主軸（スピンドル）

主軸とは、工具または工作物を取り付けて回転させ、切削や研削に必要な回転と動力を与える工作機械の中心的な回転軸である。主軸軸受で支えられ、ベルトや内蔵したモータで駆動される。

（図：主軸（スピンドル）の主な部位（模式図））

1. 1
**ステータ**ビルトインモータの固定子（巻線）
2. 2
**主軸（シャフト）**工具や工作物を取り付けて回す軸
3. 3
**ハウジング**軸受とモータを収める外筒（切断して表示）
4. 4
**主軸軸受（後側）**熱による伸びを逃がす側の軸受
5. 5
**ロータ**主軸と一体で回るモータの回転子
6. 6
**主軸軸受（前側）**アンギュラ玉軸受を組み合わせ、予圧をかけて剛性を出す
7. 7
**主軸テーパ**ツールホルダを引き込んで固定する
8. 8
**工具**ツールホルダに保持された切削工具

## 仕組み

主軸は中空の鋼製の軸で、先端に工具や工作物を取り付けるテーパ穴やフランジ（主軸端）を持つ。マシニングセンタでは工具を、[NC旋盤](https://ygms3208.github.io/machine-tools/cnc-lathe/)では[チャック](https://ygms3208.github.io/machine-tools/components/chuck/)でつかんだ工作物を回す。マシニングセンタの主軸内部には、[ツールホルダ](https://ygms3208.github.io/machine-tools/components/tool-holder/)を引き込んで固定するドローバーと皿ばねが組み込まれ、工具を外すときは油圧や空圧のシリンダでドローバーを押して解放する。

駆動方式には、主軸の外に置いたモータからベルトやギヤで回転を伝える方式と、モータの回転子（ロータ）を主軸に直接組み込んだビルトインモータ主軸がある。前者はモータの熱が主軸に伝わりにくい。後者は伝達部品がなく高速回転と急な加減速に向くが、発熱が主軸に直接伝わるため冷却が欠かせない。

主軸軸受には、軸に直角な力と軸方向の力を同時に受けるアンギュラ玉軸受や、径方向の剛性が高い円筒ころ軸受が使われる。軸受には予圧（あらかじめ与える押付け力）をかけて内部すき間をなくし、剛性と回転精度を高める。予圧量を固定する定位置予圧は剛性重視、ばねで一定の力をかける定圧予圧は高速向きで、予圧が大きいほど発熱は増える。潤滑はグリース封入と、微量の油を圧縮空気で送るオイルエアが代表的で、高速になるほど油を少量ずつ正確に送る方式が選ばれる。

## 種類と特徴

| 種類 | 特徴 | 主な用途 |
|---|---|---|
| ベルト駆動主軸 | モータの熱が伝わりにくく、保守しやすい | 汎用の[立形マシニングセンタ](https://ygms3208.github.io/machine-tools/vertical-machining-center/)、NC旋盤 |
| ギヤ駆動主軸 | 歯車で減速し、低速で大きなトルクを出す | 重切削の[横形マシニングセンタ](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)、[立形旋盤](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/) |
| ビルトインモータ主軸 | 高速・高加減速で振動が少ない。冷却が必要 | 高速仕様のマシニングセンタ、[5軸マシニングセンタ](https://ygms3208.github.io/machine-tools/5-axis-machining-center/) |
| アンギュラ玉軸受 | 組み合わせて予圧をかけ、高速回転に対応する | マシニングセンタの主軸前部 |
| 円筒ころ軸受 | 径方向の剛性が高く、重切削に強い | NC旋盤の主軸、主軸の後部支持 |
| 静圧軸受 | 油や空気の膜で非接触に支え、回転精度が極めて高い | 研削盤の砥石軸、超精密加工機 |

## 工作機械での役割と精度への影響

主軸の回転振れ（回転中心のぶれ）は、穴径の拡大や面粗さの悪化として現れる。主軸の剛性はびびり振動（加工中に起きる自励振動）の起こりにくさを決め、重切削の能率を左右する。目安として、汎用のマシニングセンタの主軸回転数は1万〜1万5千min⁻¹程度で、高速仕様では2万min⁻¹を超えるものもある。高速主軸はアルミ製の[シリンダーヘッド](https://ygms3208.github.io/parts/cylinder-head/)や[トランスミッションケース](https://ygms3208.github.io/parts/transmission-case/)の加工に、低速で高トルクの主軸は鋼の[ステアリングナックル](https://ygms3208.github.io/parts/steering-knuckle/)や鋳鉄の[デフケース](https://ygms3208.github.io/parts/differential-case/)の重切削に使われる。[内面研削盤](https://ygms3208.github.io/machine-tools/internal-grinder/)の主軸では、小径の砥石で必要な周速を得るため、さらに高い回転数が求められる。主軸の発熱による伸びは[熱変位](https://ygms3208.github.io/machine-tools/components/thermal-displacement/)の主な原因の一つで、Z方向の寸法ばらつきにつながる。

## 点検・保守とトラブルの兆候

- 暖機後にテストバーとダイヤルゲージで主軸の振れを測り、過去の記録と比べる。
- 異音・振動の増加や、同じ回転数での温度上昇の変化は、主軸軸受の損傷や潤滑不良の兆候である。
- オイルエア潤滑では油量とエア圧の警報、配管の詰まりを確認する。補給を想定していないグリース封入の軸受に追加で給脂すると、量が多すぎて発熱の原因になる。長く止めた後や軸受を交換した後は、回転数を段階的に上げるならし運転（各段10〜15分程度、メーカーの手順に従う）をしてから使う。
- 工具の把持力を専用の測定器で確認する。皿ばねの疲労で把持力が下がると、びびりや工具の抜けにつながる。
- 衝突後は振れ・異音・温度を必ず確認する。軸受の軌道に圧痕（へこみ）が残ると精度は戻らない。

## 参考

- JIS B 1514-1:2017 転がり軸受－製品の幾何特性仕様（GPS）及び公差値－第1部：ラジアル軸受
- JIS B 1518:2013 転がり軸受－動定格荷重及び定格寿命

## 主軸（スピンドル）が使われる主な機種

- [NC旋盤 NC旋盤とは、チャックでつかんだ工作物を主軸で回転させ、刃物台の工具をNC装置の指令で径方向と軸方向に動かして、外径・内径・端面・溝・ねじな…](https://ygms3208.github.io/machine-tools/cnc-lathe/)

- [立形旋盤 立形旋盤とは、主軸を垂直に置き、水平に回転するテーブル上に工作物を載せて回し、上方の刃物台の工具で外径・内径・端面を削る工作機械である。大径…](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)

- [複合加工機 複合加工機とは、工作物を回して削る旋削と、工具を回して削るミーリング・穴あけを1台で行える工作機械である。旋削主体の機種では、旋削主軸に加え…](https://ygms3208.github.io/machine-tools/turn-mill/)

- [主軸移動形自動旋盤 主軸移動形自動旋盤とは、棒材をつかんだ主軸が軸方向に動いて材料を送り出し、ガイドブッシュで支えたすぐ近くの位置で工具が削っていく自動旋盤であ…](https://ygms3208.github.io/machine-tools/swiss-type-lathe/)

- [立形マシニングセンタ 立形マシニングセンタとは、主軸を垂直に置き、ATCで工具を自動で交換しながら、テーブルに固定した工作物を上から回転工具で削る工作機械である。…](https://ygms3208.github.io/machine-tools/vertical-machining-center/)

- [横形マシニングセンタ 横形マシニングセンタとは、主軸を水平に置き、工作物を載せたテーブルを回して割り出しながら、ATCで持ち替えた回転工具で複数の側面を削る工作機…](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)

[5軸マシニングセンタ](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)[門形マシニングセンタ](https://ygms3208.github.io/machine-tools/double-column-machining-center/)[円筒研削盤](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)[内面研削盤](https://ygms3208.github.io/machine-tools/internal-grinder/)[平面研削盤](https://ygms3208.github.io/machine-tools/surface-grinder/)[センタレス研削盤](https://ygms3208.github.io/machine-tools/centerless-grinder/)[ホブ盤](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)[歯車研削盤](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)[ギヤスカイビング盤](https://ygms3208.github.io/machine-tools/gear-skiving-machine/)[専用機・トランスファーマシン](https://ygms3208.github.io/machine-tools/transfer-machine/)

---
出典：製造工程図鑑「主軸（スピンドル）」https://ygms3208.github.io/machine-tools/components/spindle/（更新 2026-11-28、CC BY-NC 4.0）
