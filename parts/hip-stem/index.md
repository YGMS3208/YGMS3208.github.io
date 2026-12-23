---
title: "人工股関節ステムの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/hip-stem/
description: "太ももの骨（大腿骨）に差し込み、先端のテーパで骨頭（ボール）を固定する人工股関節の部品。鍛造品を5軸で削り、骨頭をはめるテーパを精密に仕上げ、骨とくっつく面には溶射やブラストで粗い表面をつくる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[インプラント](https://ygms3208.github.io/systems/medical-implants/)

# 人工股関節ステムの製造工程

人工股関節ステム

チタン合金（Ti-6Al-4V など）・コバルトクロム合金

（図：人工股関節ステムのイメージ（模式図））

- 工程：7
- 加工・生産設備：9
- 検査・測定：9
- 業界 医療機器

太ももの骨（大腿骨）に差し込み、先端のテーパで骨頭（ボール）を固定する人工股関節の部品。鍛造品を5軸で削り、骨頭をはめるテーパを精密に仕上げ、骨とくっつく面には溶射やブラストで粗い表面をつくる。

## つくり方の勘どころ

- テーパの精度: 骨頭を固定するネックの先端は、12/14 などと呼ばれる浅いテーパ。角度と真円度がずれると、骨頭との間で微小な動き（フレッティング）が起きて摩耗する。
- 表面を作り分ける: 骨とくっつく上部は粗い多孔質の面、ネックは滑らかな面にして、場所ごとに表面処理を分ける。
- サイズが多い: 体格に合わせて10前後のサイズがあり、同じプログラムを寸法の表で変えて削る。
- 全数の刻印と記録: 製品番号・ロット番号をレーザで刻印し、材料から滅菌まで追えるようにする。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 人工股関節ステムの工程と設備

### OP10 鍛造（鍛造）

チタン合金の棒を加熱し、型鍛造でステムの形に近づける。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：[材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)、[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：組織、内部欠陥

### OP20 5軸加工（切削）

骨の中に入る曲面と、肩・ネックを5軸で削る。サイズごとに寸法を変えた同じプログラムで加工する。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)
- **管理ポイント**：曲面の形、左右の対称

### OP30 テーパの仕上げ（研削）

骨頭をはめるネック先端のテーパを、旋削と研削で角度・真円度・面粗さまで仕上げる。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)、[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：テーパ角、真円度、面粗さ

### OP40 表面処理（表面処理）

骨とくっつく部分をブラストで粗くし、チタンのプラズマ溶射やハイドロキシアパタイトの溶射で多孔質の面をつくる。

- **設備**：[ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)、[溶射装置](https://ygms3208.github.io/equipment/thermal-spray-system/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)、[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：膜厚、密着、マスキングの範囲

### OP50 研磨・刻印（切削）

ネックなどの滑らかにする部分を研磨し、製品番号とロット番号をレーザで刻印する。

- **設備**：[バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)、[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：刻印の内容、傷

### OP60 洗浄（表面処理）

加工油・研磨剤・溶射の粉を、検証した手順で洗い流す。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)
- **管理ポイント**：残留物、洗浄条件の記録

### OP70 最終検査（検査）

寸法・テーパ・表面・外観を確かめ、記録をまとめて包装・滅菌の工程へ渡す。

- **設備**：—
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：寸法、外観、記録

## この部品で使う設備

加工・生産設備

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)

- [溶射装置](https://ygms3208.github.io/equipment/thermal-spray-system/)

- [バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

検査・測定・試験機

- [材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

- [表面粗さ・輪郭形状測定機 ×2](https://ygms3208.github.io/equipment/surface-profilometer/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [画像検査装置 ×2](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [清浄度分析装置](https://ygms3208.github.io/equipment/cleanliness-analysis-system/)

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

## 人工股関節ステムの加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)

---
出典：製造工程図鑑「人工股関節ステムの製造工程」https://ygms3208.github.io/parts/hip-stem/（更新 2026-12-01、CC BY-NC 4.0）
