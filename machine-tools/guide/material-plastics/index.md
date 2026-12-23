---
title: "エンジニアリングプラスチックとは｜特徴・成分・硬さと削り方、切削条件の目安｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/material-plastics/
description: "エンジニアリングプラスチック（切削加工に使う樹脂）の特徴と削り方。軽く、すべりがよく、絶縁する。成分・硬さ・熱伝導率、旋削・エンドミル・ドリルの切削条件の目安、トラブルと対策、この材料でつくる部品。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-05
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# エンジニアリングプラスチック（POM・PEEK・MCナイロン）：特徴と削り方（切削条件の目安・トラブル対策）

**答え：**POM（ポリアセタール）・PEEK・MCナイロンは、削り出しでよく使う樹脂（エンジニアリングプラスチック）。軽く、すべりがよく、絶縁する。POM は寸法が安定して削りやすく、歯車・すべり部品に。PEEK は 250℃前後まで使え、半導体装置・医療に。MCナイロンは丈夫で大きな部品に。金属と違い、熱でやわらかくなり、温度や水分で寸法が変わる。

## エンジニアリングプラスチックとは

| 項目 | 内容 |
|---|---|
| 分類 | 切削加工に使う樹脂 |
| 規格 | （材料メーカーの規格） |
| 呼び方・別名 | エンプラ・ジュラコン・ポリアセタール |
| 削りやすさ（目安） | ●●●●○ （S45C の焼ならし材を ●●●○○ としたときの目安） |

## 成分と性質（目安）

| 元素・規定 | 範囲（質量%） |
|---|---|
| POM | ポリアセタール（ホモ・コポリマー） |
| PEEK | ポリエーテルエーテルケトン |
| MCナイロン | 注型ナイロン（PA6 系） |

| 性質 | 値（目安） |
|---|---|
| 密度 | POM 約1.41、PEEK 約1.30、MCナイロン 約1.16 g/cm³ |
| 線膨張係数 | 金属の数倍〜10倍（例：POM 約100×10⁻⁶ /K） |
| 連続使用温度（目安） | POM 約100℃、PEEK 約250℃、MCナイロン 約120℃ |
| 吸水 | ナイロンは吸水で寸法が変わる |

**規格の値**成分と機械的性質は代表的な規格の値・代表値で、形状・寸法・質別で変わる。図面の指示、ミルシート（材料証明書）、最新の JIS を優先する。

## エンジニアリングプラスチックの削り方のポイント

- 鋭い刃先と大きなすくい角・逃げ角で、こすらずに切る。熱で溶けると面がむしれ、寸法も変わる。
- クーラントは使わないか、エアブローで冷やすことが多い（材料と寸法による）。
- クランプで変形しやすく、外すと戻る。クランプ力を弱く、受けの面を広く。
- 温度で寸法が大きく変わる。測る温度（20℃）をそろえ、加工直後に測らない。ナイロンは吸水で寸法が変わる。
- PEEK の強化品（ガラス・炭素繊維入り）は工具を摩耗させる。超硬・ダイヤモンドコートを使う。

## 切削条件の目安

コーテッド超硬などの一般的な工具で、剛性のある機械とクーラントを使う場合の出発点。工具メーカーの推奨値を優先し、試し加工で詰める。回転数は「回転数＝1000×切削速度÷（π×直径）」で求める（[切削条件の決め方と計算](https://ygms3208.github.io/machine-tools/guide/cutting-conditions/)）。

| 加工 | 工具 | 切削速度 Vc（m/min） | 送りなど |
|---|---|---|---|
| 旋削（POM） | 超硬・ハイス（鋭い刃先） | 150〜500 | 送り 0.05〜0.3 mm/rev |
| エンドミル（POM・PEEK） | 超硬（樹脂用・1〜2枚刃） | 150〜500 | 1刃 0.05〜0.15 mm |
| ドリル | 超硬・ハイス | 50〜150 | 送り 0.1〜0.3 mm/rev |

## よくあるトラブルと対策

| 症状 | 主な原因 | 対策 |
|---|---|---|
| 面が溶ける・むしれる | 熱、刃先の鈍り | 鋭い刃先、速度・送りの見直し、エアで冷やす |
| 寸法が測るたびに違う | 温度・吸水 | 20℃で測る、ならしてから仕上げる |
| バリ・ひげ | 粘り | 鋭い刃先、抜け際の工夫 |

## 熱処理と仕上げ

アニール（応力を抜く熱処理）を加工前・荒加工後にすると、仕上げ後のそりが減る（材料メーカーの推奨温度で）。

## エンジニアリングプラスチック（またはその仲間）でつくる部品

この図鑑の部品のうち、材料にエンジニアリングプラスチックかその仲間（樹脂）を含むもの（9件、最大14件を表示）。部品ごとに、どの工程でどんな設備を使うかを図解している。

- [ADASカメラ（前方センシング）](https://ygms3208.github.io/parts/adas-camera/)レンズ・イメージセンサ・基板・樹脂／金属筐体
- [データセンター用気中遮断器（ACB）](https://ygms3208.github.io/parts/air-circuit-breaker/)銅（導体）・銀系の複合接点・ガラス繊維入り熱硬化性樹脂（BMC・SMC）・鋼板
- [エアバッグ](https://ygms3208.github.io/parts/airbag/)ナイロン66基布・インフレータ（高圧容器・ガス発生剤）
- [データセンター用自動切替開閉器（ATS）](https://ygms3208.github.io/parts/automatic-transfer-switch/)銅導体・銀系接点・熱硬化性樹脂成形品・鋼板
- [ブレーキパッド](https://ygms3208.github.io/parts/brake-pad/)鋼板（バックプレート）＋摩擦材（繊維・摩擦調整材・フェノール樹脂・充填材）
- [データセンター用低圧配電盤（発電機盤・閉鎖形）](https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/)鋼板（SPCC・SECC・溶融亜鉛めっき鋼板）・銅ブスバー（C1100）・絶縁物（ガラス繊維入り樹脂・エポキシ）
- [同期発電機 固定子巻線・真空加圧含浸](https://ygms3208.github.io/parts/generator-stator-winding-vpi/)固定子鉄心・丸線（エナメル線）または形巻コイル・絶縁紙・ウェッジ（ガラスエポキシ）・含浸樹脂（エポキシ・ポリエステル）
- [船尾管軸受・シール](https://ygms3208.github.io/parts/stern-tube-bearing-seal/)軸受：鋳鉄・鋼の裏金＋ホワイトメタル（油潤滑）、樹脂（水潤滑）／シール：ゴム（フッ素ゴムなど）＋クロム鋼のライナ
- [ワイヤハーネス](https://ygms3208.github.io/parts/wire-harness/)銅（アルミ）電線・圧着端子（黄銅・Cu合金）・樹脂コネクタ

## 似た材料との違い

| 材料 | 違い |
|---|---|
| [A6061](https://ygms3208.github.io/machine-tools/guide/material-a6061/) | 金属で軽い材料。強さと寸法の安定が要るならアルミ |

## エンジニアリングプラスチックのよくある質問

**Q. 樹脂の部品に公差 ±0.01mm は出せる？**

小さな部品なら出せることもあるが、温度・吸水・クランプの変形で動く。測定条件と使用環境まで含めて、公差の決め方を相談する（目安）。

ほかの材料との比べ方は[被削材の選び方と削りやすさ比較](https://ygms3208.github.io/machine-tools/guide/work-materials/)、工具の材種とコーティングは[切削工具の種類・材種と傷み方](https://ygms3208.github.io/machine-tools/guide/cutting-tools/)へ。

## ほかのガイド

- [被削材の選び方と削りやすさ比較：鋼・ステンレス・アルミ・チタン・樹脂 WORK MATERIALS](https://ygms3208.github.io/machine-tools/guide/work-materials/)

- [S45C：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: S45C](https://ygms3208.github.io/machine-tools/guide/material-s45c/)

- [SS400：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SS400](https://ygms3208.github.io/machine-tools/guide/material-ss400/)

- [SCM435：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SCM435](https://ygms3208.github.io/machine-tools/guide/material-scm435/)

- [SCM415・SCM420（浸炭鋼）：特徴と削り方（切削条件の目安・トラブル対策） WORK MATERIAL: SCM415](https://ygms3208.github.io/machine-tools/guide/material-scm415/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「エンジニアリングプラスチック（POM・PEEK・MCナイロン）：特徴と削り方（切削条件の目安・トラブル対策）」https://ygms3208.github.io/machine-tools/guide/material-plastics/（更新 2026-12-05、CC BY-NC 4.0）
