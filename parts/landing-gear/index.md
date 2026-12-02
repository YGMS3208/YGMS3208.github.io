---
title: "ランディングギアの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/landing-gear/
description: "着陸の衝撃と機体の重さを受ける主脚の構造部品。引張強さ 1,900MPa 級の超高強度鋼を鍛造し、焼入れ・焼戻し後に削り、ショットピーニング・めっき・溶射で疲労と腐食から守る。1本ごとに番号で記録を残す。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[機体構造・降着装置](https://ygms3208.github.io/systems/airframe-structures/)

# ランディングギアの製造工程

ランディングギア（主脚）

超高強度鋼（300M・4340M など）・チタン合金

（図：ランディングギア（主脚）のイメージ（模式図））

- 工程：8
- 加工・生産設備：13
- 検査・測定：10
- 業界 航空機・宇宙

着陸の衝撃と機体の重さを受ける主脚の構造部品。引張強さ 1,900MPa 級の超高強度鋼を鍛造し、焼入れ・焼戻し後に削り、ショットピーニング・めっき・溶射で疲労と腐食から守る。1本ごとに番号で記録を残す。

## つくり方の勘どころ

- 1,900MPa 級の鋼: 300M などの超高強度鋼は、強いぶん傷や水素に弱い。研削焼け・めっき後の水素脆化・小さな傷を1つも見逃さない工程にする。
- 研削焼けを検査する: 研削の熱で表面の組織が変わると疲労強度が大きく落ちる。研削後にナイタルエッチなどで焼けがないことを確かめる。
- めっき後のベーキング: 亜鉛ニッケルめっきなどの後は、決められた時間内に加熱して水素を抜く（水素脆化の防止）。
- 摺動面は溶射: ピストンの摺動面は、かつての硬質クロムめっきから、タングステンカーバイドの高速フレーム溶射（HVOF）に置き換わってきている。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## ランディングギア（主脚）の工程と設備

### OP10 型鍛造（鍛造）

加熱した素材を大型の鍛造プレスで型に押し込み、脚柱の形に近づける。鍛流線を形に沿わせ、内部の欠陥をつぶして強さを出す。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)、[自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：鍛流線、内部欠陥

### OP20 荒加工（切削）

外形と内径を、焼入れ後の仕上げ代を残して削る。内径は長く深いため、深穴加工機で穴あけ・中ぐりを行う。

- **設備**：[大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)、[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)
- **検査**：—
- **管理ポイント**：仕上げ代、穴の曲がり

### OP30 焼入れ・焼戻し（熱処理）

真空炉などで焼入れし、焼戻しで目標の強さ（引張強さ 1,900MPa 級）に合わせる。脱炭や変形を抑えるため、雰囲気と吊り方を管理する。

- **設備**：[真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)、[材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)
- **管理ポイント**：硬さ・強さ、脱炭、変形

### OP40 仕上げ加工・研削（研削）

取付け穴・ねじ・外径を仕上げ、摺動面は研削で寸法と面粗さを出す。研削の条件を抑え、研削焼けを出さない。

- **設備**：[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)
- **管理ポイント**：研削焼け、寸法・面粗さ

### OP50 ショットピーニング（表面処理）

小さな鋼球を当てて表面に圧縮の残留応力をつくり、疲労強度を上げる。強さ（アルメン強度）と、表面を覆った割合（カバレージ）を管理する。

- **設備**：[ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)
- **検査**：[X線残留応力測定装置](https://ygms3208.github.io/equipment/x-ray-residual-stress-analyzer/)
- **管理ポイント**：アルメン強度、カバレージ100%以上

### OP60 めっき・溶射（表面処理）

腐食を防ぐ亜鉛ニッケルめっきなどを施し、決められた時間内にベーキングして水素を抜く。ピストンの摺動面には、タングステンカーバイドの溶射皮膜をつけて研削で仕上げる。

- **設備**：[めっき設備](https://ygms3208.github.io/equipment/plating-line/)、[溶射装置](https://ygms3208.github.io/equipment/thermal-spray-system/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：ベーキングまでの時間、皮膜の厚さ・密着

### OP70 非破壊検査（検査）

磁粉探傷で表面と表面近くの割れを全数確かめる。検査は特殊工程として、資格を持つ検査員が行う。

- **設備**：—
- **検査**：[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)、[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：割れの有無、検査員の資格

### OP80 組立・作動試験（組立）

ピストン・シール・緩衝装置（油と窒素）を組み込み、漏れと作動、荷重を確かめる。部品ごとの番号で、材料から組立までの記録をつなぐ。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：[水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)、[荷重試験機](https://ygms3208.github.io/equipment/load-testing-machine/)
- **管理ポイント**：漏れ、作動、記録のひもづけ

## この部品で使う設備

加工・生産設備

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)

- [大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [ショットピーニング機](https://ygms3208.github.io/equipment/shot-peening-machine/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [溶射装置](https://ygms3208.github.io/equipment/thermal-spray-system/)

- [専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

検査・測定・試験機

- [超音波探傷装置 ×2](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)

- [X線残留応力測定装置](https://ygms3208.github.io/equipment/x-ray-residual-stress-analyzer/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [水圧試験装置](https://ygms3208.github.io/equipment/hydrostatic-test-equipment/)

- [荷重試験機](https://ygms3208.github.io/equipment/load-testing-machine/)

## ランディングギア（主脚）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[横形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/horizontal-machining-center/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「ランディングギアの製造工程」https://ygms3208.github.io/parts/landing-gear/（更新 2026-12-01、CC BY-NC 4.0）
