---
title: "歯切り・歯車加工とは｜種類・工程と部品の例を図解｜製造工程図鑑"
url: https://ygms3208.github.io/methods/gear-cutting/
description: "歯切り・歯車加工とは、歯車の素材（ギヤブランク）に歯を削り出す歯切りと、焼入れ後の歯面を研削などで仕上げる工程を合わせた、歯車をつくる一連の加工である。変速機やデフ、EVの減速機で動力を静かに確実に伝えるため…"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 歯切り・歯車加工

歯切り・歯車加工とは、歯車の素材（ギヤブランク）に歯を削り出す歯切りと、焼入れ後の歯面を研削などで仕上げる工程を合わせた、歯車をつくる一連の加工である。変速機やデフ、EVの減速機で動力を静かに確実に伝えるため、μm単位の歯形精度が求められる。

- 工程：17
- 部品：8
- 設備：16

## 仕組み

自動車の歯車の多くは、歯の輪郭がインボリュート曲線（円に巻いた糸をほどくとき、糸の先端が描く曲線）でできている。インボリュート歯車は、中心距離が少しずれてもかみ合いが滑らかに保たれる。歯の大きさはモジュール（基準円の直径を歯数で割った値）で表す。

量産の歯切りは主に「創成」で行う。ホブ（ねじ状に刃を並べた工具）などの工具を、相手の歯車とかみ合うように工作物と同期させて回し、その運動の軌跡で歯形を削り出す。モジュールと圧力角が同じなら、1本の工具で歯数の違う歯車を加工できる。

一般的な工程は、ブランクの旋削→歯切り→面取り・バリ取り→シェービング→浸炭焼入れ→内径・端面研削→歯面研削またはギヤホーニングの順である。焼入れで歯形がわずかにゆがむ（熱処理ひずみ）ため、焼入れ前の仕上げで変化を見込み、焼入れ後の仕上げで取り除く。

## 主な種類と違い

| 種類 | 原理・型 | 向いている部品 | 特徴 |
|---|---|---|---|
| ホブ切り | ねじ状の工具（ホブ）と工作物を同期回転させて歯を創成する | [変速機ギヤ](https://ygms3208.github.io/parts/transmission-gear/)、[変速機シャフト](https://ygms3208.github.io/parts/transmission-shaft/)、[e-Axle減速機ギヤ](https://ygms3208.github.io/parts/e-axle-reduction-gear/)、[動力分割機構（遊星歯車）](https://ygms3208.github.io/parts/power-split-device/) | 外歯の平歯車・はすば歯車の量産の主力で、生産性が高い |
| 歯車形削り | 歯車形の工具を往復させながら工作物と同期回転させる（ギヤシェーパ） | 変速機ギヤ（段付き・内歯） | ホブでは工具が干渉する段付きの歯や内歯を加工できる |
| ギヤスカイビング | 傾けた歯車形の工具と工作物を高速で同期回転させて削る | 動力分割機構（遊星歯車）のリングギヤ | 内歯を歯車形削りより高能率に加工できる |
| ブローチ加工 | 歯形の刃を並べた長い工具を通し、1回で歯やスプラインをつくる | 変速機ギヤ（内径スプライン）、[電動パワーステアリング（ラック＆ピニオン）](https://ygms3208.github.io/parts/electric-power-steering/) | 生産性が非常に高いが、工具は専用品で高価 |
| シェービング | 歯面をわずかに削る工具とかみ合わせ、焼入れ前に歯面を仕上げる | 変速機ギヤ | クラウニング（歯すじの中央をわずかにふくらませる修整）を付け、熱処理ひずみを見込む |
| 歯車研削・ギヤホーニング | 焼入れ後の歯面を、ねじ状砥石の連続創成研削や内歯状の砥石で仕上げる | 変速機ギヤ、e-Axle減速機ギヤ、動力分割機構（遊星歯車） | 熱処理ひずみを取り除き、高い歯形精度と歯面の修整を実現できる |
| ハイポイド歯切り・ラッピング | 専用機でまがりばかさ歯車を歯切りし、リングとピニオンを組でラッピングまたは研削する | [ディファレンシャルギヤ（ハイポイド）](https://ygms3208.github.io/parts/hypoid-gear/) | 軸が食い違うかさ歯車をつくり、組ごとに歯当たりを合わせる |

## 自動車部品での使われ方

- 変速機ギヤ・変速機シャフト：歯すじがねじれたはすば歯車が中心で、平歯車よりかみ合いが滑らかで静かである。ホブ切り→シェービング→浸炭焼入れ→歯面研削またはギヤホーニングの順につくる。
- ディファレンシャルギヤ（ハイポイド）：リングギヤとピニオンの軸をずらしたハイポイドギヤを、フェースホビングまたはフェースミリングで歯切りする。
- 動力分割機構（遊星歯車）：リングギヤの内歯をスカイビングやヘリカルブローチで加工する。サンギヤとピニオンはホブ切りする。
- 電動パワーステアリング（ラック＆ピニオン）：ラック歯はブローチで加工し、可変ギヤ比（VGR）ラックは冷間鍛造で成形する。
- [モータシャフト（中空）・レゾルバ](https://ygms3208.github.io/parts/motor-shaft-resolver/)：減速機につながる外スプラインを転造する。
- e-Axle減速機ギヤ：ホブ切りし、焼入れ後に連続創成研削で歯面を仕上げる。

## 管理ポイントと典型的な不良

- 歯形誤差・歯すじ誤差：歯の輪郭や歯すじが狙いからずれると、騒音や偏った当たりの原因になる。[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)で測り、JISの精度等級などで評価する。
- ピッチ誤差・振れ：歯の間隔のばらつきや回転中心のずれは、回転むらと騒音につながる。基準となる内径・端面の精度が重要である。
- 熱処理ひずみ：浸炭焼入れで歯形・歯すじ・内径が変化する。素材の等温焼鈍や、真空浸炭・[プレスクエンチ](https://ygms3208.github.io/equipment/quench-press/)などと組み合わせてばらつきを抑える。
- 歯端のバリ・打痕：歯端の角は浸炭で硬くなりすぎて欠けやすく、打痕はかみ合い音の原因になる。面取り・バリ取りで除く。
- 研削焼け：歯面研削の熱で表面が軟らかくなると、歯面の強度が落ちる。
- かみ合い騒音：組み合わせた状態での回転の伝わり方のずれ（伝達誤差）を、[歯車かみあい試験機](https://ygms3208.github.io/equipment/gear-rolling-tester/)で評価する。

## EV・電動化で変わること

EVの多くは多段の変速機を持たず、一定の減速比の減速機を使うため、1台あたりの歯車の数は減る傾向にある。一方で、エンジン音がないためギヤノイズ（かみ合い音）が目立ちやすく、モータの高回転で歯車の回転数も高くなる。

そのため、e-Axle減速機ギヤでは連続創成研削で歯形・歯すじの修整を精密に付け、研削で生じやすい歯面のねじれ（ツイスト）や、音の原因になる周期的なうねりまで抑える。熱処理ひずみの小さい真空浸炭と組み合わせ、仕上げ代を安定させることも重要である。

## 参考

- JIS B 0102-1 歯車用語―第1部：幾何形状に関する定義
- JIS B 1702-1 円筒歯車―精度等級―第1部：歯車の歯面に関する誤差の定義及び許容値

## 歯切り・歯車加工で使う設備

[歯車測定機8](https://ygms3208.github.io/equipment/gear-measuring-machine/)[ホブ盤6](https://ygms3208.github.io/equipment/gear-hobbing-machine/)[歯車研削盤6](https://ygms3208.github.io/equipment/gear-grinding-machine/)[ギヤスカイビング盤2](https://ygms3208.github.io/equipment/gear-skiving-machine/)[ギヤホーニング盤2](https://ygms3208.github.io/equipment/gear-honing-machine/)[ブローチ盤2](https://ygms3208.github.io/equipment/broaching-machine/)[5軸マシニングセンタ1](https://ygms3208.github.io/equipment/5-axis-machining-center/)[ギヤシェーパ（歯車形削り盤）1](https://ygms3208.github.io/equipment/gear-shaping-machine/)[歯車面取り・バリ取り機1](https://ygms3208.github.io/equipment/gear-chamfering-machine/)[シェービング盤1](https://ygms3208.github.io/equipment/gear-shaving-machine/)[ハイポイド歯切り盤1](https://ygms3208.github.io/equipment/hypoid-gear-cutting-machine/)[ハイポイドラッピング盤1](https://ygms3208.github.io/equipment/hypoid-gear-lapping-machine/)[転造盤1](https://ygms3208.github.io/equipment/form-rolling-machine/)[冷間鍛造プレス1](https://ygms3208.github.io/equipment/cold-forging-press/)[浸炭焼入れ炉1](https://ygms3208.github.io/equipment/carburizing-furnace/)[歯車かみあい試験機1](https://ygms3208.github.io/equipment/gear-rolling-tester/)

## この図鑑での歯切り・歯車加工の工程

### 駆動系7

[**変速機ギヤ**OP40歯切り（ホブ切り）ホブを回転させて歯を創成する。段付きギヤや内歯はシェーパやスカイビングで加工する。ホブ盤、ギヤシェーパ（歯車形削り盤）、ギヤスカイビング盤](https://ygms3208.github.io/parts/transmission-gear/#op40)[**変速機ギヤ**OP50面取り・バリ取り歯端のエッジを面取りし、バリを除く。浸炭時の角の過剰浸炭や打痕を防ぐ。歯車面取り・バリ取り機](https://ygms3208.github.io/parts/transmission-gear/#op50)[**変速機ギヤ**OP60シェービング熱処理前に歯面を削って仕上げ、クラウニングを付ける。熱処理ひずみを見込んだ形状にする。シェービング盤](https://ygms3208.github.io/parts/transmission-gear/#op60)[**変速機ギヤ**OP110歯面仕上げ（歯車研削・ギヤホーニング）焼入れ後の歯面をねじ状砥石で連続創成研削するか、内歯砥石でホーニングする。修整（クラウニング・歯形修整）で騒音を抑える。歯車研削盤、ギヤホーニング盤](https://ygms3208.github.io/parts/transmission-gear/#op110)[**変速機シャフト**OP40歯切り（一体ギヤ部）一体ギヤをホブ切りする。ホブ盤](https://ygms3208.github.io/parts/transmission-shaft/#op40)[**ディファレンシャルギヤ（ハイポイド）**OP30歯切り（ハイポイド）フェースホビングまたはフェースミリングでまがりばかさ歯車を歯切りする。ハイポイド歯切り盤](https://ygms3208.github.io/parts/hypoid-gear/#op30)[**ディファレンシャルギヤ（ハイポイド）**OP50ラッピング・研削リングとピニオンをかみ合わせてラッピングするか、歯面を研削する。ハイポイドラッピング盤、歯車研削盤](https://ygms3208.github.io/parts/hypoid-gear/#op50)

### シャシー2

[**電動パワーステアリング（ラック＆ピニオン）**OP20ラック歯加工ラック歯をブローチで加工する。可変ギヤ比（VGR）ラックは冷間鍛造で成形する。ブローチ盤、冷間鍛造プレス](https://ygms3208.github.io/parts/electric-power-steering/#op20)[**電動パワーステアリング（ラック＆ピニオン）**OP60ピニオンピニオンをホブ切り→浸炭→研削でつくる。ホブ盤、浸炭焼入れ炉、歯車研削盤](https://ygms3208.github.io/parts/electric-power-steering/#op60)

### 電動化ユニット6

[**モータシャフト（中空）・レゾルバ**OP30スプライン転造減速機とつながる外スプラインを転造する。転造盤](https://ygms3208.github.io/parts/motor-shaft-resolver/#op30)[**動力分割機構（遊星歯車）**OP30リングギヤ内歯の歯切りリングギヤの内歯をスカイビングやヘリカルブローチで加工する。ギヤスカイビング盤、ブローチ盤](https://ygms3208.github.io/parts/power-split-device/#op30)[**動力分割機構（遊星歯車）**OP40サンギヤ・ピニオンの歯切り小さなサンギヤとピニオンをホブ切りする。ホブ盤](https://ygms3208.github.io/parts/power-split-device/#op40)[**動力分割機構（遊星歯車）**OP60歯面仕上げピニオンとサンは歯面研削、リングギヤはホーニングで仕上げる。歯車研削盤、ギヤホーニング盤](https://ygms3208.github.io/parts/power-split-device/#op60)[**e-Axle減速機ギヤ**OP30歯切りホブ切りする。ホブ盤](https://ygms3208.github.io/parts/e-axle-reduction-gear/#op30)[**e-Axle減速機ギヤ**OP60歯面研削連続創成研削で仕上げ、歯面のねじれ（ツイスト）とうねりを抑える。歯車研削盤](https://ygms3208.github.io/parts/e-axle-reduction-gear/#op60)

### 舶用推進系2

[**舶用減速機歯車**OP40歯切り大型ホブ盤で歯を創成する。大きなモジュールでは総形カッタでのミーリングを使うこともある。ホブ盤、5軸マシニングセンタ](https://ygms3208.github.io/parts/marine-reduction-gear/#op40)[**舶用減速機歯車**OP70歯面研削大型の成形（プロファイル）歯車研削盤で歯面を1歯ずつ研削し、騒音と歯当たりを良くするクラウニングや歯形修整を付ける。歯車研削盤](https://ygms3208.github.io/parts/marine-reduction-gear/#op70)

---
出典：製造工程図鑑「歯切り・歯車加工」https://ygms3208.github.io/methods/gear-cutting/（更新 2026-10-19、CC BY-NC 4.0）
