---
title: "機上計測・インプロセス計測｜仕組みと導入のポイント｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/automation/in-process-gauging/
description: "機上計測とは、工作機械の上でワーク（工作物）や工具を測り、その結果を位置決めや補正に使う仕組みである。加工しながら寸法を測り続けて加工を制御するものをインプロセス計測といい、研削盤の定寸装置が代表例である。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-02
updated: 2026-11-29
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 機上計測・インプロセス計測

機上計測とは、工作機械の上でワーク（工作物）や工具を測り、その結果を位置決めや補正に使う仕組みである。加工しながら寸法を測り続けて加工を制御するものをインプロセス計測といい、研削盤の定寸装置が代表例である。

（図：機上計測・インプロセス計測の構成例（模式図））

1. 1
**受信機**プローブの信号を無線・光でNCに伝える
2. 2
**タッチプローブ**主軸に付けて工作物に触れ、位置や寸法を測る
3. 3
**スタイラス**先端の球が触れた瞬間に信号を出す
4. 4
**工作物**加工の前後に測り、座標や補正量を自動で直す
5. 5
**工具長測定器**工具の長さや折損を測る

## 仕組み

マシニングセンタで使うタッチプローブは、[ツールホルダ](https://ygms3208.github.io/machine-tools/components/tool-holder/)に組み込まれた接触式の測定器である。[ATC](https://ygms3208.github.io/machine-tools/components/atc/)で[主軸](https://ygms3208.github.io/machine-tools/components/spindle/)に取り付け、先端に球の付いた測定子（スタイラス）をワークに当てる。触れた瞬間に信号が出て、[NC装置](https://ygms3208.github.io/machine-tools/components/cnc/)がその時点の座標を記録する。これにより、ワークの原点の自動設定、取付けの傾きの検出、加工後の穴位置や寸法の確認ができる。信号は光・無線・ケーブルで送る。

工具長測定は、テーブルや機内に置いた測定子に工具の先端を当てて、工具の長さを求めるものである。レーザ光の遮りを利用する非接触式は、回転中の工具の長さや径を測れ、刃先の折損の検知にも使われる。[NC旋盤](https://ygms3208.github.io/machine-tools/cnc-lathe/)では、機内のアームの先にある測定子に刃先を当てて刃先の位置を求める方式がある。

研削盤の定寸装置は、研削中のワークの外径や内径を測定子で挟んで測り続ける。寸法が目標に近づくと、粗研削から精研削へ、さらに切込みを止めて仕上げるスパークアウトへと切り替える信号を出し、目標寸法で研削を終える。砥石がすり減っても、ワークの寸法をそろえられるのが利点である。

## 種類と特徴

| 種類 | 特徴 | 向いている生産 |
|---|---|---|
| タッチプローブ（ワーク測定） | 接触でワークの位置や寸法を測る。段取りの自動化に使う | 多品種、位置合わせの多い加工 |
| 接触式工具長測定 | 工具先端を測定子に当てて長さを求める | 工具交換の多いマシニングセンタ |
| レーザ式工具測定 | 回転中の工具を非接触で測り、折損も検知する | 小径工具、長時間の無人運転 |
| 定寸装置 | 研削中の寸法を連続して測り、研削の切替えと終了を指令する | [円筒研削盤](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)・[内面研削盤](https://ygms3208.github.io/machine-tools/internal-grinder/)の量産 |
| ポストプロセス計測 | 加工後に機外の測定器で測り、補正値を機械へ戻す | 量産ラインの寸法管理 |

## 向いている生産と導入のポイント

機上計測は、段取りを自動化したいときと、寸法のばらつきを工程内で抑えたいときに効く。[ロボット](https://ygms3208.github.io/machine-tools/automation/robot-loading/)やパレットで無人運転する場合、取付けの位置ずれや工具の折損を人が見つけられないため、計測と組み合わせることが多い。

導入では、計測にかかる時間がサイクルタイムに加わる点を考える。全数ではなく何個かに1回測る方法もある。測定結果から補正値を作るときは、1回の測定値に反応しすぎないよう、平均を取るなどの決め方を設ける。基準となるブロックを定期的に測り、[熱変位](https://ygms3208.github.io/machine-tools/components/thermal-displacement/)による位置のずれを補正する使い方もある。

## 注意点

- 機上計測の結果には、機械自身の幾何誤差や熱変位が含まれる。品質保証の最終判定は、温度管理された部屋の測定機と使い分ける。
- 測定面に切りくずや[クーラント](https://ygms3208.github.io/machine-tools/components/coolant/)が残ると誤差になる。測定前にエアブローなどで清掃する。
- タッチプローブは、基準球やリングゲージで定期的に校正する。
- 定寸装置は、マスターと呼ぶ基準品で原点を合わせ、測定子の摩耗も管理する。
- 計測を増やすほど加工時間が延びる。必要な項目と頻度を絞る。

詳しく：[ツールプリセッタ](https://ygms3208.github.io/machine-tools/guide/tool-presetter/)／[3Dスキャナの方式と選び方](https://ygms3208.github.io/machine-tools/guide/3d-scanner/)／[精度検査の読み方](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/)

## よく組み合わせる機種

[NC旋盤](https://ygms3208.github.io/machine-tools/cnc-lathe/)[立形旋盤](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[複合加工機](https://ygms3208.github.io/machine-tools/turn-mill/)[主軸移動形自動旋盤](https://ygms3208.github.io/machine-tools/swiss-type-lathe/)[立形マシニングセンタ](https://ygms3208.github.io/machine-tools/vertical-machining-center/)[横形マシニングセンタ](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[5軸マシニングセンタ](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)[門形マシニングセンタ](https://ygms3208.github.io/machine-tools/double-column-machining-center/)

## 部品工場では

製造工程図鑑では、インプロセス計測装置が自動車・舶用エンジンの7の工程で使われています。

[インプロセス計測装置が使われる工程を見る](https://ygms3208.github.io/equipment/in-process-gauge/)

---
出典：製造工程図鑑「機上計測・インプロセス計測」https://ygms3208.github.io/machine-tools/automation/in-process-gauging/（更新 2026-11-29、CC BY-NC 4.0）
