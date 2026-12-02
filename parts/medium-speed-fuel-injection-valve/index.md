---
title: "中速機関燃料弁（ノズル・電子制御噴射弁）の製造工程｜切削から研削まで9工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/
description: "中速機関燃料弁（ノズル・電子制御噴射弁）は切削→熱処理→研削の流れでつくられる。全9工程の内容と、使う工作機械・検査機、同軸度などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[大型過給機・燃料噴射・排ガス処理](https://ygms3208.github.io/systems/large-engine-turbo-injection-aftertreatment/)

# 中速機関燃料弁（ノズル・電子制御噴射弁）の製造工程

中速機関燃料弁（ノズル・電子制御噴射弁）

浸炭鋼・工具鋼など（焼入れ）

（図：中速機関燃料弁（ノズル・電子制御噴射弁）のイメージ（模式図））

- 工程：9
- 加工・生産設備：9
- 検査・測定：5
- 業界 舶用エンジン

燃焼室の中央に付き、高圧の燃料を直径1mm前後以下の噴孔数個〜十数個から霧にして噴く部品。ばねで座に押し付けられたニードル（針弁）が燃料の圧力で持ち上がって開き、電子制御の機関では電磁弁で噴射の開始と量を決める噴射弁を使う。

## 9の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 中速機関燃料弁（ノズル・電子制御噴射弁）の工程と設備

### OP10 ノズル本体・ニードルの旋削（切削）

棒材からノズル本体とニードルの外形・内径を旋削する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[自動旋盤（主軸移動形）](https://ygms3208.github.io/equipment/swiss-type-lathe/)
- **検査**：—
- **管理ポイント**：同軸度、外径・内径の寸法、端面の直角度

### OP20 燃料通路の深穴加工（切削）

本体の長さ方向に燃料の通る細い深穴をあける。

- **設備**：[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)
- **検査**：—
- **管理ポイント**：穴の曲がり、交差部のバリ、穴の内面粗さ

### OP30 熱処理（熱処理）

浸炭焼入れや真空焼入れで、座と案内面を硬くする。

- **設備**：[真空浸炭炉](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さと硬化層深さ、ひずみ、残留オーステナイト

### OP40 案内穴・座の研削（研削）

ニードルの案内穴と円すい形の座を内面研削し、ニードルの外径と先端の円すい面を研削する。

- **設備**：[内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)、[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)
- **管理ポイント**：案内部のすき間（数μm）、座の角度と真円度、表面粗さ

### OP50 噴孔の放電加工（切削）

細い電極で、ノズル先端の丸い部分に噴孔を放電加工であける（小径のドリルであけることもある）。噴孔の数・径・角度が燃焼と排ガスの質を左右する。

- **設備**：[放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)
- **検査**：—
- **管理ポイント**：噴孔の径と角度、入口の形、加工変質層

### OP60 噴孔の流体研磨（研削）

砥粒を混ぜた液を噴孔に流して入口の角を丸め、流量が決めた値になるまで仕上げる。

- **設備**：[バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)
- **検査**：[流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)
- **管理ポイント**：流量のばらつき、入口の丸み、砥粒の残り（洗浄）

### OP70 組立・開弁圧の設定（組立）

ニードルと本体を案内部のすき間で選んで組み合わせ、ばねと調整用の座金を組み付けて、ニードルが持ち上がる燃料圧力（開弁圧）を決める。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：開弁圧、座の気密、ニードルの動き

### OP80 電子制御噴射弁の組付け（組立）

電子制御の機関では、電磁弁と制御用の小さな弁を組み付け、通電してから噴射が始まるまでの時間をそろえる。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：電磁弁の応答時間、制御弁の漏れ、絶縁

### OP90 噴射・流量試験（検査）

試験台で実際に噴射させ、流量、噴霧の形、漏れ、開弁圧を確かめる。

- **設備**：—
- **検査**：[流量試験装置](https://ygms3208.github.io/equipment/flow-test-bench/)、[リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)
- **管理ポイント**：流量、噴霧の形と角度、座の漏れ

## この部品で使う設備

加工・生産設備

- [専用組立機 ×2](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [自動旋盤（主軸移動形）](https://ygms3208.github.io/equipment/swiss-type-lathe/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [放電加工機](https://ygms3208.github.io/equipment/electrical-discharge-machine/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)

- [バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)

- [真空浸炭炉](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)

検査・測定・試験機

- [機能試験装置 ×2](https://ygms3208.github.io/equipment/functional-tester/)

- [流量試験装置 ×2](https://ygms3208.github.io/equipment/flow-test-bench/)

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

- [リークテスタ](https://ygms3208.github.io/equipment/leak-tester/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

## 中速機関燃料弁（ノズル・電子制御噴射弁）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[主軸移動形自動旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/swiss-type-lathe/)[内面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/internal-grinder/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)[放電加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/edm/)

---
出典：製造工程図鑑「中速機関燃料弁（ノズル・電子制御噴射弁）の製造工程」https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/（更新 2026-10-19、CC BY-NC 4.0）
