---
title: "同時5軸とは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/simultaneous-5-axis/
description: "直線3軸と回転2軸を同時に動かしながら削る加工。羽根車や金型のような自由曲面を、工具の向きを最適に保ちながら削れる。これに対し、回転軸で向きを決めて止め、直線3軸で削るのが割出し5軸（3+2軸）で、斜めの穴や面の加工に多い。割出し5軸は…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
NC・プログラム・段取り

# 同時5軸とは

どうじごじくSimultaneous 5-axis machining

直線3軸と回転2軸を同時に動かしながら削る加工。

## 同時5軸の仕組みと実務のポイント

羽根車や金型のような自由曲面を、工具の向きを最適に保ちながら削れる。

（図：同時5軸加工は、直線3軸と回転2軸を同時に動かし、工具の向きを面に合わせて変え続けながら削る加工。インペラの羽根や金型の深い面のように、向きを変えないと工具が届かない・当たる形を削る。CAM と工具先端点制御が要る。）

これに対し、回転軸で向きを決めて止め、直線3軸で削るのが割出し5軸（3+2軸）で、斜めの穴や面の加工に多い。割出し5軸は回転軸をクランプでき、剛性が高い。

別名・言い換え：同時5軸加工・割出し5軸・3+2

[同時5軸をもっと詳しく（図解のページへ）](https://ygms3208.github.io/machine-tools/guide/3-axis-vs-5-axis/)

## 関連する用語

- [**工具先端点制御**工具の向きを変えても、刃先の位置がずれないように各軸を自動で動かすNCの機能。](https://ygms3208.github.io/machine-tools/glossary/tcp/)
- [**干渉**工具や主軸、治具、工作物が、意図しない場所でぶつかること。](https://ygms3208.github.io/machine-tools/glossary/interference/)
- [**割出し**テーブルや主軸を決まった角度だけ回して止めること。](https://ygms3208.github.io/machine-tools/glossary/indexing/)

## 同時5軸が出てくるページ

- [ガスタービン 圧縮機翼（動翼・静翼）の製造工程](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/)根元をつかみ、翼の先端を支えながら、背側・腹側・前縁・後縁を同時5軸でらせん状に削る。
- [舶用過給機コンプレッサ羽根車の製造工程](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/)主翼とスプリッタの間の流路を、ボールエンドミルやテーパボールエンドミルで同時5軸加工して削り出す。
- [5軸マシニングセンタとは](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)1つは、回転軸で工作物の向きを決めて固定し、その後は直線3軸で削る割出し加工（3+2軸加工）である。
- [5軸マシニングセンタの段取り・操作手順](https://ygms3208.github.io/machine-tools/5-axis-machining-center/training/)
- [門形マシニングセンタとは](https://ygms3208.github.io/machine-tools/double-column-machining-center/)主軸頭が2軸で傾き、同時5軸加工ができる
- [CAMと工具経路の種類](https://ygms3208.github.io/machine-tools/guide/cam-toolpaths/)割出し5軸（3+2）：回転軸で工作物の向きを決めて固定し、3軸で削る。
- [5軸マシニングセンタの使いどころ](https://ygms3208.github.io/machine-tools/guide/five-axis-utilization/)よくある質問 割出しだけなら、同時5軸の機能は要らないかつくる物に曲面がなければ、割出しだけで足りることが多い。
- [工作機械の選び方](https://ygms3208.github.io/machine-tools/guide/)[工作機械の選定ナビ](https://ygms3208.github.io/machine-tools/guide/machine-selection/)
- [マシニングセンタの仕様書の読み方](https://ygms3208.github.io/machine-tools/guide/spec-machining-center/)「5軸」でも同時5軸と、割出し（3＋2）だけの機種がある
- [5軸マシニングセンタで加工する部品と工程](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- [大型過給機・燃料噴射・排ガス処理の部品と製造工程](https://ygms3208.github.io/systems/large-engine-turbo-injection-aftertreatment/)
- [ブリスク（一体翼車） OP30 翼間の荒加工](https://ygms3208.github.io/parts/blisk/op30/)

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-simultaneous-5-axis)

---
出典：製造工程図鑑「同時5軸とは」https://ygms3208.github.io/machine-tools/glossary/simultaneous-5-axis/（更新 None、CC BY-NC 4.0）
