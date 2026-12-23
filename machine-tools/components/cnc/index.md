---
title: "NC装置とは｜仕組み・種類と工作機械での役割｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/components/cnc/
description: "NC装置とは、加工プログラムを読み取り、工具や工作物の位置・送り速度・主軸回転数などを数値で指令して工作機械を自動で動かす制御装置である。現在はコンピュータを内蔵したCNCが主流である。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-02
updated: 2026-11-28
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# NC装置

NC装置とは、加工プログラムを読み取り、工具や工作物の位置・送り速度・主軸回転数などを数値で指令して工作機械を自動で動かす制御装置である。現在はコンピュータを内蔵したCNCが主流である。

（図：NC装置の主な部位（模式図））

1. 1
**表示画面**プログラム・座標・負荷などを表示する
2. 2
**運転ボタン**自動運転の起動・停止、モード切替
3. 3
**操作キー**プログラムの入力・編集をする
4. 4
**オーバライド**送り速度や主軸回転を運転中に調整する
5. 5
**手動パルス発生器**ハンドルを回して軸を少しずつ動かす
6. 6
**非常停止**押すと機械をすぐに止める

## 仕組み

加工プログラムは、移動や加工の種類を指令するGコード、[クーラント](https://ygms3208.github.io/machine-tools/components/coolant/)のオン・オフなどを指令するMコード、送り速度のF、[主軸](https://ygms3208.github.io/machine-tools/components/spindle/)回転数のS、工具番号のTなどで書かれる。NC装置はプログラムを解読し、指令された経路を細かい移動量に分ける補間（直線補間・円弧補間）を行って、各軸のサーボアンプに位置指令を送る。そして[サーボモータ](https://ygms3208.github.io/machine-tools/components/servo-motor/)の検出器から戻る位置と指令を比べ、誤差をなくすように制御する。工具交換や[チャック](https://ygms3208.github.io/machine-tools/components/chuck/)の開閉、扉のインターロックなどの順序制御は、内蔵のPLC（プログラマブルロジックコントローラ）が受け持つ。

主な機能に、工具の長さや径の違いを補う工具補正、加速と減速をなめらかにする加減速制御、多数のブロック（プログラムの行）を先読みして角の手前で減速する先読み制御がある。[ボールねじ](https://ygms3208.github.io/machine-tools/components/ball-screw/)のピッチ誤差補正、バックラッシ補正、[熱変位](https://ygms3208.github.io/machine-tools/components/thermal-displacement/)補正のように、機械の誤差を打ち消す機能も持つ。プログラムは、画面で質問に答えて作る対話形プログラミングや、設計データから工具経路を作るCAD/CAMで作成する。画面上で工具経路を描いて確かめたり、工具と治具の干渉を事前に調べたりする機能も備える。

## 種類と特徴

| 種類 | 特徴 | 主な用途 |
|---|---|---|
| 位置決め制御 | 点から点へ移動し、移動中は加工しない | 穴あけ用の専用機 |
| 輪郭制御 | 複数の軸を同時に動かし、直線・円弧・曲面を削る | マシニングセンタ、[NC旋盤](https://ygms3208.github.io/machine-tools/cnc-lathe/) |
| 5軸同時制御 | 回転2軸を含めて同時に動かし、工具の姿勢を連続的に変える | [5軸マシニングセンタ](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)、[複合加工機](https://ygms3208.github.io/machine-tools/turn-mill/) |
| 研削・歯車加工向けNC | 砥石の修正（ドレッシング）や、工具と工作物の回転の同期を制御する | [円筒研削盤](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)、[ホブ盤](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)、[歯車研削盤](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)、[ギヤスカイビング盤](https://ygms3208.github.io/machine-tools/gear-skiving-machine/) |
| パソコン機能一体形 | 汎用OSの機能を取り込み、ソフトの追加やネットワーク連携がしやすい | 自動化セル、[専用機・トランスファーマシン](https://ygms3208.github.io/machine-tools/transfer-machine/) |

## 工作機械での役割と精度への影響

NC装置は機械の頭脳にあたり、同じ機械本体でも制御の性能で加工精度と能率が変わる。一般に指令の最小単位は0.001mmで、高精度機ではさらに細かい単位で指令する。曲面加工では、先読みと加減速の制御が面のなめらかさとサイクルタイムを両立させる鍵になる。補正機能はボールねじのピッチ誤差や熱変位を打ち消し、機械本体の精度を引き出す。5軸マシニングセンタや複合加工機では、工具の向きが変わっても刃先の位置を保つ制御（工具先端点制御）が加工精度を左右する。ホブ盤やギヤスカイビング盤では工具と工作物の回転を電子的に同期させ、[変速機ギヤ](https://ygms3208.github.io/parts/transmission-gear/)や[e-Axle減速機ギヤ](https://ygms3208.github.io/parts/e-axle-reduction-gear/)の歯を削る。量産ラインでは、ローダや[ロボット](https://ygms3208.github.io/machine-tools/automation/robot-loading/)との信号のやり取りや、測定結果による工具補正値の自動更新も担う。

## 点検・保守とトラブルの兆候

- パラメータ、加工プログラム、補正値のバックアップを定期的に取る。基板の故障やデータ消失からの復旧に必要である。
- メモリ保持用の電池は、取扱説明書の手順に従って定期的に交換する。多くの機種では、データが消えないよう制御電源を入れたまま交換する。交換の前にバックアップを取る。
- 制御盤の冷却ファンやフィルタ、熱交換器が詰まると盤内の温度が上がり、誤動作や故障の原因になる。
- 扉のパッキンが劣化すると、切削油のミストや粉じんが制御盤に入る。
- アラーム履歴を記録して傾向を見ると、同じ部位の異常を早く見つけられる。
- 補正値の入力ミスは衝突につながるため、変更時は二重に確認する。

## 参考

- JIS B 6310:2003 産業オートメーションシステム－機械及び装置の制御－座標系及び運動の記号
- JIS B 0181:1998 産業オートメーションシステム－機械の数値制御－用語

## NC装置が使われる主な機種

- [NC旋盤 NC旋盤とは、チャックでつかんだ工作物を主軸で回転させ、刃物台の工具をNC装置の指令で径方向と軸方向に動かして、外径・内径・端面・溝・ねじな…](https://ygms3208.github.io/machine-tools/cnc-lathe/)

- [複合加工機 複合加工機とは、工作物を回して削る旋削と、工具を回して削るミーリング・穴あけを1台で行える工作機械である。旋削主体の機種では、旋削主軸に加え…](https://ygms3208.github.io/machine-tools/turn-mill/)

- [主軸移動形自動旋盤 主軸移動形自動旋盤とは、棒材をつかんだ主軸が軸方向に動いて材料を送り出し、ガイドブッシュで支えたすぐ近くの位置で工具が削っていく自動旋盤であ…](https://ygms3208.github.io/machine-tools/swiss-type-lathe/)

- [5軸マシニングセンタ 5軸マシニングセンタとは、X・Y・Zの直線3軸に2つの回転軸を加え、工具と工作物の向きを変えながら回転工具で削る工作機械である。曲面や多くの…](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

- [円筒研削盤 円筒研削盤とは、センタで支えたりチャックでつかんだりして回転させた工作物に、高速で回る砥石を押し当て、軸の外径や端面をμm単位の寸法精度と滑…](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

- [内面研削盤 内面研削盤とは、チャックなどで保持して回転させた工作物の穴に、穴より小さな砥石を差し込んで高速回転させ、穴の内周面や奥の端面を高い寸法精度と…](https://ygms3208.github.io/machine-tools/internal-grinder/)

[平面研削盤](https://ygms3208.github.io/machine-tools/surface-grinder/)[ホブ盤](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)[ギヤスカイビング盤](https://ygms3208.github.io/machine-tools/gear-skiving-machine/)

---
出典：製造工程図鑑「NC装置」https://ygms3208.github.io/machine-tools/components/cnc/（更新 2026-11-28、CC BY-NC 4.0）
