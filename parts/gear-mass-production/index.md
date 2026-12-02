---
title: "量産歯車の製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/gear-mass-production/
description: "自動車の変速機・減速機、建設機械、産業用減速機、ロボットの減速機などに使う中小形の歯車を、専用のラインで月に数千〜数万個つくる。鍛造から歯切り・浸炭焼入れ・歯面研削までを流れ作業でつなぎ、工程ごとの寸法の管理と全数のかみあい検査で品質を保証する。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-06
updated: 2026-11-25
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[歯車](https://ygms3208.github.io/systems/gears/)

# 量産歯車の製造工程

量産歯車（はすば歯車）

肌焼鋼（SCr420H・SCM420H）

（図：量産歯車（はすば歯車）のイメージ（模式図））

- 工程：11
- 加工・生産設備：18
- 検査・測定：8
- 業界 機械要素・金型

自動車の変速機・減速機、建設機械、産業用減速機、ロボットの減速機などに使う中小形の歯車を、専用のラインで月に数千〜数万個つくる。鍛造から歯切り・浸炭焼入れ・歯面研削までを流れ作業でつなぎ、工程ごとの寸法の管理と全数のかみあい検査で品質を保証する。

## つくり方の勘どころ

- 工程の流れと工具: 歯切りはホブ盤（外歯）やギヤスカイビング盤（内歯）で、専用のホブや工具を使って1個あたり数十秒〜数分で削る。
- 熱処理ひずみを見込む: 浸炭焼入れで歯形やねじれ角がわずかに変わるため、焼入れ前のシェービングで変化の分を先に修整しておくか、焼入れ後に研削で取り除く。
- 全数を検査する: かみあい試験機で全数の騒音・振れを確かめ、歯車測定機で一定の間隔ごとに歯形・歯すじ・ピッチを測る。
- 工程能力で保証する: 寸法のばらつきを統計で管理し、工程能力指数（Cpk）で品質を約束する。

[歯車の種類・モジュール・精度・加工法を基礎から読む（歯車の教科書）](https://ygms3208.github.io/machine-elements/gear-guide/)

## 11の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 量産歯車（はすば歯車）の工程と設備

### OP10 素材切断・熱間鍛造（鍛造）

棒鋼を切断・加熱し、プレスで歯車の形に近いブランクに鍛造する。材料の無駄を減らし、繊維状の組織（鍛流線）を歯に沿わせて強くする。

- **設備**：[ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)、[誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)、[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：重量のばらつき、欠肉・スケール

### OP20 等温焼鈍（焼ならし）（熱処理）

鍛造後の組織と硬さをそろえ、削りやすくする。組織をそろえておくと、後の浸炭焼入れでのひずみのばらつきも小さくなる。

- **設備**：[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬さ、組織の均一さ（熱処理ひずみに影響）

### OP30 旋削（ブランク加工）（切削）

内径・端面・外径を削り、歯切りの基準になる面をつくる。ここでつくる内径と端面の直角度が、以降すべての工程の精度の土台になる。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)
- **管理ポイント**：内径と端面の直角度、外径の振れ

### OP40 歯切り（ホブ切り）（歯車）

ホブと工作物を同期回転させ、歯を連続して削り出す。内歯車はギヤスカイビングやギヤシェーパで削る。量産では乾式の高速切削が増えている。

- **設備**：[ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)、[ギヤスカイビング盤](https://ygms3208.github.io/equipment/gear-skiving-machine/)、[ギヤシェーパ（歯車形削り盤）](https://ygms3208.github.io/equipment/gear-shaping-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：歯厚（オーバーピン寸法）、ホブの摩耗とホブシフト

### OP50 面取り・バリ取り（歯車）

歯の端に残ったバリを取り、角を面取りする。バリが残ると、焼入れで硬くなって欠けたり、かみあいで傷を付けたりする。

- **設備**：[歯車面取り・バリ取り機](https://ygms3208.github.io/equipment/gear-chamfering-machine/)
- **検査**：—
- **管理ポイント**：面取りの大きさ、二次バリ

### OP60 シェービング（歯車）

細かい切れ刃を持つ歯車形の工具とかみ合わせ、歯面を薄く削って精度を上げる。焼入れで生じる変化をあらかじめ見込んだ修整（クラウニングなど）もここで付ける。

- **設備**：[シェービング盤](https://ygms3208.github.io/equipment/gear-shaving-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：歯形・歯すじの修整量、カッタの再研削と寿命

### OP70 浸炭焼入れ・焼戻し（熱処理）

表面に炭素をしみ込ませてから焼入れし、歯面を硬く（HRC58〜62）、芯を粘り強くする。歯車の強さと寿命を決める工程。

- **設備**：[浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)、[真空浸炭炉](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)、[金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)
- **管理ポイント**：有効硬化層深さ、熱処理ひずみ（歯形・ねじれ角・内径）

### OP80 ショットピーニング（表面処理）

小さな鋼球を歯元に打ち付けて、表面に圧縮の残留応力をつくり、歯元の曲げ疲労強度を高める。

- **設備**：[ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)
- **検査**：[X線残留応力測定装置](https://ygms3208.github.io/equipment/x-ray-residual-stress-analyzer/)
- **管理ポイント**：カバレージ（打たれた面積の割合）、アークハイト（強さ）

### OP90 内径・端面研削（研削）

焼入れでひずんだ内径と端面を研削し、歯面研削とかみあいの基準をつくり直す。

- **設備**：[内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)
- **検査**：[インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)
- **管理ポイント**：内径と歯のピッチ円の同軸度、端面の振れ

### OP100 歯面研削（または歯面ホーニング）（歯車）

ねじ状砥石による連続創成研削で、熱処理ひずみを取り除き、歯形修整・クラウニングを付ける。電気自動車用など静かさが要る歯車では必須になりつつある。

- **設備**：[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)、[ギヤホーニング盤](https://ygms3208.github.io/equipment/gear-honing-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：精度等級（JIS N4〜6級相当）、研削焼け、騒音につながる歯面のうねり

### OP110 洗浄・最終検査（検査）

洗浄後、マスタギヤとかみ合わせて全数の振れ・騒音を判定し、一定の間隔で歯車測定機による精密測定を行う。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[歯車かみあい試験機](https://ygms3208.github.io/equipment/gear-rolling-tester/)、[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)、[異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)
- **管理ポイント**：かみあい誤差、打痕・異物、工程能力（Cpk）

## この部品で使う設備

加工・生産設備

- [ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)

- [誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)

- [ギヤスカイビング盤](https://ygms3208.github.io/equipment/gear-skiving-machine/)

- [ギヤシェーパ（歯車形削り盤）](https://ygms3208.github.io/equipment/gear-shaping-machine/)

- [歯車面取り・バリ取り機](https://ygms3208.github.io/equipment/gear-chamfering-machine/)

- [シェービング盤](https://ygms3208.github.io/equipment/gear-shaving-machine/)

- [浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)

- [真空浸炭炉](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)

- [内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)

- [歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)

- [ギヤホーニング盤](https://ygms3208.github.io/equipment/gear-honing-machine/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

検査・測定・試験機

- [硬さ試験機 ×2](https://ygms3208.github.io/equipment/hardness-tester/)

- [自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [歯車測定機 ×4](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)

- [X線残留応力測定装置](https://ygms3208.github.io/equipment/x-ray-residual-stress-analyzer/)

- [インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)

- [歯車かみあい試験機](https://ygms3208.github.io/equipment/gear-rolling-tester/)

- [異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)

## 量産歯車（はすば歯車）の加工法と工作機械を詳しく

[歯車の教科書](https://ygms3208.github.io/machine-elements/gear-guide/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[ホブ盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)[歯車研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[内面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/internal-grinder/)[ギヤスカイビング盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-skiving-machine/)

## かみ合いを3Dで見る

図をドラッグすると向きを変えられます。歯の形と、ピッチ円（点線）どうしがすべらずに転がる様子を、好きな角度から確かめてください。

---
出典：製造工程図鑑「量産歯車の製造工程」https://ygms3208.github.io/parts/gear-mass-production/（更新 2026-11-25、CC BY-NC 4.0）
