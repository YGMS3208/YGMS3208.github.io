---
title: "鍛造の種類と選び方｜熱間・温間・冷間鍛造の違い、型鍛造と自由鍛造、精度・削り代・抜き勾配・鍛流線｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/forging-types/
description: "鍛造の種類と選び方。熱間・温間・冷間鍛造の温度・精度・用途の違い、型鍛造（バリあり・密閉）と自由鍛造・リングローリング・パーツフォーマ、鍛流線と強さ、抜き勾配と削り代、トリム・熱処理・機械加工へのつなぎ方。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-04
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 鍛造の種類と選び方：熱間・温間・冷間、型鍛造と自由鍛造、精度と削り代

鍛造は、素材を型や金敷で押しつぶして形をつくり、内部の組織を緻密にして強くする加工。温度で熱間・温間・冷間、型の使い方で型鍛造・自由鍛造・リングローリングに分かれる。熱間は大物・複雑な形、冷間は小物・高精度で、削り代と抜き勾配が加工の工数を決める。

**答え：**鍛造の選び方は、**大きさと形・必要な精度・数**で決まる。大物・複雑な形は熱間（鋼で約1,100〜1,250℃）、ボルトや小さな軸は冷間（常温）で精度よく、その中間を温間で。熱間型鍛造は ±0.5〜1mm 前後、冷間は ±0.05〜0.1mm 前後が精度の目安で、精度の要る面は削り代を残して機械加工で仕上げる。

## 種類と特徴

| 種類 | やり方 | 精度の目安 | 代表的な部品 |
|---|---|---|---|
| 熱間型鍛造 | 加熱した素材を上下の型で押しつぶす（バリを出して形を満たす） | ±0.5〜1mm | クランクシャフト・コンロッド・ハブ・ナックル |
| 自由鍛造 | 金敷とたたく工具で少しずつ形をつくる | 大きい（削り代も大きい） | 大型の軸・リングの素材・船の軸 |
| リングローリング | 穴をあけた素材をローラで広げてリングにする | 中程度 | 軸受の輪・ジェットエンジンのケース・旋回輪 |
| 温間鍛造 | 約600〜900℃で成形 | ±0.1〜0.3mm | 等速ジョイントの部品・歯車の素材 |
| 冷間鍛造（圧造） | 常温で押し出し・据え込み | ±0.05〜0.1mm | ボルト・ナット・小さな軸・スプライン |

設備は[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)・[自由鍛造プレス](https://ygms3208.github.io/equipment/open-die-forging-press/)・[リングローリングミル](https://ygms3208.github.io/equipment/ring-rolling-mill/)・[冷間鍛造プレス](https://ygms3208.github.io/equipment/cold-forging-press/)・[パーツフォーマ](https://ygms3208.github.io/equipment/cold-former/)・[アプセッタ](https://ygms3208.github.io/equipment/electric-upsetter/)。加工法の全体は[鍛造とは](https://ygms3208.github.io/methods/forging/)へ。

## 鍛造品が強い理由（鍛流線）

鍛造では、金属の組織が形に沿って流れるように並ぶ（鍛流線）。途切れずに流れていると、疲れと衝撃に強い。丸棒から削り出すと鍛流線が切れるので、繰り返しの力を受けるクランクシャフト・コンロッド・ランディングギアは鍛造でつくる。

（図：鍛造では、金属の組織が形に沿って流れるように並ぶ（鍛流線、右）。丸棒から削り出すと流れが角で切れ（左）、そこから疲れの割れが始まりやすい。繰り返しの力を受けるクランクシャフト・コンロッド・ランディングギアは鍛造でつくる。）

## 機械加工へのつなぎ方

| 項目 | 目安 | 加工への影響 |
|---|---|---|
| 抜き勾配 | 熱間で外側 3〜7°（冷間はほぼ 0〜1°） | 勾配のある面を基準にしない。精度の要る面は削り代を |
| 削り代 | 熱間で片側 1.5〜3mm 前後（大きさによる） | 削る時間・工具寿命。黒皮の下まで1回で |
| バリとトリム | バリはトリムプレスで抜く | トリムの跡の残りが加工の基準・クランプに当たらないか |
| 熱処理 | 焼ならし・調質（または鍛造後の直接焼入れ） | 削りやすさと硬さのばらつき |

鍛造品の削り方は[S45C](https://ygms3208.github.io/machine-tools/guide/material-s45c/)・[SCM435](https://ygms3208.github.io/machine-tools/guide/material-scm435/)・[浸炭鋼](https://ygms3208.github.io/machine-tools/guide/material-scm415/)のページにもまとめている。

## 鍛造を使う部品

この図鑑の部品のうち、工程でこれらの設備を使うもの（56件、最大12件を表示）。部品ごとに、工程の順番と設備を図解している。

- [転がり軸受（深溝玉軸受）](https://ygms3208.github.io/parts/ball-bearing/)パーツフォーマ（冷間圧造機）・熱間鍛造プレス
- [ブリスク（一体翼車）](https://ygms3208.github.io/parts/blisk/)熱間鍛造プレス
- [カムシャフト](https://ygms3208.github.io/parts/camshaft/)パーツフォーマ（冷間圧造機）
- [コネクティングロッド](https://ygms3208.github.io/parts/connecting-rod/)熱間鍛造プレス
- [クランクシャフト](https://ygms3208.github.io/parts/crankshaft/)熱間鍛造プレス
- [CVTプーリ](https://ygms3208.github.io/parts/cvt-pulley/)熱間鍛造プレス
- [CVTスチールベルト](https://ygms3208.github.io/parts/cvt-steel-belt/)リング圧延機（薄帯）
- [コモンレール・高圧燃料ポンプ（ディーゼル）](https://ygms3208.github.io/parts/diesel-common-rail/)熱間鍛造プレス
- [ドライブシャフト（等速ジョイント）](https://ygms3208.github.io/parts/driveshaft-cv-joint/)冷間鍛造プレス・パーツフォーマ（冷間圧造機）・熱間鍛造プレス
- [e-Axle減速機ギヤ](https://ygms3208.github.io/parts/e-axle-reduction-gear/)熱間鍛造プレス
- [電動コンプレッサ（スクロール）](https://ygms3208.github.io/parts/electric-compressor/)熱間鍛造プレス
- [電動パワーステアリング（ラック＆ピニオン）](https://ygms3208.github.io/parts/electric-power-steering/)冷間鍛造プレス

## 鍛造のよくある質問

**Q. 鋳造と鍛造、どちらが強い？**

同じ材料なら鍛造のほうが、内部の巣がなく鍛流線もあるので、疲れと衝撃に強いことが多い。鋳造は複雑な中空の形（ケース・ブロック）に向く。

**Q. 型鍛造の型はどのくらいもつ？**

材料・温度・形で大きく違い、数千〜数万ショットが目安。型の摩耗で寸法が変わるので、肉盛りや再加工で直しながら使う。

## ほかのガイド

- [塑性加工とは：種類・冷間と熱間・切削との違いと選び方 METAL FORMING BASICS](https://ygms3208.github.io/machine-tools/guide/forming-basics/)

- [せん断・打抜き：クリアランス・切り口・抜き力の計算とファインブランキング SHEARING & BLANKING](https://ygms3208.github.io/machine-tools/guide/shearing/)

- [曲げ加工：プレスブレーキの V 幅・曲げ力・スプリングバック・展開長 BENDING](https://ygms3208.github.io/machine-tools/guide/bending/)

- [深絞り：絞り比・ブランク径・しわと割れ・再絞りとしごき DEEP DRAWING](https://ygms3208.github.io/machine-tools/guide/deep-drawing/)

- [プレス機械と金型：機械式・サーボ・油圧の違い、能力・ダイハイト・SPM、順送とトランスファ PRESS MACHINES & DIES](https://ygms3208.github.io/machine-tools/guide/press-machines/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「鍛造の種類と選び方：熱間・温間・冷間、型鍛造と自由鍛造、精度と削り代」https://ygms3208.github.io/machine-tools/guide/forging-types/（更新 2026-12-04、CC BY-NC 4.0）
