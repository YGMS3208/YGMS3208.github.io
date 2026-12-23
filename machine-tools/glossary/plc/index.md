---
title: "PLCとは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/plc/
description: "入力（センサ・スイッチ）と出力（電磁弁・モータ）を、プログラムどおりに順番に制御する装置。ラダー図で書くことが多い。工作機械では NC 装置の中の PLC（PMC など）が周辺装置を動かし、ラインではローダ・コンベヤをまとめて制御する。…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
FA部品・機械要素

# PLCとは

ぴーえるしーProgrammable logic controller

入力（センサ・スイッチ）と出力（電磁弁・モータ）を、プログラムどおりに順番に制御する装置。

## PLCの仕組みと実務のポイント

ラダー図で書くことが多い。

（図：PLC（プログラマブルロジックコントローラ）は、センサやスイッチの入力を読み、プログラム（ラダー図など）に従って電磁弁やモータの出力を決める制御装置。数 ms ごとに読み→判断→出力を繰り返す。自動化の設備の動きの順番をつかさどる。）

工作機械では NC 装置の中の PLC（PMC など）が周辺装置を動かし、ラインではローダ・コンベヤをまとめて制御する。

別名・言い換え：シーケンサ・プログラマブルコントローラ

[PLCをもっと詳しく（図解のページへ）](https://ygms3208.github.io/machine-tools/guide/fa-components/)

## 関連する用語

- [**リレー**小さな電気信号で、別の回路の接点を開け閉めする部品。](https://ygms3208.github.io/machine-tools/glossary/relay/)
- [**タッチパネル**装置の状態を表示し、操作を受け付ける画面付きの機器。](https://ygms3208.github.io/machine-tools/glossary/hmi/)

## PLCが出てくるページ

- [データセンター用発電機並列盤（同期・負荷分担）の製造工程](https://ygms3208.github.io/parts/generator-paralleling-switchgear/)
- [工作機械の自動化・周辺機器](https://ygms3208.github.io/machine-tools/automation/)進め方・費用と回収・SIer との進め方は工作機械の自動化の進め方、ロボットの種類と選び方は産業用ロボットの種類と選び方、安全（80W の規定・協働ロボット・ISO 10218）はロボットの安全、データとAIは工作機械の…
- [NC装置とは](https://ygms3208.github.io/machine-tools/components/cnc/)工具交換やチャックの開閉、扉のインターロックなどの順序制御は、内蔵のPLC（プログラマブルロジックコントローラ）が受け持つ。
- [設備規格と完成立会いの指摘事項](https://ygms3208.github.io/machine-tools/guide/maintenance-standards/)指定メーカー：PLC・NC・サーボ・インバータ・センサ・安全機器のメーカーと型式が指定されている。
- [工作機械の安全](https://ygms3208.github.io/machine-tools/guide/safety/)安全PLCや、NC装置の安全機能（安全速度の監視など）を使うことが多い。
- [工作機械とは](https://ygms3208.github.io/machine-tools/)FA部品（センサ・シリンダ・減速機・軸受・PLC・安全機器）
- [電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)ガスエンジン発電設備 組立・試験では、気筒ごとの点火系とノッキングセンサを組み付け、データセンター用発電機並列盤（同期・負荷分担）では、PLCにプログラムを書き込んで入力・出力を1点ずつ確かめる。
- [データセンター用発電機並列盤（同期・負荷分担） OP20 機器の取付け](https://ygms3208.github.io/parts/generator-paralleling-switchgear/op20/)
- [データセンター用発電機並列盤（同期・負荷分担） OP50 PLCプログラムの書込み・入出力確認](https://ygms3208.github.io/parts/generator-paralleling-switchgear/op50/)

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-plc)

---
出典：製造工程図鑑「PLCとは」https://ygms3208.github.io/machine-tools/glossary/plc/（更新 None、CC BY-NC 4.0）
