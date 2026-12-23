---
title: "非常用発電設備の製造工程｜発電機・盤・ガスタービン｜製造工程図鑑"
url: https://ygms3208.github.io/datacenter-power/
description: "データセンターの「止まらない電気」を支える非常用発電システム。発電機セット、配電盤・遮断器、UPS、燃料設備の役割分担と、そのつくり方・試験の流れを概観する。収録系統：データセンター向け発電機セット、同期発電機、データセンター向け電気・制御系…"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# データセンター向け非常用発電設備の製造工程

データセンター向け非常用発電

データセンターの「止まらない電気」を支える非常用発電システム。発電機セット、配電盤・遮断器、UPS、燃料設備の役割分担と、そのつくり方・試験の流れを概観する。

- 系統：4
- 部品：32
- 工程：306
- 設備・検査機の種類：127

## データセンター向け非常用発電の系統

- [17 データセンター向け発電機セット 大型高速ディーゼルを核にした「パッケージ」づくり 8 PARTS 80 OPS](https://ygms3208.github.io/systems/data-center-generator-set/)

- [18 同期発電機 電磁鋼板の積層・銅の巻線と絶縁・大型回転体の加工 8 PARTS 66 OPS](https://ygms3208.github.io/systems/synchronous-generator/)

- [19 データセンター向け電気・制御系 盤・遮断器・UPSで電気を「切らさず切り替える」 8 PARTS 89 OPS](https://ygms3208.github.io/systems/data-center-power-distribution/)

- [20 ガスタービン・ガスエンジン発電 超合金の精密鋳造・翼の加工・遮熱コーティングとガス燃焼の専用部品 8 PARTS 71 OPS](https://ygms3208.github.io/systems/gas-turbine-gas-engine-power/)

## なぜ非常用発電が必要か

データセンターは、サーバと冷却設備が1年中止まらずに動くことを前提とした施設で、停電はそのまま利用者のサービス停止につながる。電力会社の系統は信頼性が高いが、落雷、設備の故障、大規模な災害による停電はなくせない。そこで、停電の瞬間を途切れなく埋める「UPS（無停電電源装置）」と、短時間で立ち上がって長時間の電力を肩代わりする「非常用発電機」を組み合わせる。建物の防災設備（消火設備・排煙設備など）のための非常電源を兼ねることもある。

## UPSと発電機の役割分担

- データセンターのUPSの多くは、ふだんから整流器とインバータを通して給電し、停電すると蓄電池からの給電に途切れなく移る。蓄電池で支える時間は数分〜十数分程度が多く、役目は「発電機が立ち上がるまでのつなぎ」である。
- 発電機は停電を検知して起動し、電圧と周波数が整うと、自動切替開閉器や遮断器で負荷を引き継ぐ。停電から給電までの時間は仕様で決められ、データセンター向けでは10秒前後を求める例も多い。防災用の非常電源には、消防の基準で電圧確立までの時間の上限が定められている。
- 冷凍機など冷却設備の大きな負荷はUPSに載せないことが多いため、発電機は立ち上がった直後に大きな負荷を短時間で引き受ける必要がある。このときの電圧・周波数の落ち込みと回復の速さ（過渡応答）が、発電機選びの重要な条件になる。
- 燃料は敷地内のタンクに蓄え、停電が長引いても数十時間（24〜72時間程度を目安にする例が多い）運転を続けられるようにする。

## 冗長構成と容量の目安

必要な台数をNとして、1台を予備に足す「N+1」、系統ごと2つ用意する「2N」などの冗長を組み、点検中や故障時にも電力を失わないようにする。施設の規模はIT機器の負荷で数MW〜数十MW、大規模なものは100MWを超え、1台2〜3MW級の発電機セットを数台〜数十台並べる。発電機の容量は、IT負荷に冷却や照明などの負荷を足し、冗長分を加えて決める。

## 発電方式の使い分け

- ディーゼル: 起動が速く、大きな負荷を一度に引き受けやすく、燃料（軽油・A重油）を敷地内に蓄えられる。非常用の主流。
- ガスタービン: 小型・軽量で振動が小さく、冷却水が要らない。起動にはディーゼルより時間がかかることが多く、燃料消費率は高め。建物の非常用でも使われ、その場合は灯油・軽油・A重油などの液体燃料で運転するものが多い。
- ガスエンジン: 効率が高く、都市ガスで長時間運転できるため、常時発電（コージェネレーションなど）向き。近年は電力の確保のために、敷地内で常時発電する方式の検討も増えている。

## 業界の構造とつくり方の特徴

発電機セットは、機関メーカーが同期発電機を組み合わせて一貫して仕上げる場合と、機関と発電機を仕入れてセットにまとめる会社（パッケージャ）が、台床、冷却、防音パッケージ、燃料・排気系を組み立てる場合がある。遮断器は電機メーカーが形式ごとに繰り返し生産する製品で、配電盤やUPSは電機メーカーや盤メーカーが受注ごとに構成を決めて製作する。多くは受注生産で、自動車のような専用ラインではなく、汎用の大型工作機械、板金機械、溶接設備を組み合わせてつくる。完成品は工場試験（発注者の立会いが多い）を経て出荷され、現地では据付け後に単体試験、切替試験、停電を模擬した総合試験を行う。

## 必要とされる工作機械・設備

- 機関部品: 大型の[横形マシニングセンタ](https://ygms3208.github.io/equipment/horizontal-machining-center/)、[横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)、[クランクシャフト研削盤](https://ygms3208.github.io/equipment/crankshaft-grinder/)。舶用の中速機関と共通する部分が多い。
- 発電機セット: [プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)、[サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)、[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/)（台床の座面加工）、[軸芯出し装置](https://ygms3208.github.io/equipment/shaft-alignment-system/)。
- 盤・UPS: [タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)、[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)、[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)、[ブスバー加工機](https://ygms3208.github.io/equipment/busbar-processing-machine/)、[粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)、[電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)。
- 遮断器: [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、真空の[ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)、[エポキシ注形設備（真空注形・APG）](https://ygms3208.github.io/equipment/epoxy-casting-equipment/)。
- 試験: [負荷試験装置（ロードバンク）](https://ygms3208.github.io/equipment/load-bank/)、[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)、[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)。

## 品質保証と試験

発電機セットは、始動時間、定格出力、負荷を一度にかけたときの電圧・周波数の変動を工場負荷試験で確かめる。性能の等級や試験方法は発電装置の国際規格（ISO 8528）や対応するJISに沿うことが多い。盤・遮断器は、製品ごとに行う個別試験（ルーチン試験：耐電圧、シーケンス、保護継電器など）と、新しい形式で一度だけ行う形式試験（短絡遮断、温度上昇、内部アークなど）を分けて考える。

## 用語

- 非常用（スタンバイ）定格: 停電時の運転を前提にした出力の定め方。年間の運転時間などに制限がある代わりに、常時運転する常用定格より大きな値になる。
- ブロック負荷（ステップ負荷）: 負荷を少しずつではなく一度にかけること。
- 常時インバータ給電方式: UPSの基本形。ふだんからインバータを通して給電する。
- ロードバンク: 発電機やUPSに人工的な負荷をかける試験装置。
- 立会い試験: 発注者が工場に来て試験に立ち会い、結果を確認すること。

## 参考

- ISO 8528 シリーズ（往復動内燃機関駆動交流発電装置）、JIS B 8009 シリーズ
- 自家発電設備の基準（消防庁告示）
- IEC 62271 シリーズ（高電圧開閉装置及び制御装置）、JEM 1425（金属閉鎖形スイッチギヤ及びコントロールギヤ）
- IEC 61439 シリーズ（低圧開閉装置及び制御装置の組立品）、JEM 1265
- IEC 60947-6-1（低圧の切替開閉器）
- IEC 62040 シリーズ（無停電電源装置）
- NFPA 110（Standard for Emergency and Standby Power Systems）
- 危険物の規制に関する政令
- データセンターの信頼性の段階分け（ティア分類）に関する公開資料

## データセンター向け非常用発電でよく使う設備

この図鑑に収録した32部品の工程で、使われる回数が多い順に並べています。

加工・生産設備

- [ナットランナー 25 工程](https://ygms3208.github.io/equipment/nutrunner/)

- [専用組立機 20 工程](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [天井クレーン（大型） 16 工程](https://ygms3208.github.io/equipment/overhead-crane/)

- [アーク溶接機（半自動・TIG） 15 工程](https://ygms3208.github.io/equipment/manual-arc-welding-machine/)

- [レーザ加工機 10 工程](https://ygms3208.github.io/equipment/laser-processing-machine/)

- [プレスブレーキ（曲げ加工機） 10 工程](https://ygms3208.github.io/equipment/press-brake/)

- [アーク溶接ロボット 8 工程](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [塗装ブース 8 工程](https://ygms3208.github.io/equipment/paint-booth/)

- [巻線機 8 工程](https://ygms3208.github.io/equipment/coil-winding-machine/)

- [粉体塗装設備 7 工程](https://ygms3208.github.io/equipment/powder-coating-line/)

検査・測定・試験機

- [機能試験装置 31 工程](https://ygms3208.github.io/equipment/functional-tester/)

- [絶縁・耐圧試験器 16 工程](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

- [リークテスタ 13 工程](https://ygms3208.github.io/equipment/leak-tester/)

- [負荷試験装置（ロードバンク） 10 工程](https://ygms3208.github.io/equipment/load-bank/)

- [膜厚計 9 工程](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [三次元測定機 8 工程](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [超音波探傷装置 8 工程](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [導通検査装置 8 工程](https://ygms3208.github.io/equipment/continuity-tester/)

- [異音・振動診断装置 8 工程](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)

- [レーザトラッカ 7 工程](https://ygms3208.github.io/equipment/laser-tracker/)

## ほかの業界

- [自動車 量産部品を、毎分の速さでつくる。 12 SYSTEMS 81 PARTS 548 OPS](https://ygms3208.github.io/automotive/)

- [舶用エンジン 数百tの機関を、1台ずつつくる。 4 SYSTEMS 34 PARTS 320 OPS](https://ygms3208.github.io/marine/)

---
出典：製造工程図鑑「データセンター向け非常用発電設備の製造工程」https://ygms3208.github.io/datacenter-power/（更新 2026-10-19、CC BY-NC 4.0）
