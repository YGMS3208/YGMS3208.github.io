---
title: "ガントリーローダとは｜仕組み・種類と導入のポイント｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/automation/gantry-loader/
description: "ガントリーローダとは、工作機械の上方に架けた梁（ガントリー）に沿ってハンドを走らせ、ワーク（工作物）を機械へ自動で着脱し、次の機械へ運ぶ搬送装置である。NC旋盤を並べた量産ラインで広く使われる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-02
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# ガントリーローダ

ガントリーローダとは、工作機械の上方に架けた梁（ガントリー）に沿ってハンドを走らせ、ワーク（工作物）を機械へ自動で着脱し、次の機械へ運ぶ搬送装置である。NC旋盤を並べた量産ラインで広く使われる。

（図：ガントリーローダの構成例（模式図））

1. 1
**走行軸（ガントリ）**機械の上を横切る梁。ハンドを横に運ぶ
2. 2
**工作機械1**旋盤など。工程順に並べる
3. 3
**工作機械2**
4. 4
**ローダハンド**工作物をつかみ、扉の上から機械に出し入れする
5. 5
**ワークストッカ**素材と完成品を置く台

## 仕組み

ガントリーローダは、機械の上に渡した梁と、梁に沿って水平に走る走行軸、ハンドを上下させる昇降軸で構成される。各軸は[サーボモータ](https://ygms3208.github.io/machine-tools/components/servo-motor/)で駆動し、走行軸にはラックアンドピニオンやベルトがよく使われる。ハンドは機械の天井側にある開口から機内へ下り、[チャック](https://ygms3208.github.io/machine-tools/components/chuck/)との間でワークを受け渡す。

ハンドを2つ持つダブルハンドが一般的である。片方で加工済みのワークを取り出し、もう片方に持っていた未加工のワークをすぐに取り付けるため、機械が止まっている時間を短くできる。ラインの入口と出口にはワークをためるストッカを置き、途中には表裏を返す反転装置や、寸法を確かめる計測ステーションを置くことが多い。

ローダの動作は、専用の制御装置か工作機械の[NC装置](https://ygms3208.github.io/machine-tools/components/cnc/)で管理する。機械とは「加工完了」「扉開」「チャック開閉」などの信号をやり取りし、条件がそろったときだけ機内へ進入するインタロック（相互の安全確認）を組む。

## 種類と特徴

| 種類 | 特徴 | 向いている生産 |
|---|---|---|
| 単機用（機械搭載形） | 1台の機械の上に載せ、その機械だけに供給する。設置面積がほとんど増えない | 1台で完結する小物の量産 |
| ライン用（連結形） | 長い梁で複数台の機械と反転装置・計測装置をつなぎ、工程順に運ぶ | 工程を分けた量産ライン |
| 旋回・反転軸付き | ハンドに旋回や反転の軸を持ち、表裏の持ち替えをローダ自身で行う | 表裏2工程の加工を連続させるライン |
| 重量物用 | 梁とハンドの剛性を高め、重いワークを扱う | [ブレーキディスクロータ](https://ygms3208.github.io/parts/brake-rotor/)、ハブベアリングなど |

## 向いている生産と導入のポイント

ガントリーローダは、同じ形のワークを一定のリズムで流す量産に向く。機械の上を通るので床を占有せず、機械を横一列に並べられる。[変速機ギヤ](https://ygms3208.github.io/parts/transmission-gear/)のブランク（歯を切る前の素形材）、ハブベアリング、ブレーキディスクロータのように、[NC旋盤](https://ygms3208.github.io/machine-tools/cnc-lathe/)で表裏を順に削る回転体のラインで多く使われる。

導入では、まずハンドの爪でワークを確実につかめるかを検討する。素材の外径のばらつきや、加工の前後で形が変わる部位をどこでつかむかが要点になる。次に、ローダの往復時間が機械の加工時間より短いかを確かめる。台数が多いラインでは、ローダの動作がサイクルタイムを決めてしまうことがある。

品種切替えが多い場合は、爪の交換方法やストッカの調整にかかる時間も見積もる。工場の天井の高さや、保守用クレーンとの干渉も事前に確認する。

## 注意点

- 機械の上部をローダが占めるため、[主軸](https://ygms3208.github.io/machine-tools/components/spindle/)や[タレット](https://ygms3208.github.io/machine-tools/components/turret/)の保守でクレーンが使いにくくなる。保守時の手順を決めておく。
- 切りくずや[クーラント](https://ygms3208.github.io/machine-tools/components/coolant/)がワークや爪に残ると、つかみ損ないやチャックへの着座不良が起きる。エアブローや着座確認を組み込む。
- ローダが止まるとライン全体が止まる。予備部品と復旧の手順を用意する。
- 品種切替えでは爪・ストッカ・プログラムの変更がそろって必要になり、段取り時間が長くなりやすい。
- 可動範囲には安全柵とインタロックを設け、人が立ち入ると止まるようにする。

## よく組み合わせる機種

[NC旋盤](https://ygms3208.github.io/machine-tools/cnc-lathe/)[立形旋盤](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[横形マシニングセンタ](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[円筒研削盤](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)[内面研削盤](https://ygms3208.github.io/machine-tools/internal-grinder/)[ホブ盤](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)[歯車研削盤](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)[ギヤスカイビング盤](https://ygms3208.github.io/machine-tools/gear-skiving-machine/)

---
出典：製造工程図鑑「ガントリーローダ」https://ygms3208.github.io/machine-tools/automation/gantry-loader/（更新 2026-10-19、CC BY-NC 4.0）
