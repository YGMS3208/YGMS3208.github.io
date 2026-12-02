---
title: "コイルスプリングの製造工程｜鍛造から塗装まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/coil-spring/
description: "コイルスプリングは鍛造→熱処理→表面処理→塗装の流れでつくられる。全8工程の内容と、使う工作機械・検査機、表面きず（折損の起点）などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[シャシー](https://ygms3208.github.io/systems/chassis/)

# コイルスプリングの製造工程

コイルスプリング

ばね鋼（SUP7・Si-Cr系高強度鋼）

（図：コイルスプリングのイメージ（模式図））

- 工程：8
- 加工・生産設備：7
- 検査・測定：4
- 搭載するパワートレイン ガソリン ×4 ディーゼル ×4 ハイブリッド ×4 軽 ×4 EV ×4

車体を支えるばね。高強度化で軽量化が進み、ショットピーニングとセッチングで疲労強度とへたり特性を出す。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## コイルスプリングの工程と設備

### OP10 伸線・皮削り（鍛造）

線材の表面欠陥を皮削りで除き、所定の径に引き抜く。

- **設備**：[伸線機](https://ygms3208.github.io/equipment/wire-drawing-machine/)
- **検査**：[渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)
- **管理ポイント**：表面きず（折損の起点）、線径

### OP20 オイルテンパー処理（熱処理）

線材を連続で焼入れ焼戻しし、高強度線にする（冷間コイリング用）。

- **設備**：[連続焼入れ炉](https://ygms3208.github.io/equipment/continuous-hardening-furnace/)
- **検査**：—
- **管理ポイント**：強度、脱炭

### OP30 コイリング（鍛造）

CNCコイリングマシンで径とピッチを可変にしながら巻く。

- **設備**：[コイリングマシン](https://ygms3208.github.io/equipment/spring-coiling-machine/)
- **検査**：—
- **管理ポイント**：自由長、ピッチ、径

### OP40 低温焼鈍（熱処理）

巻いたときの加工ひずみ（残留応力）を除く。

- **設備**：[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：—
- **管理ポイント**：残留応力、寸法変化

### OP50 ショットピーニング（表面処理）

多段・温間ショットで表面に圧縮残留応力を与える。

- **設備**：[ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)
- **検査**：[X線残留応力測定装置](https://ygms3208.github.io/equipment/x-ray-residual-stress-analyzer/)
- **管理ポイント**：カバレージ、残留応力

### OP60 セッチング（鍛造）

使用荷重以上で押し縮め（ホットセッチング）、使用中のへたりを抑える。

- **設備**：[セッチング装置](https://ygms3208.github.io/equipment/spring-presetting-machine/)
- **検査**：—
- **管理ポイント**：押し込み量、へたり

### OP70 粉体塗装（塗装）

耐食・耐チッピングのため粉体塗装する。

- **設備**：[粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)
- **検査**：—
- **管理ポイント**：膜厚、チッピング

### OP80 荷重検査・選別（検査）

全数ばね荷重を測り、ランク分けする。

- **設備**：—
- **検査**：[荷重試験機](https://ygms3208.github.io/equipment/load-testing-machine/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：荷重ランク、自由長

## この部品で使う設備

加工・生産設備

- [伸線機](https://ygms3208.github.io/equipment/wire-drawing-machine/)

- [コイリングマシン](https://ygms3208.github.io/equipment/spring-coiling-machine/)

- [セッチング装置](https://ygms3208.github.io/equipment/spring-presetting-machine/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [連続焼入れ炉](https://ygms3208.github.io/equipment/continuous-hardening-furnace/)

- [ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)

- [粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)

検査・測定・試験機

- [渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [X線残留応力測定装置](https://ygms3208.github.io/equipment/x-ray-residual-stress-analyzer/)

- [荷重試験機](https://ygms3208.github.io/equipment/load-testing-machine/)

## コイルスプリングの加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[自動車の塗装とは](https://ygms3208.github.io/methods/painting/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)

---
出典：製造工程図鑑「コイルスプリングの製造工程」https://ygms3208.github.io/parts/coil-spring/（更新 2026-10-19、CC BY-NC 4.0）
