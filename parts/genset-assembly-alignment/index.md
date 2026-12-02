---
title: "発電機セット組立（芯出し・連結）の製造工程｜実装など9工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/genset-assembly-alignment/
description: "発電機セット組立（芯出し・連結）は実装の流れでつくられる。全9工程の内容と、使う工作機械・検査機、水平度などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け発電機セット](https://ygms3208.github.io/systems/data-center-generator-set/)

# 発電機セット組立（芯出し・連結）の製造工程

発電機セット組立（芯出し・連結）

機関・同期発電機・共通台床・ラジエータ・セット制御盤

（図：発電機セット組立（芯出し・連結）のイメージ（模式図））

- 工程：9
- 加工・生産設備：6
- 検査・測定：5
- 業界 データセンター向け非常用発電

機関と発電機を共通台床に載せて芯を合わせ、連結し、冷却・燃料・排気・電気の各系統をつないで1台の発電機セットに仕上げる。全体で数十tになり、芯出しの良し悪しが軸受や継手の寿命を決める。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 発電機セット組立（芯出し・連結）の工程と設備

### OP10 台床据付け・レベル出し（組立）

共通台床を組立場の定盤や床に据え、水準器やレーザで水平を出す。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：水平度、座面の相対高さ

### OP20 防振装置の取付け（組立）

機関・発電機と台床の間に防振ゴムを入れるか、台床ごとばね式の防振装置に載せる。防振系の固有振動数を運転回転数から十分離す。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：防振装置の向き・たわみ量、固有振動数と運転回転数の離れ

### OP30 機関・発電機の搭載（組立）

機関と発電機を吊り込んで台床に載せ、仮締めする。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：吊りバランス、座面とのすき間、取付ボルトの仮締め

### OP40 芯出し（組立）

機関のフライホイールと発電機の軸の芯（偏心と面の倒れ）をダイヤルゲージやレーザ式の芯出し器で測り、ライナ（シム）で高さを調整する。1軸受形の発電機は、フライホイールハウジングとのはめ合いで芯がほぼ決まるため、脚に無理な力がかからないようライナを合わせ、クランク軸のスラストすき間とウェブの開閉量（ディフレクション）を確かめる。

- **設備**：—
- **検査**：[軸芯出し装置](https://ygms3208.github.io/equipment/shaft-alignment-system/)
- **管理ポイント**：偏心・面の倒れ（0.05mm級）、ライナの枚数、運転中の熱膨張の見込み、クランクウェブの開閉量

### OP50 連結（組立）

1軸受形は発電機軸のフレキシブル板（ディスク）をフライホイールにボルトで留め、2軸受形はたわみ軸継手で連結する。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：締付けトルク、ディスクの向き、連結後のクランク軸のスラストすき間

### OP60 冷却・燃料・排気の配管（組立）

ラジエータ、デイタンク、排気サイレンサへの配管をつなぎ、振動を吸収する可とう管や伸縮継手を入れる。

- **設備**：[パイプベンダー](https://ygms3208.github.io/equipment/tube-bender/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：配管の芯ずれ（機器に無理な力をかけない）、フランジの締付け、漏れ

### OP70 電気配線・制御盤取付け（電子）

発電機の出力端子から発電機盤への主回路ケーブル、セット制御盤、始動用蓄電池、冷却水ヒータ、プレルーブポンプを配線する。

- **設備**：[電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)
- **検査**：[導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)、[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：相回転（相順）、端子の締付けトルク、絶縁抵抗

### OP80 給水・給油・待機機能の確認（組立）

冷却水（不凍液）と潤滑油を張って空気を抜き、待機中に機関を温めておく冷却水ヒータとプレルーブポンプが動くことを確かめる。データセンター向けは停電後すぐに大きな負荷を引き受けられるよう、待機中の保温が欠かせない。

- **設備**：[液体充填装置](https://ygms3208.github.io/equipment/fluid-filling-machine/)
- **検査**：—
- **管理ポイント**：充填量、空気抜き、ヒータの温度・ポンプの動作

### OP90 パッケージへの収納（組立）

屋外形は組み上げたセットを防音パッケージに納め、ラジエータのダクトや排気管をつなぐ（パッケージの中で組み立てる工場もある）。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：パッケージとのすき間、冷却風の回り込み（再循環）防止、点検通路の確保

## この部品で使う設備

加工・生産設備

- [天井クレーン（大型） ×3](https://ygms3208.github.io/equipment/overhead-crane/)

- [ナットランナー ×2](https://ygms3208.github.io/equipment/nutrunner/)

- [パイプベンダー](https://ygms3208.github.io/equipment/tube-bender/)

- [液体充填装置](https://ygms3208.github.io/equipment/fluid-filling-machine/)

- [電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)

- [アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

検査・測定・試験機

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

- [導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)

- [レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)

- [軸芯出し装置](https://ygms3208.github.io/equipment/shaft-alignment-system/)

## 発電機セット組立（芯出し・連結）の加工法と工作機械を詳しく

[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)

---
出典：製造工程図鑑「発電機セット組立（芯出し・連結）の製造工程」https://ygms3208.github.io/parts/genset-assembly-alignment/（更新 2026-10-19、CC BY-NC 4.0）
