---
title: "同期発電機 高圧形巻コイルの製造工程｜巻線から成形まで7工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/generator-form-wound-coil/
description: "同期発電機高圧形巻コイルは巻線→成形の流れでつくられる。全7工程の内容と、使う工作機械・検査機、ターン数などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[同期発電機](https://ygms3208.github.io/systems/synchronous-generator/)

# 同期発電機 高圧形巻コイルの製造工程

同期発電機 高圧形巻コイル

平角銅線（ガラス巻・エナメル・マイカの素線絶縁）・マイカテープ・半導電性テープ

（図：同期発電機 高圧形巻コイルのイメージ（模式図））

- 工程：7
- 加工・生産設備：4
- 検査・測定：2
- 業界 データセンター向け非常用発電

高圧（3.3kV・6.6kV級など）の発電機で使う亀甲形のコイル。平角線を巻いて形を整え、マイカテープで対地絶縁を巻いてから固定子に1本ずつ納める。1つのスロットに2本のコイルの辺が上下に入る2層巻が一般的で、樹脂を多く含んだテープを巻いてコイルごとに加熱硬化させる方式（レジンリッチ）もある。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 同期発電機 高圧形巻コイルの工程と設備

### OP10 ループ巻き（巻線）

素線絶縁の付いた平角線を数本並べ、長円形の巻型に決まったターン数だけ巻いてループにする。

- **設備**：[巻線機](https://ygms3208.github.io/equipment/coil-winding-machine/)
- **検査**：—
- **管理ポイント**：ターン数、素線の並び・ねじれ、素線絶縁の傷

### OP20 直線部の加熱プレス（成形）

スロットに入る直線部を樹脂を含ませたテープでまとめて加熱プレスし、素線を固めて幅・高さをそろえる。成形との順番は工場によって異なる。

- **設備**：[熱成形プレス](https://ygms3208.github.io/equipment/compression-molding-press/)
- **検査**：—
- **管理ポイント**：直線部の幅・高さ、加熱温度・時間、素線どうしの固着

### OP30 成形（スプレッド）（巻線）

ループの両端をつかんで引き広げ、亀甲形にする。スロットに入る2つの直線部の間隔（コイルピッチ）と、コイルエンドの角度・先端（ノーズ）の形を決める。

- **設備**：[形巻コイル成形機](https://ygms3208.github.io/equipment/form-wound-coil-spreader/)
- **検査**：—
- **管理ポイント**：コイルピッチ、エンドの角度、ノーズの形、素線のずれ

### OP40 ターン間試験（検査）

成形で素線やターンの絶縁が傷んでいないかを、急しゅんなサージ電圧をかけて確かめる。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：ターン間の短絡、サージ波形の乱れ

### OP50 マイカテープ巻き（巻線）

直線部からコイルエンドまで、マイカテープを半分ずつ重ねて決まった層数だけ巻き、対地絶縁をつくる。張力と重ね幅をそろえ、しわやすき間をつくらない。

- **設備**：[テーピング機](https://ygms3208.github.io/equipment/taping-machine/)
- **検査**：—
- **管理ポイント**：巻き層数（定格電圧で決まる）、重ね幅、張力、しわ・すき間（部分放電の原因）

### OP60 コロナ防止処理（巻線）

直線部に低抵抗の半導電性テープ（コロナ防止層）を、スロットの出口付近に電界をやわらげる電界緩和テープを巻く。6kV級以上で使うことが多い。

- **設備**：[テーピング機](https://ygms3208.github.io/equipment/taping-machine/)
- **検査**：—
- **管理ポイント**：表面抵抗、テープの重なり長さ、表面での放電

### OP70 形状検査（検査）

直線部の幅・厚さとコイルエンドの形を、検査治具（ゲージ）や3次元の形状測定で確かめる。

- **設備**：—
- **検査**：[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)
- **管理ポイント**：直線部の寸法、エンドの形、隣のコイルとの干渉

## この部品で使う設備

加工・生産設備

- [テーピング機 ×2](https://ygms3208.github.io/equipment/taping-machine/)

- [熱成形プレス](https://ygms3208.github.io/equipment/compression-molding-press/)

- [巻線機](https://ygms3208.github.io/equipment/coil-winding-machine/)

- [形巻コイル成形機](https://ygms3208.github.io/equipment/form-wound-coil-spreader/)

検査・測定・試験機

- [非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

## 同期発電機 高圧形巻コイルの加工法と工作機械を詳しく

[モータの巻線（ヘアピン巻線）とは](https://ygms3208.github.io/methods/coil-winding/)[樹脂成形・成形加工とは](https://ygms3208.github.io/methods/molding/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)

---
出典：製造工程図鑑「同期発電機 高圧形巻コイルの製造工程」https://ygms3208.github.io/parts/generator-form-wound-coil/（更新 2026-10-19、CC BY-NC 4.0）
