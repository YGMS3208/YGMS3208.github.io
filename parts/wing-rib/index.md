---
title: "主翼リブの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/wing-rib/
description: "主翼の断面形を保ち、外板と桁をつなぐ骨組みの部品。厚さ100mm以上のアルミ合金の厚板から、薄い壁とポケットを残して材料の9割前後を削り取る。大型の5軸機・門形機で、高速の荒加工と、びびりを抑えた薄肉の仕上げを行う。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[機体構造・降着装置](https://ygms3208.github.io/systems/airframe-structures/)

# 主翼リブの製造工程

主翼リブ（一体削り出し）

アルミ合金厚板（A7050-T7451 など）

（図：主翼リブ（一体削り出し）のイメージ（模式図））

- 工程：7
- 加工・生産設備：6
- 検査・測定：7
- 業界 航空機・宇宙

主翼の断面形を保ち、外板と桁をつなぐ骨組みの部品。厚さ100mm以上のアルミ合金の厚板から、薄い壁とポケットを残して材料の9割前後を削り取る。大型の5軸機・門形機で、高速の荒加工と、びびりを抑えた薄肉の仕上げを行う。

## つくり方の勘どころ

- 削り取る量が大きい: 厚板の80〜95%を切りくずにする。主軸の出力と高い送りで、1分あたり数リットルを削る高速の荒加工が時間を決める。
- 残留応力でそる: 厚板の内部の応力が、削るほど解放されてそる。荒加工の後に一度クランプを外して落ち着かせ、表裏を反転して仕上げる。
- 薄肉のびびり: 壁厚1.5〜3mmのポケットは、工具の突出しを短く、切込みを浅くして、壁を支えながら段階的に削る。
- 初品検査と記録: 初めて削る部品は全寸法を測って記録し（AS9102）、材料の証明書と工程の記録をひもづけて保存する。

## 7の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 主翼リブ（一体削り出し）の工程と設備

### OP10 厚板の受入・切断（素材）

材料の証明書（ミルシート）と内部欠陥を確かめ、厚板を部品の大きさに切り出す。厚板の内部の割れや介在物は、薄く削ったあとに表に出るため、受け入れで見つけておく。

- **設備**：[ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)
- **検査**：[材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)、[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：材料の識別とトレーサビリティ、内部欠陥

### OP20 荒加工（表側）（切削）

高速の主軸と大径の工具で、表側のポケットを残し代を付けて一気に削る。1分あたり数リットルの切りくずが出るため、切りくずの排出と工具の寿命の管理が要になる。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)、[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)
- **検査**：—
- **管理ポイント**：除去量と加工時間、工具摩耗の管理

### OP30 応力の解放・反転（切削）

クランプをゆるめて一晩置き、残留応力でそった形を落ち着かせてから、裏返して基準面を削り直す。この手順を省くと、仕上げ後にそりが出て寸法が合わなくなる。

- **設備**：[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：そり量、基準面の平面度

### OP40 仕上げ加工（薄肉・ポケット）（切削）

壁厚1.5〜3mm、底厚1〜2mmまで仕上げる。工具の突出しを短く、壁を支える順番で削り、びびりと工具のたわみを抑える。

- **設備**：[5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/)、[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)
- **管理ポイント**：壁厚、面粗さ、びびりの跡

### OP50 バリ取り・縁の仕上げ（切削）

穴や縁のバリを取り、角に指定の丸みを付ける。尖った縁や小さな傷は疲労き裂の起点になるため、手作業と自動化を組み合わせて全周を仕上げる。

- **設備**：[バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：縁の丸み、傷

### OP60 寸法検査（初品・抜取り）（検査）

三次元測定機と非接触の3D測定で、図面の寸法と輪郭を確かめる。初品は全寸法を測り、量産では重要な寸法を抜き取って記録する。

- **設備**：—
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)
- **管理ポイント**：図面の全寸法（初品）、記録の保存

### OP70 表面処理・非破壊検査（表面処理）

陽極酸化で耐食性を高め、浸透探傷で表面の割れを全数確かめてから、プライマーを塗る。表面処理と非破壊検査は特殊工程として、認証を受けた工程で行う。

- **設備**：[めっき設備](https://ygms3208.github.io/equipment/plating-line/)、[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)
- **検査**：[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)、[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：割れの有無、皮膜の厚さ

## この部品で使う設備

加工・生産設備

- [ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)

- [門形マシニングセンタ ×3](https://ygms3208.github.io/equipment/double-column-machining-center/)

- [5軸マシニングセンタ ×2](https://ygms3208.github.io/equipment/5-axis-machining-center/)

- [バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)

検査・測定・試験機

- [材料受入検査](https://ygms3208.github.io/equipment/incoming-material-inspection/)

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [三次元測定機 ×3](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [非接触3D測定機](https://ygms3208.github.io/equipment/optical-3d-scanner/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

## 主翼リブ（一体削り出し）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[門形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/double-column-machining-center/)[5軸マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/5-axis-machining-center/)

---
出典：製造工程図鑑「主翼リブの製造工程」https://ygms3208.github.io/parts/wing-rib/（更新 2026-12-01、CC BY-NC 4.0）
