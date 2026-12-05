---
title: "工具先端点制御とは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/tcp/
description: "工具の向きを変えても、刃先の位置がずれないように各軸を自動で動かすNCの機能。5軸加工では回転軸が動くと工具先端の位置が変わる。この機能を使うと、プログラムは工具先端の位置と向きで書け、工具長が変わってもプログラムを作り直さずに済む。N…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
NC・プログラム・段取り

# 工具先端点制御とは

こうぐせんたんてんせいぎょTool center point control (TCP)

工具の向きを変えても、刃先の位置がずれないように各軸を自動で動かすNCの機能。

## 工具先端点制御の仕組みと実務のポイント

5軸加工では回転軸が動くと工具先端の位置が変わる。

（図：工具先端点制御（TCP）は、回転軸で工具の向きを変えても、刃先の位置がずれないように、直線軸を自動で動かして補うNCの機能。プログラムは刃先の位置と向きで書けるので、工具の長さが変わっても作り直さずに済む。5軸加工の基本機能。）

この機能を使うと、プログラムは工具先端の位置と向きで書け、工具長が変わってもプログラムを作り直さずに済む。NCの設定とCAMの出力形式をそろえる必要がある。

[工具先端点制御をもっと詳しく（図解のページへ）](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

## 関連する用語

- [**同時5軸**直線3軸と回転2軸を同時に動かしながら削る加工。](https://ygms3208.github.io/machine-tools/glossary/simultaneous-5-axis/)
- [**ポストプロセッサ**CAMの計算結果を、特定の機械とNC装置が読める形のプログラムに変換する部分。](https://ygms3208.github.io/machine-tools/glossary/post-processor/)
- [**B軸**Y軸のまわりの回転軸。主軸頭やテーブルを傾けるのに使う。](https://ygms3208.github.io/machine-tools/glossary/b-axis/)

## 工具先端点制御が出てくるページ

- [NC装置とは](https://ygms3208.github.io/machine-tools/components/cnc/)5軸マシニングセンタや複合加工機では、工具の向きが変わっても刃先の位置を保つ制御（工具先端点制御）が加工精度を左右する。
- [工作機械の精度検査の読み方](https://ygms3208.github.io/machine-tools/guide/accuracy-testing/)この誤差は、工具の先端位置を計算する工具先端点制御（TCP）の精度にそのまま効く。

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-tcp)

---
出典：製造工程図鑑「工具先端点制御とは」https://ygms3208.github.io/machine-tools/glossary/tcp/（更新 None、CC BY-NC 4.0）
