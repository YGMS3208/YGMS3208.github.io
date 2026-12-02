---
title: "データセンター用真空遮断器（VCB）の製造工程｜切削から成形まで14工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/vacuum-circuit-breaker/
description: "データセンター用真空遮断器（VCB）は切削→表面処理→接合→成形の流れでつくられる。全14工程の内容と、使う工作機械・検査機、組成などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け電気・制御系](https://ygms3208.github.io/systems/data-center-power-distribution/)

# データセンター用真空遮断器（VCB）の製造工程

データセンター用真空遮断器（VCB）

真空バルブ：アルミナ磁器・無酸素銅・銅クロム（CuCr）接点・ステンレスベローズ／操作機構：鋼

（図：データセンター用真空遮断器（VCB）のイメージ（模式図））

- 工程：14
- 加工・生産設備：12
- 検査・測定：5
- 業界 データセンター向け非常用発電

高圧回路の電流を真空の中で切る遮断器。心臓部の真空バルブは、セラミックの絶縁筒の両端を金属で封じた高真空の容器に、固定・可動の接点を収めたもの。ばねの力で数十ミリ秒のうちに開閉する操作機構と組み合わせ、20年以上真空を保つことが求められる。

## 14の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## データセンター用真空遮断器（VCB）の工程と設備

### OP10 接点材料の製造（素材）

銅とクロムの粉末を混ぜて真空中で焼結するなどして、アークに強く溶着しにくい銅クロム接点材をつくる。

- **設備**：[焼結炉](https://ygms3208.github.io/equipment/sintering-furnace/)
- **検査**：—
- **管理ポイント**：組成、密度（空隙）、ガスの含有量

### OP20 電極・シールドの加工（切削）

無酸素銅の電極棒、接点、アークの金属蒸気を受け止めるシールド、端板を旋削する。接点には電流で磁界をつくってアークを動かす・広げるためのスリットや溝を入れる。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)
- **検査**：—
- **管理ポイント**：寸法、面粗さ（放電の起点になる傷・バリをなくす）、同軸度

### OP30 絶縁筒のメタライズ（表面処理）

アルミナ磁器の絶縁筒の端面にモリブデン・マンガンのメタライズ層を焼き付け、ニッケルめっきをして金属とろう付けできるようにする（処理済みを購入することも多い）。

- **設備**：[セラミック焼成炉](https://ygms3208.github.io/equipment/ceramic-firing-kiln/)、[めっき設備](https://ygms3208.github.io/equipment/plating-line/)
- **検査**：—
- **管理ポイント**：メタライズ層の厚さ・密着強度、端面の平面度

### OP40 部品洗浄・脱ガス（表面処理）

部品を超音波洗浄し、水素炉や真空炉で加熱して表面と内部のガスを抜く。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)、[ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)
- **検査**：—
- **管理ポイント**：清浄度（指紋・油の付着なし）、脱ガス温度、保管環境

### OP50 バルブ組立（組立）

クリーンルームで、絶縁筒、端板、ベローズ、可動電極、シールド、ろう材を積み重ねて組み立てる。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：異物、同軸度、ろう材の置き方

### OP60 真空ろう付け（炉内一括封止）（接合）

組み立てたバルブを高真空の炉に入れて800℃前後に加熱し、ろう材を溶かしてすべての継ぎ目を接合すると同時に、炉内の真空をそのまま容器に閉じ込める。

- **設備**：[ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)
- **検査**：—
- **管理ポイント**：炉の到達真空度、温度分布、ろう付け部の気密

### OP70 気密・真空度検査（検査）

ヘリウムで微小な漏れがないことを確かめ、一定期間置いた後、マグネトロン法で内部の真空度を測って、真空が保たれていることを確かめる。

- **設備**：—
- **検査**：[ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)、[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：リーク量、内圧、保管前後の内圧の変化

### OP80 電圧コンディショニング（検査）

接点間に高い電圧をかけて小さな放電を繰り返させ、接点表面の微小な突起をならして耐電圧を安定させる。高電圧をかけるとX線が出るため、遮へいした場所で行う。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：耐電圧、放電の収まり具合、X線の遮へい

### OP90 操作機構部品の加工（切削）

ばね操作機構のカム、ラッチ、リンク、軸を加工し、摩耗する面を焼き入れる。

- **設備**：[立形マシニングセンタ](https://ygms3208.github.io/equipment/vertical-machining-center/)、[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)
- **検査**：—
- **管理ポイント**：カムの形状、ラッチのかかり代、硬さ

### OP100 極柱の注形（成形）

真空バルブをエポキシ樹脂で包み込んで注形し、一体の極柱（ポール）にする。外側の絶縁と機械的な保護を兼ねる（真空バルブを露出させたまま支える形もある）。

- **設備**：[エポキシ注形設備（真空注形・APG）](https://ygms3208.github.io/equipment/epoxy-casting-equipment/)、[熱硬化炉](https://ygms3208.github.io/equipment/post-curing-oven/)
- **検査**：[X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)
- **管理ポイント**：空隙・クラック、部分放電、界面のはく離

### OP110 遮断器の組立・調整（組立）

3相の極柱と操作機構をフレームに組み、可動接点の動く距離（開極距離）と、閉じたときの押付け量（ワイプ）を調整する。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)、[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：開極距離（定格電圧により数mm〜十数mm）、ワイプ量、3相のそろい

### OP120 開閉特性・耐久試験（検査）

投入・開極の時間、速度、3相のそろいをストローク計で測り、決められた回数の開閉を繰り返して確かめる。新しい形式では、定格に応じて数千〜1万回級の連続開閉に耐えることを形式試験で確かめる。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)、[疲労・耐久試験機](https://ygms3208.github.io/equipment/fatigue-testing-machine/)
- **管理ポイント**：開極・投入時間、開極速度、3相の時間差

### OP130 耐電圧・主回路抵抗試験（検査）

主回路に商用周波の高電圧をかけて耐えることを確かめ、閉じた状態の主回路の抵抗を測る。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)、[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：耐電圧、主回路抵抗（数十μΩ級）、極間・対地の絶縁

### OP140 短絡遮断試験（形式試験）（検査）

新しい形式では、大電力試験所で実際に短絡電流を流して遮断させ、遮断性能を証明する（製品1台ごとには行わない）。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：遮断電流、遮断後に接点間にかかる回復電圧、再点弧の有無

## この部品で使う設備

加工・生産設備

- [立形マシニングセンタ ×2](https://ygms3208.github.io/equipment/vertical-machining-center/)

- [ろう付け炉 ×2](https://ygms3208.github.io/equipment/brazing-furnace/)

- [専用組立機 ×2](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [熱硬化炉](https://ygms3208.github.io/equipment/post-curing-oven/)

- [焼結炉](https://ygms3208.github.io/equipment/sintering-furnace/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

- [セラミック焼成炉](https://ygms3208.github.io/equipment/ceramic-firing-kiln/)

- [エポキシ注形設備（真空注形・APG）](https://ygms3208.github.io/equipment/epoxy-casting-equipment/)

検査・測定・試験機

- [機能試験装置 ×4](https://ygms3208.github.io/equipment/functional-tester/)

- [絶縁・耐圧試験器 ×2](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

- [X線透過検査装置](https://ygms3208.github.io/equipment/x-ray-inspection-system/)

- [ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)

- [疲労・耐久試験機](https://ygms3208.github.io/equipment/fatigue-testing-machine/)

## データセンター用真空遮断器（VCB）の加工法と工作機械を詳しく

[素材工程（材料の受入・切断・混練）とは](https://ygms3208.github.io/methods/material-preparation/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[樹脂成形・成形加工とは](https://ygms3208.github.io/methods/molding/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[立形マシニングセンタの構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-machining-center/)

---
出典：製造工程図鑑「データセンター用真空遮断器（VCB）の製造工程」https://ygms3208.github.io/parts/vacuum-circuit-breaker/（更新 2026-10-19、CC BY-NC 4.0）
