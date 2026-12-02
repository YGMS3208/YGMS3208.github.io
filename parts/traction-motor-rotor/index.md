---
title: "駆動モータ ロータの製造工程｜プレスから切削まで5工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/traction-motor-rotor/
description: "駆動モータロータはプレス→切削→実装の流れでつくられる。全5工程の内容と、使う工作機械・検査機、積厚などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[電動化ユニット](https://ygms3208.github.io/systems/electrified-powertrain/)

# 駆動モータ ロータの製造工程

駆動モータ ロータ

電磁鋼板・ネオジム焼結磁石・機械構造用鋼（シャフト）

（図：駆動モータ ロータのイメージ（模式図））

- 工程：5
- 加工・生産設備：9
- 検査・測定：1
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド ×2 軽 EV

磁石を埋め込んだ回転子（IPMモータ）。毎分1.5〜2万回転で回るため、磁石の固定とバランスが重要。

## 部位と断面

1. 1
**積層コア**電磁鋼板を数百枚積層（かしめ・接着）
2. 2
**永久磁石**ネオジム焼結磁石をコアの穴に埋め込み（IPM）
3. 3
**シャフト**軸受部を研削。コアに圧入・焼ばめ
4. 4
**エンドプレート**磁石の飛び出し防止・バランス修正部

## 5の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## 駆動モータ ロータの工程と設備

### OP10 コア打抜き・積層（プレス）

高速プレスで打ち抜き、積層する。

- **設備**：[高速プレス](https://ygms3208.github.io/equipment/high-speed-press/)、[プレス金型](https://ygms3208.github.io/equipment/stamping-die/)
- **検査**：—
- **管理ポイント**：積厚、形状

### OP20 磁石挿入・固定（組立）

磁石穴に磁石を入れ、樹脂の充填や接着で固定する。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)、[射出成形機](https://ygms3208.github.io/equipment/injection-molding-machine/)
- **検査**：—
- **管理ポイント**：磁石の向き・欠け、固定強度

### OP30 シャフト加工・圧入（切削）

シャフトを旋削・研削し、コアに圧入または焼ばめする。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)、[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)
- **検査**：—
- **管理ポイント**：軸受部径、圧入荷重

### OP40 バランス修正（検査）

高回転に備えてアンバランスを修正する。

- **設備**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **検査**：—
- **管理ポイント**：残留アンバランス

### OP50 着磁・検査（電子）

磁石を着磁し、磁束を確認する。

- **設備**：[着磁装置](https://ygms3208.github.io/equipment/magnetizer/)
- **検査**：[着磁検査装置](https://ygms3208.github.io/equipment/magnetization-inspection-system/)
- **管理ポイント**：磁束の大きさ・分布

## この部品で使う設備

加工・生産設備

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [高速プレス](https://ygms3208.github.io/equipment/high-speed-press/)

- [プレス金型](https://ygms3208.github.io/equipment/stamping-die/)

- [射出成形機](https://ygms3208.github.io/equipment/injection-molding-machine/)

- [圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [着磁装置](https://ygms3208.github.io/equipment/magnetizer/)

- [バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)

検査・測定・試験機

- [着磁検査装置](https://ygms3208.github.io/equipment/magnetization-inspection-system/)

## 駆動モータ ロータの加工法と工作機械を詳しく

[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「駆動モータ ロータの製造工程」https://ygms3208.github.io/parts/traction-motor-rotor/（更新 2026-10-19、CC BY-NC 4.0）
