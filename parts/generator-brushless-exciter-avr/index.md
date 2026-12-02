---
title: "同期発電機 ブラシレス励磁機・AVRの製造工程｜巻線から切削まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/generator-brushless-exciter-avr/
description: "同期発電機ブラシレス励磁機・AVRは巻線→切削→実装の流れでつくられる。全9工程の内容と、使う工作機械・検査機、極数・極性などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[同期発電機](https://ygms3208.github.io/systems/synchronous-generator/)

# 同期発電機 ブラシレス励磁機・AVRの製造工程

同期発電機 ブラシレス励磁機・AVR

電磁鋼板・銅線（励磁機）、ダイオード・バリスタ（回転整流器）、アルミ合金（整流器のハブ）、電子部品（AVR）

（図：同期発電機 ブラシレス励磁機・AVRのイメージ（模式図））

- 工程：9
- 加工・生産設備：12
- 検査・測定：3
- 業界 データセンター向け非常用発電

主発電機の界磁巻線に直流を送る小さな交流発電機（励磁機）と、軸に載せた整流器（回転整流器）。ブラシとスリップリングがいらず保守が楽になる。AVR（自動電圧調整器）が励磁機の界磁電流を変えて出力電圧を一定に保つ。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 同期発電機 ブラシレス励磁機・AVRの工程と設備

### OP10 励磁機固定子の製作（巻線）

鉄板を積んだ突極形の固定子に、巻いた界磁コイルをはめ込む（磁極に直接巻くこともある）。励磁機は主発電機と逆に、界磁が固定側、交流をつくる電機子が回転側にある。

- **設備**：[プレス金型](https://ygms3208.github.io/equipment/stamping-die/)、[巻線機](https://ygms3208.github.io/equipment/coil-winding-machine/)
- **検査**：—
- **管理ポイント**：極数・極性、ターン数、絶縁

### OP20 励磁機電機子の製作（巻線）

スロット付きの鉄板を積層し、3相の電機子巻線を巻いて含浸する。

- **設備**：[巻線機](https://ygms3208.github.io/equipment/coil-winding-machine/)、[含浸装置](https://ygms3208.github.io/equipment/vacuum-impregnation-system/)
- **検査**：—
- **管理ポイント**：相ごとの抵抗のつり合い、含浸・硬化、絶縁

### OP30 整流器ハブの加工（切削）

ダイオードを取り付けるアルミのハブ（放熱板を兼ねる）を旋削・穴加工する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)
- **検査**：—
- **管理ポイント**：取付面の平面度、穴の位置、振れ

### OP40 ダイオードの検査（検査）

組み付ける前に、ダイオードの順方向電圧と逆方向の漏れ電流、バリスタの動作電圧を全数確かめる。

- **設備**：—
- **検査**：[パワー半導体テスタ](https://ygms3208.github.io/equipment/power-semiconductor-tester/)
- **管理ポイント**：素子の特性、極性

### OP50 回転整流器の組立（電子）

ハブにダイオードとサージを吸収するバリスタを取り付け、決まったトルクで締めて配線する。遠心力でずれないよう配線を固定する。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：締付けトルク、熱伝導グリス、ダイオードの向き（極性）、配線の固定

### OP60 補助電源（PMG）の組立（組立）

永久磁石の回転子と巻線の固定子からなる小さな発電機（PMG）を付ける機種では、磁石を着磁して組み込む。主発電機の電圧が下がる短絡時にも励磁電力を確保できる。

- **設備**：[着磁装置](https://ygms3208.github.io/equipment/magnetizer/)、[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：着磁の強さ、磁石の固定、出力電圧

### OP70 軸への組付け（組立）

励磁機の電機子と回転整流器を主軸の反機関側に圧入・キー止めし、主界磁巻線と結線する。

- **設備**：[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)
- **検査**：—
- **管理ポイント**：結線（極性）、締結、配線の固定

### OP80 AVRの基板実装（電子）

AVRの制御基板に部品を実装してはんだ付けし、振動と湿気に耐えるよう防湿コーティングを施す。

- **設備**：[チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)、[リフロー炉](https://ygms3208.github.io/equipment/reflow-oven/)、[ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/equipment/resin-dispensing-system/)
- **検査**：[AOI（自動光学検査装置）](https://ygms3208.github.io/equipment/automated-optical-inspection/)
- **管理ポイント**：はんだ不良、コーティングのかかり、部品の向き

### OP90 AVRの機能検査（検査）

模擬の電圧・電流を入れて、電圧の調整と応答、過励磁・低周波数などの保護機能を確かめて調整する。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：電圧調整の精度、応答、保護の動作値

## この部品で使う設備

加工・生産設備

- [巻線機 ×2](https://ygms3208.github.io/equipment/coil-winding-machine/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)

- [プレス金型](https://ygms3208.github.io/equipment/stamping-die/)

- [含浸装置](https://ygms3208.github.io/equipment/vacuum-impregnation-system/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [着磁装置](https://ygms3208.github.io/equipment/magnetizer/)

- [チップマウンタ](https://ygms3208.github.io/equipment/pick-and-place-machine/)

- [リフロー炉](https://ygms3208.github.io/equipment/reflow-oven/)

- [ディスペンサ（コーティング・ポッティング）](https://ygms3208.github.io/equipment/resin-dispensing-system/)

検査・測定・試験機

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

- [AOI（自動光学検査装置）](https://ygms3208.github.io/equipment/automated-optical-inspection/)

- [パワー半導体テスタ](https://ygms3208.github.io/equipment/power-semiconductor-tester/)

## 同期発電機 ブラシレス励磁機・AVRの加工法と工作機械を詳しく

[モータの巻線（ヘアピン巻線）とは](https://ygms3208.github.io/methods/coil-winding/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[立形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-machining-center/)

---
出典：製造工程図鑑「同期発電機 ブラシレス励磁機・AVRの製造工程」https://ygms3208.github.io/parts/generator-brushless-exciter-avr/（更新 2026-10-19、CC BY-NC 4.0）
