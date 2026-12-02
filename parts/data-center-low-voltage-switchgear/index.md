---
title: "データセンター用低圧配電盤（発電機盤・閉鎖形）の製造工程｜プレスから表面処理まで11工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/
description: "データセンター用低圧配電盤（発電機盤・閉鎖形）はプレス→接合→塗装→表面処理の流れでつくられる。全11工程の内容と、使う工作機械・検査機、穴位置（機器の取付ピッチ）などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[データセンター向け電気・制御系](https://ygms3208.github.io/systems/data-center-power-distribution/)

# データセンター用低圧配電盤（発電機盤・閉鎖形）の製造工程

データセンター用低圧配電盤（発電機盤・閉鎖形）

鋼板（SPCC・SECC・溶融亜鉛めっき鋼板）・銅ブスバー（C1100）・絶縁物（ガラス繊維入り樹脂・エポキシ）

（図：データセンター用低圧配電盤（発電機盤・閉鎖形）のイメージ（模式図））

- 工程：11
- 加工・生産設備：11
- 検査・測定：4
- 業界 データセンター向け非常用発電

発電機や変圧器から低圧（400V級など）の電気を受け、遮断器を通して各負荷へ配る自立形の盤。幅0.6〜1m・高さ2.3m前後の盤を数面〜数十面並べ、主母線は数千A級の銅ブスバーになる。

## 11の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## データセンター用低圧配電盤（発電機盤・閉鎖形）の工程と設備

### OP10 板金の切断・穴あけ（プレス）

鋼板をタレットパンチやレーザで切り抜き、遮断器・計器・換気口・ケーブル引込みの穴をあける。

- **設備**：[タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)、[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)
- **検査**：—
- **管理ポイント**：穴位置（機器の取付ピッチ）、バリ、板厚

### OP20 曲げ（プレス）

側板・扉・天板・取付板をプレスブレーキで曲げる。扉は反りを抑えるため縁を折り返す。

- **設備**：[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)
- **検査**：—
- **管理ポイント**：曲げ寸法・角度、扉の反り

### OP30 筐体の溶接・組立（接合）

骨組みと側板・天板を溶接またはボルトで組み立て、ナットやスタッドボルトを溶接で植える。

- **設備**：[抵抗溶接機（プロジェクション・シーム）](https://ygms3208.github.io/equipment/resistance-welding-machine/)、[アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)
- **検査**：—
- **管理ポイント**：対角寸法・直角度、扉のすき間・面合わせ、溶接ひずみ

### OP40 前処理・塗装（塗装）

脱脂・化成処理の後、粉体塗装や焼付塗装で仕上げる。

- **設備**：[化成処理設備（前処理）](https://ygms3208.github.io/equipment/conversion-coating-line/)、[粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：膜厚（60〜100μm前後）、密着性、色（マンセル値で指定されることが多い）

### OP50 ブスバー加工（プレス）

銅の帯板を切断・穴あけ・曲げし、角の面取りとバリ取りをする。

- **設備**：[ブスバー加工機](https://ygms3208.github.io/equipment/busbar-processing-machine/)
- **検査**：—
- **管理ポイント**：穴位置、曲げ角度・寸法、エッジのバリ・面取り

### OP60 ブスバーのめっき・絶縁（表面処理）

接続部に錫や銀のめっきをして接触抵抗を安定させ、必要な所は絶縁被覆や絶縁チューブで覆う。

- **設備**：[めっき設備](https://ygms3208.github.io/equipment/plating-line/)、[粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)
- **検査**：—
- **管理ポイント**：めっき厚、接触面の平滑さ、絶縁被覆の厚さ・ピンホール

### OP70 機器の取付け（組立）

気中遮断器（ACB）、配線用遮断器、変流器、計器、保護継電器を取り付ける。主要な遮断器は保守しやすい引出し形が多い。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：—
- **管理ポイント**：取付け位置、引出し機構の動き、機器の型式・定格の照合

### OP80 ブスバー組立・締付け（組立）

主母線・分岐母線を絶縁支持物で支えながら組み、接続ボルトを規定トルクで締めて合いマークを付ける。

- **設備**：[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：締付けトルク、絶縁距離（空間距離・沿面距離）、合いマーク

### OP90 制御配線（組立）

電線を測長・切断・圧着して線番を印字し、配線ダクトに沿って機器の間をつなぐ。

- **設備**：[電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)
- **検査**：—
- **管理ポイント**：端子の圧着高さ、線番と図面の照合、電線の曲げ半径

### OP100 配線チェック・シーケンス試験（検査）

図面どおりにつながっているかを導通で確かめ、制御電源を入れて遮断器の投入・引外し、インタロック、表示・警報が正しく動くかを確かめる。

- **設備**：—
- **検査**：[導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)、[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：誤配線、インタロック、表示・警報

### OP110 耐電圧・絶縁抵抗試験（検査）

主回路と制御回路に規定の試験電圧をかけ、絶縁破壊がなく、絶縁抵抗が十分にあることを確かめる。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：絶縁抵抗値、規定電圧・時間での破壊やせん絡の有無、漏れ電流

## この部品で使う設備

加工・生産設備

- [粉体塗装設備 ×2](https://ygms3208.github.io/equipment/powder-coating-line/)

- [ナットランナー ×2](https://ygms3208.github.io/equipment/nutrunner/)

- [レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [化成処理設備（前処理）](https://ygms3208.github.io/equipment/conversion-coating-line/)

- [抵抗溶接機（プロジェクション・シーム）](https://ygms3208.github.io/equipment/resistance-welding-machine/)

- [電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)

- [プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)

- [ブスバー加工機](https://ygms3208.github.io/equipment/busbar-processing-machine/)

- [アーク溶接機（半自動・TIG）](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

- [タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)

検査・測定・試験機

- [機能試験装置 ×2](https://ygms3208.github.io/equipment/functional-tester/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

- [導通検査装置](https://ygms3208.github.io/equipment/continuity-tester/)

## データセンター用低圧配電盤（発電機盤・閉鎖形）の加工法と工作機械を詳しく

[プレス加工とは](https://ygms3208.github.io/methods/stamping/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車の塗装とは](https://ygms3208.github.io/methods/painting/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[レーザ加工機の構造と仕組み](https://ygms3208.github.io/machine-tools/laser-machine/)

---
出典：製造工程図鑑「データセンター用低圧配電盤（発電機盤・閉鎖形）の製造工程」https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/（更新 2026-10-19、CC BY-NC 4.0）
