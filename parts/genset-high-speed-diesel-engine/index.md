---
title: "発電機セット用高速ディーゼル機関（組立・試運転）の製造工程｜実装から塗装まで12工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/genset-high-speed-diesel-engine/
description: "発電機セット用高速ディーゼル機関（組立・試運転）は実装→塗装の流れでつくられる。全12工程の内容と、使う工作機械・検査機、異物の最大粒径・重量などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け発電機セット](https://ygms3208.github.io/systems/data-center-generator-set/)

# 発電機セット用高速ディーゼル機関（組立・試運転）の製造工程

発電機セット用高速ディーゼル機関（組立・試運転）

鋳鉄・鋳鋼（ブロック）・鍛鋼（クランク軸）・各機関部品

（図：発電機セット用高速ディーゼル機関（組立・試運転）のイメージ（模式図））

- 工程：12
- 加工・生産設備：7
- 検査・測定：7
- 業界 データセンター向け非常用発電

毎分1,500回転（50Hz）または1,800回転（60Hz）の一定速度で回る、V形12〜20気筒・出力1〜3MW級（最大4MW前後）の大型高速ディーゼル。機関単体で数t〜20t前後。主要部品の加工は中速機関と共通点が多いため、ここでは組立と試運転、発電用ならではの調速・始動性能のつくり込みに絞る。

## 12の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 発電機セット用高速ディーゼル機関（組立・試運転）の工程と設備

### OP10 部品受入・洗浄（検査）

加工済みのシリンダブロック、クランク軸、シリンダヘッドなどを受け入れ、油路・水路に残った切粉や異物を洗い流して清浄度を確かめる。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)
- **管理ポイント**：異物の最大粒径・重量、防錆、受入寸法の記録

### OP20 ブロック据付け・主軸受組付け（組立）

ブロックを逆さにして組立台に据え、主軸受メタルを入れてクランク軸を吊り込み、主軸受キャップを締め付ける。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)、[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：締付け軸力、軸受すき間、クランク軸の回転トルクとスラストすき間

### OP30 ピストン・コンロッド組付け（組立）

ピストンリングを組んだピストンとコンロッドを各シリンダに挿入し、コンロッドボルトを締め付ける。V形では左右バンクのコンロッドが同じクランクピンにつく。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)、[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：締付け軸力、ピストン突出し量、リング合口の向き

### OP40 歯車列・燃料噴射系組付け（組立）

クランク軸の歯車からカム軸・ポンプ類を回す歯車列を組んで位相を合わせ、電子制御の高圧燃料噴射系（コモンレールなど）を組み付ける。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：歯車のバックラッシ、バルブタイミング・噴射時期、高圧配管の締付け

### OP50 シリンダヘッド組付け（組立）

シリンダヘッド（1気筒ずつ独立した形が多い）を載せ、ヘッドボルトを決められた順序と軸力で締め付けてから、弁すき間を調整する。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：締付け順序・軸力、ガスケット面の清浄、弁すき間

### OP60 過給機・給気冷却器・補機組付け（組立）

複数の過給機、給気冷却器（インタークーラ）、排気マニホールド、潤滑油・冷却水ポンプ、フィルタ類を組み付ける。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)、[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：フランジ面の当たり、配管に無理な力をかけないこと、締付けトルク

### OP70 機関制御装置・センサ・配線（電子）

電子調速機（ガバナ）を兼ねた機関制御装置、回転・温度・圧力センサ、始動電動機、配線を取り付ける。

- **設備**：[電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)
- **検査**：[導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)
- **管理ポイント**：誤配線、コネクタの嵌合、センサの取付け位置

### OP80 漏れ試験（検査）

冷却水・潤滑油・燃料の各系統に圧力をかけ、組立後の漏れを確かめる。

- **設備**：—
- **検査**：[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：試験圧と圧力降下、継ぎ目の滲み、ガスケットのずれ

### OP90 給油・プライミング（組立）

潤滑油と冷却水を張り、始動前に油ポンプで各軸受へ油を送り込んで（プライミング）、初回始動時の焼付きを防ぐ。

- **設備**：[液体充填装置](https://ygms3208.github.io/equipment/fluid-filling-machine/)
- **検査**：—
- **管理ポイント**：充填量、油圧の立上り、空気抜き

### OP100 ならし運転（検査）

動力計につないで回転数と負荷を段階的に上げ、ピストンリングや軸受をなじませる。

- **設備**：—
- **検査**：[エンジン試験装置](https://ygms3208.github.io/equipment/engine-test-bench/)
- **管理ポイント**：気筒ごとの排気温度のばらつき、油圧・水温、ブローバイ量

### OP110 性能・調速試験（検査）

定格出力での燃料消費率・排気温度・排出ガスを測り、負荷を急に増減したときの回転変動と、もとの回転数に戻るまでの時間（調速性能）を確かめる。

- **設備**：—
- **検査**：[エンジン試験装置](https://ygms3208.github.io/equipment/engine-test-bench/)、[排出ガス分析計](https://ygms3208.github.io/equipment/exhaust-gas-analyzer/)、[異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)
- **管理ポイント**：出力・燃料消費率、回転変動率と整定時間、排出ガス、振動

### OP120 外面塗装・出荷（塗装）

試運転後に外面を塗装し、内部を防錆して発電機セットの組立へ送る。

- **設備**：[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：膜厚、塗り残し（マスキング部）、防錆処置

## この部品で使う設備

加工・生産設備

- [ナットランナー ×4](https://ygms3208.github.io/equipment/nutrunner/)

- [専用組立機 ×2](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [天井クレーン（大型） ×2](https://ygms3208.github.io/equipment/overhead-crane/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)

- [液体充填装置](https://ygms3208.github.io/equipment/fluid-filling-machine/)

- [電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)

検査・測定・試験機

- [エンジン試験装置 ×2](https://ygms3208.github.io/equipment/engine-test-bench/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)

- [導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)

- [排出ガス分析計](https://ygms3208.github.io/equipment/exhaust-gas-analyzer/)

- [異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)

## 発電機セット用高速ディーゼル機関（組立・試運転）の加工法と工作機械を詳しく

[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[電子部品の実装（基板実装・SMT・はんだ付け）とは](https://ygms3208.github.io/methods/electronics-assembly/)[自動車の塗装とは](https://ygms3208.github.io/methods/painting/)

---
出典：製造工程図鑑「発電機セット用高速ディーゼル機関（組立・試運転）の製造工程」https://ygms3208.github.io/parts/genset-high-speed-diesel-engine/（更新 2026-10-19、CC BY-NC 4.0）
