---
title: "フレクスプラインの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/flexspline/
description: "ロボットの手首や小形の関節で使う減速機の中心部品。薄いコップ形で、開いた側の外周に細かい歯があり、中のだ円のカムで少したわませて、外の歯車と2か所でかみ合わせる。歯数の差が2枚だけなので、1段で1/50〜1/160の大きな減速になる。壁厚は0.5mm前後で、たわみを何億回も繰り返す。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[産業用ロボットの部品](https://ygms3208.github.io/systems/robot-components/)

# フレクスプラインの製造工程

波動歯車装置（フレクスプライン）

高強度の合金鋼（SNCM など）

（図：波動歯車装置（フレクスプライン）のイメージ（模式図））

- 工程：6
- 加工・生産設備：8
- 検査・測定：6
- 業界 ロボット・半導体製造装置

ロボットの手首や小形の関節で使う減速機の中心部品。薄いコップ形で、開いた側の外周に細かい歯があり、中のだ円のカムで少したわませて、外の歯車と2か所でかみ合わせる。歯数の差が2枚だけなので、1段で1/50〜1/160の大きな減速になる。壁厚は0.5mm前後で、たわみを何億回も繰り返す。

## つくり方の勘どころ

- 薄い壁を何億回もたわませる: 壁の厚さのむらや、削った跡の小さな傷は、疲労割れの起点になる。壁を均一に薄く削り、表面を滑らかに仕上げる。
- 小さな歯: モジュール0.2〜0.5mm前後の細かい歯を、たわんだ状態でかみ合う専用の歯形でつくる。
- 削ってから焼入れしない: 薄い部品は焼入れで大きくゆがむ。強さを出してから削る（調質材を削る）か、ひずみの小さい処理を選ぶ。
- 減速比と角度の精度: ロボットの先端の位置を決めるため、角度の伝達誤差（目安で1分前後以下）を測る。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 波動歯車装置（フレクスプライン）の工程と設備

### OP10 鍛造・調質（鍛造）

素材を鍛造してコップに近い形にし、焼入れ・焼戻しで強さを出しておく。

- **設備**：[冷間鍛造プレス](https://ygms3208.github.io/equipment/cold-forging-press/)、[真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さ

### OP20 薄肉の旋削（切削）

内外径を削り、壁を0.5mm前後まで均一に薄くする。たわまないよう、内側から支えながら削る。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：[真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)
- **管理ポイント**：壁厚、壁厚のむら

### OP30 歯切り（歯車）

開いた側の外周に、小さな歯をホブまたは歯車形削りで切る。

- **設備**：[ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)、[ギヤシェーパ（歯車形削り盤）](https://ygms3208.github.io/equipment/gear-shaping-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：歯の精度

### OP40 底の加工・表面の仕上げ（切削）

底の取付け穴を加工し、壁の表面を整えて傷を取り除く。

- **設備**：[小型高速マシニングセンタ](https://ygms3208.github.io/equipment/compact-machining-center/)、[バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：傷がないこと

### OP50 組立（組立）

だ円のカム（ウェーブジェネレータ）と外の歯車（サーキュラスプライン）を組み、グリースを入れる。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：グリースの量

### OP60 角度伝達・寿命の試験（検査）

入力と出力の角度を比べて伝達誤差とがたを測り、開発時は寿命試験を行う。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)、[疲労・耐久試験機](https://ygms3208.github.io/equipment/fatigue-testing-machine/)
- **管理ポイント**：角度伝達誤差、がた

## この部品で使う設備

加工・生産設備

- [冷間鍛造プレス](https://ygms3208.github.io/equipment/cold-forging-press/)

- [真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)

- [ギヤシェーパ（歯車形削り盤）](https://ygms3208.github.io/equipment/gear-shaping-machine/)

- [小型高速マシニングセンタ](https://ygms3208.github.io/equipment/compact-machining-center/)

- [バリ取り装置](https://ygms3208.github.io/equipment/deburring-machine/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

検査・測定・試験機

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [真円度・円筒形状測定機](https://ygms3208.github.io/equipment/roundness-measuring-machine/)

- [歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)

- [疲労・耐久試験機](https://ygms3208.github.io/equipment/fatigue-testing-machine/)

## 波動歯車装置（フレクスプライン）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[ホブ盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)

---
出典：製造工程図鑑「フレクスプラインの製造工程」https://ygms3208.github.io/parts/flexspline/（更新 2026-12-01、CC BY-NC 4.0）
