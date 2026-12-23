---
title: "非接触3D測定機とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/optical-3d-scanner/
description: "光を当ててカメラで撮り、部品表面の形状を点群として一度に取り込む測定機。CADとの差を色で表示できる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
寸法・形状測定

# 非接触3D測定機

光を当ててカメラで撮り、部品表面の形状を点群として一度に取り込む測定機。CADとの差を色で表示できる。

- 工程で使用：22
- 部品：20
- 系統：14

（図：非接触3D測定機の原理図（模式図））

## 非接触3D測定機のしくみと使われ方

非接触3D測定機は、部品に光を当ててカメラで撮影し、表面の形状を数十万〜数百万点の点群として一度に取り込む測定機である。縞模様の光を投影してその歪みから形を求めるパターン投影式（ブルーライトスキャナ）や、レーザの線を走らせるレーザスキャナがある。取り込んだ形状をCADデータと重ね、ずれの大きさを色分けしたカラーマップで示せるため、3Dスキャナによる形状比較として、プレス品や鋳物、樹脂部品など自由曲面の多い部品の評価に使われる。

この図鑑では、[プレス工場](https://ygms3208.github.io/parts/press-shop/)のパネル全面比較、[ホットスタンプ部品（Bピラー等）](https://ygms3208.github.io/parts/hot-stamped-parts/)や[超ハイテン骨格部品（冷間プレス）](https://ygms3208.github.io/parts/cold-stamped-uhss-parts/)の寸法検査、[シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)の鋳肌形状と取り代の確認、[スタビライザ](https://ygms3208.github.io/parts/stabilizer-bar/)の形状測定、[バンパー](https://ygms3208.github.io/parts/bumper/)の建付けの確認に使われる。舶用エンジンや発電設備では、[固定ピッチプロペラ](https://ygms3208.github.io/parts/fixed-pitch-propeller/)の翼面形状とピッチの測定、[舶用過給機コンプレッサ羽根車](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/)の翼面全体の比較、[同期発電機 高圧形巻コイル](https://ygms3208.github.io/parts/generator-form-wound-coil/)の形状検査、[ガスタービン 燃焼器（ライナ・尾筒）](https://ygms3208.github.io/parts/gas-turbine-combustor/)の成形後の形状確認にも用いる。

接触式の[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)に比べて精度は一般に劣る（数十μm級が目安）が、面全体の傾向を短時間でつかめる点が強みで、試作、金型の修正、スプリングバック（曲げた後の戻り）の評価に威力を発揮する。光沢面や黒い面は光が乱れるため、つや消しのスプレーを使うことがある。大物は何回にも分けて撮り、貼り付けたマーカーでつなぎ合わせる。どの面を基準に重ねるか（位置合わせの方法）で結果が大きく変わるため、評価の手順をあらかじめ決めておく。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[Zeiss（GOM）](https://ygms3208.github.io/search/?q=Zeiss%EF%BC%88GOM%EF%BC%89)[キーエンス](https://ygms3208.github.io/search/?q=%E3%82%AD%E3%83%BC%E3%82%A8%E3%83%B3%E3%82%B9)[ニコン](https://ygms3208.github.io/search/?q=%E3%83%8B%E3%82%B3%E3%83%B3)

## 使われている部品と工程

### 完成車工場1

[**プレス工場**OP60パネル検査 検査ブルーライト／レーザスキャナでCADとのパネル全面比較Zeiss（GOM）・キーエンス・ニコン](https://ygms3208.github.io/parts/press-shop/#op60)

### ボディ部品4

[**ホットスタンプ部品（Bピラー等）**OP50品質検査 検査部品全体の形状比較Zeiss（GOM）・キーエンス](https://ygms3208.github.io/parts/hot-stamped-parts/#op50)[**超ハイテン骨格部品（冷間プレス）**OP40寸法検査 検査ブルーライトスキャナZeiss（GOM）・キーエンス](https://ygms3208.github.io/parts/cold-stamped-uhss-parts/#op40)[**アルミ外板（フード・ドア）**OP40検査 検査形状比較Zeiss（GOM）・キーエンス](https://ygms3208.github.io/parts/aluminum-closure-panels/#op40)[**一体鋳造アンダーボディ（ギガキャスト）**OP60形状検査・車体接合 検査ブルーライトスキャナZeiss（GOM）](https://ygms3208.github.io/parts/gigacast-underbody/#op60)

### エンジン1

[**シリンダーブロック**OP50鋳物検査 検査鋳肌形状・取り代の確認Zeiss（GOM）・キーエンス](https://ygms3208.github.io/parts/cylinder-block/#op50)

### シャシー1

[**スタビライザ**OP60形状検査 検査形状の全数・抜取測定キーエンス・Zeiss（GOM）](https://ygms3208.github.io/parts/stabilizer-bar/#op60)

### 外装・ガラス1

[**バンパー**OP60検査 検査形状・建付けZeiss（GOM）・キーエンス](https://ygms3208.github.io/parts/bumper/#op60)

### 大型過給機・燃料噴射・排ガス処理1

[**舶用過給機コンプレッサ羽根車**OP70翼形状の測定 検査翼面全体の形状比較 |](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/#op70)

### 舶用推進系2

[**固定ピッチプロペラ**OP40形状測定・けがき 検査翼面形状と取り代の測定Zeiss（GOM）](https://ygms3208.github.io/parts/fixed-pitch-propeller/#op40)[**固定ピッチプロペラ**OP80ピッチ・形状測定 検査翼面全体と設計形状との差Zeiss（GOM）](https://ygms3208.github.io/parts/fixed-pitch-propeller/#op80)

### 同期発電機1

[**同期発電機 高圧形巻コイル**OP70形状検査 検査コイル全体の形状を点群で測定（治具ゲージでの確認も多い） |](https://ygms3208.github.io/parts/generator-form-wound-coil/#op70)

### ガスタービン・ガスエンジン発電2

[**ガスタービン タービン動翼（一方向凝固・単結晶）**OP10セラミック中子・ワックス模型 検査中子・ワックス模型の形状 |](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/#op10)[**ガスタービン 燃焼器（ライナ・尾筒）**OP20成形 検査成形後の形状 |](https://ygms3208.github.io/parts/gas-turbine-combustor/#op20)

### 治具・金型・成形ロール3

[**精密プレス金型（順送金型）**OP90組立・トライ（試し打ち） 検査曲げ形状Zeiss（GOM）・キーエンス・ニコン](https://ygms3208.github.io/parts/precision-press-die/#op90)[**フォーミングロール（ロール成形用）**OP80形状測定 検査全体の形状Zeiss（GOM）・キーエンス・ニコン](https://ygms3208.github.io/parts/roll-forming-rolls/#op80)[**フォーミングロール（ロール成形用）**OP90組付け・試し成形 検査製品の断面形状Zeiss（GOM）・キーエンス・ニコン](https://ygms3208.github.io/parts/roll-forming-rolls/#op90)

### 機体構造・降着装置1

[**主翼リブ（一体削り出し）**OP60寸法検査（初品・抜取り） 検査全体の形とそりの比較Zeiss（GOM）・キーエンス・ニコン](https://ygms3208.github.io/parts/wing-rib/#op60)

### 航空エンジン部品1

[**ブリスク（一体翼車）**OP60非破壊検査・計測 検査翼形の全面比較Zeiss（GOM）・キーエンス・ニコン](https://ygms3208.github.io/parts/blisk/#op60)

### インプラント2

[**人工股関節ステム**OP205軸加工 検査曲面の形Zeiss（GOM）・キーエンス・ニコン](https://ygms3208.github.io/parts/hip-stem/#op20)[**人工膝関節（大腿骨コンポーネント）**OP40曲面の研削・研磨 検査曲面の形Zeiss（GOM）・キーエンス・ニコン](https://ygms3208.github.io/parts/knee-femoral/#op40)

### 半導体製造装置の部品1

[**静電チャック**OP30ガス穴・溝・突起の加工 検査突起の高さZeiss（GOM）・キーエンス・ニコン](https://ygms3208.github.io/parts/electrostatic-chuck/#op30)

---
出典：製造工程図鑑「非接触3D測定機」https://ygms3208.github.io/equipment/optical-3d-scanner/（更新 2026-12-01、CC BY-NC 4.0）
