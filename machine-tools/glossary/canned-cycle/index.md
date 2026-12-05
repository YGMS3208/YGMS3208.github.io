---
title: "固定サイクルとは｜意味と仕組みをやさしく解説｜工作機械 用語辞典"
url: https://ygms3208.github.io/machine-tools/glossary/canned-cycle/
description: "穴あけやタップのような決まった動きを、1行で指令できる機能。マシニングセンタでは、G81（ドリル）、G83（深穴のペック）、G73（高速ペック）、G84（タップ）などがある。R点（早送りから切削送りに切り替える高さ）と、穴の後にどこへ戻…"
author: Machine Tool Scout（製造工程図鑑）
published: 
updated: 
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
NC・プログラム・段取り

# 固定サイクルとは

こていさいくるCanned cycle

穴あけやタップのような決まった動きを、1行で指令できる機能。

## 固定サイクルの仕組みと実務のポイント

マシニングセンタでは、G81（ドリル）、G83（深穴のペック）、G73（高速ペック）、G84（タップ）などがある。

（図：固定サイクルは、穴あけ・タップ・ボーリングのような決まった動きを、1行で指令できる機能。G81（ドリル）、G83（深穴のペック）、G84（タップ）など。位置（X・Y）・深さ（Z）・R点・1回の切込み（Q）を書けば、往復の動きは NC がつくる。）

R点（早送りから切削送りに切り替える高さ）と、穴の後にどこへ戻るか（G98：初めの高さ、G99：R点）を決めて使う。旋盤には、荒削りを自動で繰り返すG71などの複合固定サイクルがある。

[固定サイクルをもっと詳しく（図解のページへ）](https://ygms3208.github.io/machine-tools/guide/nc-programming/)

## 関連する用語

- [**Gコード**NCプログラムの中で、機械の動き方（早送り・直線・円弧・座標系など）を指定する、Gで始まる指令。準備機能ともいう。](https://ygms3208.github.io/machine-tools/glossary/g-code/)
- [**下穴**ねじを切る前や、大きな穴を仕上げる前にあけておく穴。](https://ygms3208.github.io/machine-tools/glossary/pilot-hole/)
- [**同期タップ**主軸の回転と送りを、ねじのピッチどおりに正確に合わせてねじを切る方式。](https://ygms3208.github.io/machine-tools/glossary/rigid-tapping/)

[用語辞典の一覧で見る](https://ygms3208.github.io/machine-tools/glossary/#t-canned-cycle)

---
出典：製造工程図鑑「固定サイクルとは」https://ygms3208.github.io/machine-tools/glossary/canned-cycle/（更新 None、CC BY-NC 4.0）
