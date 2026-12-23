---
title: "オーバライドとは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/override/
description: "プログラムの速さを、操作盤のダイヤルで一時的に上げ下げする機能。送り速度、早送り、主軸回転数のそれぞれに用意されている。試運転では早送りを25%以下などに下げて、異常があればすぐ止められるようにする。量産で条件を調整した場合は、プログラ…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
NC・プログラム・段取り

# オーバライドとは

おーばらいどOverride

プログラムの速さを、操作盤のダイヤルで一時的に上げ下げする機能。

## オーバライドの仕組みと実務のポイント

送り速度、早送り、主軸回転数のそれぞれに用意されている。

（図：オーバライドは、プログラムの送り・早送り・主軸の回転の速さを、操作盤のダイヤルで一時的に上げ下げする機能。送りは 0〜150% 程度（機械による）。1個目や不安な所では下げて様子を見て、プログラムを直したら 100% に戻す。）

試運転では早送りを25%以下などに下げて、異常があればすぐ止められるようにする。量産で条件を調整した場合は、プログラム側を正式に直しておく。

別名・言い換え：早送りオーバライド・送りオーバライド

## 関連する用語

- [**シングルブロック**プログラムを1行ずつ実行し、行ごとに止める運転モード。](https://ygms3208.github.io/machine-tools/glossary/single-block/)
- [**早送り**削らないときに、工具やテーブルを最高速で移動させる動き。](https://ygms3208.github.io/machine-tools/glossary/rapid-traverse/)

## オーバライドが出てくるページ

- [NC装置とは](https://ygms3208.github.io/machine-tools/components/cnc/)オーバライド送り速度や主軸回転を運転中に調整する
- [エンドミル加工の不良の原因と対策](https://ygms3208.github.io/machine-tools/guide/defects-milling/)回転数・送り・切込みがプログラムどおりか（オーバライドのまま忘れていないか）
- [旋削の加工不良の原因と対策](https://ygms3208.github.io/machine-tools/guide/defects-turning/)回転数・送り・切込みがプログラムどおりか（オーバライドのまま忘れていないか）
- [Gコード・NCプログラムの基本](https://ygms3208.github.io/machine-tools/guide/nc-programming/)シングルブロック＋オーバライド：1行ずつ、早送りを絞って動かし、残りの移動量を見ながら最初の1個を削る。

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-override)

---
出典：製造工程図鑑「オーバライドとは」https://ygms3208.github.io/machine-tools/glossary/override/（更新 None、CC BY-NC 4.0）
