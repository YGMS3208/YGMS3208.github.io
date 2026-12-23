---
title: "画像検査装置とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/vision-inspection-system/
description: "カメラと照明で外観・有無・寸法・位置を判定する装置。2D・3Dがあり、あらゆる工程で使われる。画像検査装置の仕組みと使われる部品・工程を図で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
寸法・形状測定

# 画像検査装置

カメラと照明で外観・有無・寸法・位置を判定する装置。2D・3Dがあり、あらゆる工程で使われる。

- 工程で使用：66
- 部品：48
- 系統：18

（図：画像検査装置の原理図（模式図））

## 画像検査装置のしくみと使われ方

カメラ、レンズ、照明と、画像を処理して判定するコントローラで構成し、部品の外観・有無・寸法・位置を基準と照合して判定する装置である。2Dは明暗や色の差から欠陥や文字を読み取る。3Dはレーザの線を当てて形の変化を撮る光切断法などで高さや体積を測る。照明の方向や色で欠陥の見え方が大きく変わるため、照明の設計が性能を左右する。

図鑑では、[車体溶接工場（ボデー）](https://ygms3208.github.io/parts/body-shop/)のアンダーボディ組立や[組立工場](https://ygms3208.github.io/parts/final-assembly/)のガラス装着で、接着剤ビードを3Dで検査する。[プレス工場](https://ygms3208.github.io/parts/press-shop/)ではパネルの割れ・しわを検知し、[エンジン組立・試験](https://ygms3208.github.io/parts/engine-assembly/)では部品の有無・向きや合いマーク、[シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)では刻印・2次元コードを確認する。[リチウムイオン電池セル（角形）](https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/)では塗工のスジ・ピンホール・異物を見る。

高速かつ非接触で全数を判定でき、ラインに組み込みやすいため、目視検査の置き換えとして広く使われる。一方、照明の変化や表面の油・反射で誤判定が起きやすく、良品を不良とする過検出と見逃しの釣り合いの調整が課題である。深層学習（AI）で外観不良を判定する方式も使われる。内部の欠陥は写らないため、[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)などと使い分ける。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[オムロン](https://ygms3208.github.io/search/?q=%E3%82%AA%E3%83%A0%E3%83%AD%E3%83%B3)[キーエンス](https://ygms3208.github.io/search/?q=%E3%82%AD%E3%83%BC%E3%82%A8%E3%83%B3%E3%82%B9)[コグネックス](https://ygms3208.github.io/search/?q=%E3%82%B3%E3%82%B0%E3%83%8D%E3%83%83%E3%82%AF%E3%82%B9)

## 使われている部品と工程

### 完成車工場7

[**プレス工場**OP20ブランキング 検査ブランク外形・キズ・異物のインライン検査キーエンス・オムロン・コグネックス](https://ygms3208.github.io/parts/press-shop/#op20)[**プレス工場**OP30絞り成形（ドロー） 検査割れ・しわのインライン検知（パネル取出し時）キーエンス・コグネックス](https://ygms3208.github.io/parts/press-shop/#op30)[**車体溶接工場（ボデー）**OP20アンダーボディ組立 検査接着剤ビードの3D検査キーエンス・コグネックス](https://ygms3208.github.io/parts/body-shop/#op20)[**塗装工場**OP40シーリング・アンダーコート 検査シーラービードの位置・幅の3D検査キーエンス・コグネックス](https://ygms3208.github.io/parts/paint-shop/#op40)[**組立工場**OP20トリムライン 検査欠品・コネクタ嵌合の確認キーエンス・コグネックス](https://ygms3208.github.io/parts/final-assembly/#op20)[**組立工場**OP30ガラス装着 検査接着剤ビードの形状検査キーエンス・コグネックス](https://ygms3208.github.io/parts/final-assembly/#op30)[**完成検査・出荷**OP60下回り・外観検査 検査下回り撮像・外観検査キーエンス・コグネックス](https://ygms3208.github.io/parts/final-inspection/#op60)

### ボディ部品1

[**超ハイテン骨格部品（冷間プレス）**OP30ナット・ブラケット溶接 検査ナット有無・位置の確認キーエンス](https://ygms3208.github.io/parts/cold-stamped-uhss-parts/#op30)

### エンジン7

[**シリンダーブロック**OP140最終検査 検査刻印・2次元コード読取キーエンス・コグネックス](https://ygms3208.github.io/parts/cylinder-block/#op140)[**シリンダーヘッド**OP110動弁サブ組立 検査コッター有無・着座の確認キーエンス](https://ygms3208.github.io/parts/cylinder-head/#op110)[**コネクティングロッド**OP70重量選別・検査 検査刻印・外観キーエンス](https://ygms3208.github.io/parts/connecting-rod/#op70)[**吸排気バルブ**OP80検査 検査シート面の外観キーエンス](https://ygms3208.github.io/parts/engine-valve/#op80)[**エンジン組立・試験**OP10ブロックサブ組立 検査部品の有無・向きキーエンス](https://ygms3208.github.io/parts/engine-assembly/#op10)[**エンジン組立・試験**OP30動弁・タイミングチェーン組付け 検査合いマークの確認キーエンス](https://ygms3208.github.io/parts/engine-assembly/#op30)[**エンジン組立・試験**OP40補機・カバー組付け 検査ビード形状の確認キーエンス](https://ygms3208.github.io/parts/engine-assembly/#op40)

### 駆動系3

[**CVTスチールベルト**OP10エレメント打抜き 検査形状・欠けキーエンス](https://ygms3208.github.io/parts/cvt-steel-belt/#op10)[**CVTスチールベルト**OP50ベルト組立・検査 検査エレメント枚数・向きキーエンス](https://ygms3208.github.io/parts/cvt-steel-belt/#op50)[**トランスミッション組立・試験**OP20クラッチ・ブレーキ組付け 検査枚数・向きの確認キーエンス](https://ygms3208.github.io/parts/transmission-assembly/#op20)

### シャシー4

[**ロアアーム（鋼板プレス）**OP20アーク溶接 検査ビード外観の3D検査キーエンス](https://ygms3208.github.io/parts/stamped-lower-control-arm/#op20)[**ショックアブソーバ**OP70塗装・最終検査 検査外観キーエンス](https://ygms3208.github.io/parts/shock-absorber/#op70)[**サスペンションメンバ（サブフレーム）**OP20アーク溶接 検査ビード検査キーエンス](https://ygms3208.github.io/parts/subframe/#op20)[**ブレーキパッド**OP70検査 検査外観・欠けキーエンス](https://ygms3208.github.io/parts/brake-pad/#op70)

### 電動化ユニット7

[**リチウムイオン電池セル（角形）**OP20塗工・乾燥 検査塗工欠陥（スジ・ピンホール・異物）キーエンス・コグネックス](https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/#op20)[**リチウムイオン電池セル（角形）**OP40スリット 検査バリ・金属異物キーエンス](https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/#op40)[**電池モジュール・パック**OP10セル受入検査 検査外観キーエンス](https://ygms3208.github.io/parts/battery-pack/#op10)[**電池モジュール・パック**OP30バスバー溶接 検査溶接部の3D検査キーエンス](https://ygms3208.github.io/parts/battery-pack/#op30)[**駆動モータ ステータ**OP10電磁鋼板打抜き・積層 検査形状・バリキーエンス](https://ygms3208.github.io/parts/traction-motor-stator/#op10)[**駆動モータ ステータ**OP50端末溶接 検査溶接部の3D検査キーエンス](https://ygms3208.github.io/parts/traction-motor-stator/#op50)[**モータシャフト（中空）・レゾルバ**OP60ロータコア・レゾルバ圧入 検査レゾルバの向き・位相キーエンス](https://ygms3208.github.io/parts/motor-shaft-resolver/#op60)

### 電装・電子6

[**ワイヤハーネス**OP50導通・嵌合検査 検査外観・色キーエンス](https://ygms3208.github.io/parts/wire-harness/#op50)[**ワイヤハーネス**OP60外観・寸法検査 検査外観 |](https://ygms3208.github.io/parts/wire-harness/#op60)[**ヘッドランプ**OP10アウターレンズ成形 検査異物・ウェルド・傷キーエンス](https://ygms3208.github.io/parts/headlamp/#op10)[**ヘッドランプ**OP70光軸・配光検査 検査点灯・外観キーエンス](https://ygms3208.github.io/parts/headlamp/#op70)[**コネクタ（端子・ハウジング）**OP10端子プレス 検査形状・寸法キーエンス](https://ygms3208.github.io/parts/connector/#op10)[**コネクタ（端子・ハウジング）**OP40組立・検査 検査外観 |](https://ygms3208.github.io/parts/connector/#op40)

### 内装・安全部品5

[**シート**OP30フレーム溶接 検査ビード検査 |](https://ygms3208.github.io/parts/seat/#op30)[**シート**OP100機能検査 検査外観 |](https://ygms3208.github.io/parts/seat/#op100)[**インストルメントパネル**OP70検査 検査外観キーエンス](https://ygms3208.github.io/parts/instrument-panel/#op70)[**ドアトリム**OP50検査 検査外観 |](https://ygms3208.github.io/parts/door-trim/#op50)[**エアバッグ**OP70検査 検査外観 |](https://ygms3208.github.io/parts/airbag/#op70)

### 外装・ガラス4

[**フロントウインドシールド（合わせガラス）**OP70検査・部品付け 検査傷・異物 |](https://ygms3208.github.io/parts/windshield/#op70)[**サイド・リアガラス（強化ガラス）**OP40検査 検査外観 |](https://ygms3208.github.io/parts/side-and-rear-glass/#op40)[**ウェザーストリップ**OP60検査 検査断面形状・外観キーエンス](https://ygms3208.github.io/parts/weatherstrip/#op60)[**ラジエータグリル（めっき樹脂）**OP40検査 検査外観 |](https://ygms3208.github.io/parts/radiator-grille/#op40)

### タイヤ・ホイール2

[**タイヤ**OP70検査 検査外観 |](https://ygms3208.github.io/parts/tire/#op70)[**アルミホイール**OP90最終検査 検査外観 |](https://ygms3208.github.io/parts/aluminum-wheel/#op90)

### 締結・共通部品1

[**高強度ボルト**OP60全数選別 検査回転ガラステーブル式の寸法・外観選別 |](https://ygms3208.github.io/parts/high-strength-bolt/#op60)

### 舶用4ストローク中速機関2

[**中速機関シリンダヘッド**OP30砂落とし・ショット 検査内視鏡による水路内の残砂確認 |](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-head/#op30)[**中速機関主軸受メタル**OP70最終検査 検査内面の傷・めっきむら |](https://ygms3208.github.io/parts/medium-speed-engine-main-bearing/#op70)

### 大型過給機・燃料噴射・排ガス処理1

[**舶用SCR脱硝装置（反応器・触媒）**OP20乾燥・焼成 検査端面のセルのつぶれ・割れ |](https://ygms3208.github.io/parts/marine-scr-denox-system/#op20)

### ガスタービン・ガスエンジン発電1

[**ガスエンジン 副室・ガス供給弁**OP40副室の検査 検査噴孔の位置・径 |](https://ygms3208.github.io/parts/gas-engine-prechamber-gas-valve/#op40)

### 機体構造・降着装置2

[**主翼リブ（一体削り出し）**OP50バリ取り・縁の仕上げ 検査縁と傷の外観検査オムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/wing-rib/#op50)[**チタンファスナ（航空機用ボルト）**OP60検査・試験 検査寸法・外観の全数検査オムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/titanium-fastener/#op60)

### インプラント10

[**人工股関節ステム**OP50研磨・刻印 検査刻印の読み取りオムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/hip-stem/#op50)[**人工股関節ステム**OP70最終検査 検査外観オムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/hip-stem/#op70)[**骨接合スクリュー**OP20主軸移動形自動旋盤での加工 検査ねじ形状の画像測定オムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/bone-screw/#op20)[**骨接合スクリュー**OP30バリ取り 検査拡大での外観検査オムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/bone-screw/#op30)[**骨接合スクリュー**OP60最終検査 検査外観（全数）オムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/bone-screw/#op60)[**歯科インプラント**OP10主軸移動形自動旋盤での加工 検査ねじ・外形の画像測定オムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/dental-implant/#op10)[**歯科インプラント**OP50最終検査 検査外観オムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/dental-implant/#op50)[**人工膝関節（大腿骨コンポーネント）**OP60検査・包装・滅菌 検査曲面の傷・外観（全数）オムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/knee-femoral/#op60)[**椎弓根スクリュー（脊椎固定）**OP20ねじ・受けの旋削 検査ねじの形（投影）オムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/pedicle-screw/#op20)[**椎弓根スクリュー（脊椎固定）**OP60検査・試験 検査寸法・外観（全数）オムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/pedicle-screw/#op60)

### 手術器具2

[**骨用ドリル（手術用）**OP30溝・刃先の研削 検査刃先の角度・丸みオムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/bone-drill/#op30)[**骨用ドリル（手術用）**OP60検査・切れ味の試験 検査刃先・外観（全数）オムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/bone-drill/#op60)

### 半導体製造装置の部品1

[**シャワーヘッド（ガス分散板）**OP20小径の穴あけ 検査穴の数・径（画像）オムロン・キーエンス・コグネックス](https://ygms3208.github.io/parts/showerhead/#op20)

---
出典：製造工程図鑑「画像検査装置」https://ygms3208.github.io/equipment/vision-inspection-system/（更新 2026-12-01、CC BY-NC 4.0）
