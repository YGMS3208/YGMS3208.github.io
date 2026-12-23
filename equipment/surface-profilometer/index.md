---
title: "表面粗さ・輪郭形状測定機とは｜仕組みと使われる部品・工程｜製造工程図鑑"
url: https://ygms3208.github.io/equipment/surface-profilometer/
description: "触針で表面をなぞり、粗さや断面の輪郭を測る。表面粗さ・輪郭形状測定機の仕組みと使われる部品・工程を図で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
寸法・形状測定

# 表面粗さ・輪郭形状測定機

触針で表面をなぞり、粗さや断面の輪郭を測る。

- 工程で使用：29
- 部品：27
- 系統：13

（図：表面粗さ・輪郭形状測定機の原理図（模式図））

## 表面粗さ・輪郭形状測定機のしくみと使われ方

先端がダイヤモンドの触針で表面を一定の速さでなぞり、上下の動きを検出器で拾って凹凸を記録する測定機である。細かい凹凸を評価する粗さ測定と、半径・角度・溝形などの断面形状を評価する輪郭形状測定があり、両方を1台で行う機種もある。得られた断面曲線をフィルタで波長ごとに分け、算術平均粗さRaなどを計算する。

図鑑では、[シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)のボアホーニング面で、負荷曲線から求めるRk（中心部の高さ）、Rpk（突き出た山の高さ）、Rvk（油だまりとなる谷の深さ）を測る。[クランクシャフト](https://ygms3208.github.io/parts/crankshaft/)のラッピング（マイクロフィニッシュ）、[ハブベアリング（第3世代）](https://ygms3208.github.io/parts/hub-bearing/)の超仕上げ、[ショックアブソーバ](https://ygms3208.github.io/parts/shock-absorber/)の[ピストン](https://ygms3208.github.io/parts/piston/)ロッドの粗さ、[電動パワーステアリング（ラック＆ピニオン）](https://ygms3208.github.io/parts/electric-power-steering/)のボールねじ溝形状の確認にも使う。

摺動面や転がり面では、粗さが摩擦・摩耗・油膜の保持に直結するため、仕上げ工程ごとに抜取で確認する。触針の先端半径、測定長さ、フィルタの条件で値が変わるため、図面で指定された条件で測ることが重要である。接触式のため傷つきやすい面や細い穴の奥には向かない場合があり、光学式の非接触測定機と使い分ける。

## 代表メーカー（例）

この設備分野でよく知られるメーカーの例です。並びは五十音・アルファベット順で、推奨や順位を示すものではありません。

[Jenoptik](https://ygms3208.github.io/search/?q=Jenoptik)[ミツトヨ](https://ygms3208.github.io/search/?q=%E3%83%9F%E3%83%84%E3%83%88%E3%83%A8)[東京精密](https://ygms3208.github.io/search/?q=%E6%9D%B1%E4%BA%AC%E7%B2%BE%E5%AF%86)

## 使われている部品と工程

### エンジン2

[**シリンダーブロック**OP110ボアホーニング 検査クロスハッチ角、Rk・Rpk・Rvk東京精密・ミツトヨ・Jenoptik](https://ygms3208.github.io/parts/cylinder-block/#op110)[**クランクシャフト**OP140ラッピング（マイクロフィニッシュ） 検査表面粗さ東京精密・ミツトヨ](https://ygms3208.github.io/parts/crankshaft/#op140)

### 駆動系1

[**CVTプーリ**OP60超仕上げ 検査粗さ東京精密・ミツトヨ](https://ygms3208.github.io/parts/cvt-pulley/#op60)

### シャシー3

[**ショックアブソーバ**OP20ピストンロッド 検査ロッド粗さ東京精密・ミツトヨ](https://ygms3208.github.io/parts/shock-absorber/#op20)[**ハブベアリング（第3世代）**OP50超仕上げ 検査粗さ東京精密](https://ygms3208.github.io/parts/hub-bearing/#op50)[**電動パワーステアリング（ラック＆ピニオン）**OP30ボールねじ溝加工 検査溝形状東京精密・ミツトヨ](https://ygms3208.github.io/parts/electric-power-steering/#op30)

### 舶用2ストローク低速主機3

[**舶用クランク軸（組立式）**OP100主軸・ピンの研磨 検査可搬式粗さ計東京精密・ミツトヨ](https://ygms3208.github.io/parts/marine-crankshaft-semi-built/#op100)[**低速機関シリンダライナ**OP90内面ホーニング 検査内面の粗さ（可搬式）東京精密・ミツトヨ](https://ygms3208.github.io/parts/low-speed-engine-cylinder-liner/#op90)[**クロスヘッド（ピン・シュー）**OP50超仕上げ 検査軸受面の粗さ東京精密・ミツトヨ](https://ygms3208.github.io/parts/low-speed-engine-crosshead/#op50)

### 舶用4ストローク中速機関3

[**中速機関シリンダヘッド**OP100弁座の仕上げ 検査弁座の角度・輪郭東京精密・ミツトヨ](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-head/#op100)[**中速機関コンロッド（斜め割り・マリン形）**OP60セレーション・合わせ面の加工 検査セレーションの歯形（輪郭）東京精密・ミツトヨ](https://ygms3208.github.io/parts/medium-speed-engine-connecting-rod/#op60)[**中速機関シリンダライナ**OP90ホーニング 検査プラトー粗さ（Rk・Rpk・Rvk）東京精密・ミツトヨ](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-liner/#op90)

### 舶用推進系1

[**固定ピッチプロペラ**OP70研削・研磨 検査可搬式粗さ計東京精密・ミツトヨ](https://ygms3208.github.io/parts/fixed-pitch-propeller/#op70)

### 治具・金型・成形ロール2

[**高精度治具（加工・検査治具）**OP90精度測定・検査成績書 検査当たり面の粗さ・形状Jenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/precision-jig/#op90)[**フォーミングロール（ロール成形用）**OP80形状測定 検査外形の輪郭形状Jenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/roll-forming-rolls/#op80)

### 航空エンジン部品1

[**ブリスク（一体翼車）**OP50表面の仕上げ・ピーニング 検査面粗さJenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/blisk/#op50)

### 油圧・旋回・走行3

[**油圧シリンダ**OP20チューブ内面の仕上げ 検査内面の面粗さJenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/hydraulic-cylinder/#op20)[**油圧シリンダ**OP40ロッドの研削・めっき 検査面粗さJenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/hydraulic-cylinder/#op40)[**油圧ポンプ（斜板式ピストンポンプ）**OP40穴のホーニング・摺動面のラッピング 検査平面度・面粗さJenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/hydraulic-pump-block/#op40)

### 台車・輪軸1

[**鉄道車軸・輪軸**OP50研削 検査面粗さJenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/railway-axle/#op50)

### インプラント5

[**人工股関節ステム**OP30テーパの仕上げ 検査面粗さJenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/hip-stem/#op30)[**人工股関節ステム**OP40表面処理 検査粗さJenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/hip-stem/#op40)[**骨接合スクリュー**OP60最終検査 検査ねじ山の輪郭Jenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/bone-screw/#op60)[**歯科インプラント**OP30ブラスト・酸エッチング 検査表面の粗さJenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/dental-implant/#op30)[**人工膝関節（大腿骨コンポーネント）**OP40曲面の研削・研磨 検査面粗さJenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/knee-femoral/#op40)

### 産業用ロボットの部品1

[**波動歯車装置（フレクスプライン）**OP40底の加工・表面の仕上げ 検査壁の面粗さJenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/flexspline/#op40)

### 半導体製造装置の部品3

[**真空チャンバ（半導体製造装置）**OP30仕上げ加工 検査シール面の面粗さJenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/vacuum-chamber/#op30)[**静電チャック**OP40ラッピング 検査平面度・面粗さJenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/electrostatic-chuck/#op40)[**シャワーヘッド（ガス分散板）**OP30バリ取り・面の仕上げ 検査面粗さJenoptik・ミツトヨ・東京精密](https://ygms3208.github.io/parts/showerhead/#op30)

---
出典：製造工程図鑑「表面粗さ・輪郭形状測定機」https://ygms3208.github.io/equipment/surface-profilometer/（更新 2026-12-01、CC BY-NC 4.0）
