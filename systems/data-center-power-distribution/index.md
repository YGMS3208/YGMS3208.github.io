---
title: "データセンター向け電気・制御系の部品と製造工程｜8部品・89工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/systems/data-center-power-distribution/
description: "発電機の電気をデータセンターの負荷へ配る配電盤と遮断器、商用と発電機を切り替える自動切替開閉器、複数台の発電機をそろえて並列運転させる制御盤、停電から発電機の給電までの間を蓄電池で埋めるUPS、長時間運転を支える主燃料タンクまで…"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
SYSTEM 19

# データセンター向け電気・制御系の部品と製造工程

データセンター向け電気・制御系

発電機の電気をデータセンターの負荷へ配る配電盤と遮断器、商用と発電機を切り替える自動切替開閉器、複数台の発電機をそろえて並列運転させる制御盤、停電から発電機の給電までの間を蓄電池で埋めるUPS、長時間運転を支える主燃料タンクまで。多くは受注ごとに設計する少量多品種の板金・電気組立品で、工場試験が品質の要になる。

- 部品：8
- 工程：89
- 機械加工の工程：2
- 詳細工程図のある部品：0

## データセンター向け電気・制御系の部品

- [データセンター用低圧配電盤（発電機盤・閉鎖形） 発電機や変圧器から低圧（400V級など）の電気を受け、遮断器を通して各負荷へ配る自立形の盤。幅0.6〜1m・高さ2.3m前後の盤を数面〜数十面並べ、主母線は数千A級の銅ブスバーになる。 鋼板（SPCC・SECC・溶融亜鉛めっき鋼板）・銅ブスバー（C1100）・絶縁物（ガラス繊維入り樹脂・エポキシ）](https://ygms3208.github.io/parts/data-center-low-voltage-switchgear/)

- [データセンター用高圧配電盤（メタルクラッド形） 高圧（6.6kV級など）の受電や発電機の電気を、真空遮断器で開閉して配る盤。遮断器・母線・ケーブル・制御の各室を金属の隔壁で仕切る。盤の中で短絡が起きても前面の人を守る構造（内部アーク対策）を持つものが多い。 鋼板・銅ブスバー・エポキシ注形絶縁物・真空遮断器](https://ygms3208.github.io/parts/data-center-medium-voltage-switchgear/)

- [データセンター用真空遮断器（VCB） 高圧回路の電流を真空の中で切る遮断器。心臓部の真空バルブは、セラミックの絶縁筒の両端を金属で封じた高真空の容器に、固定・可動の接点を収めたもの。ばねの力で数十ミリ秒のうちに開閉する操作機構と組み合わせ、20年以上真空を保つことが求められる。 真空バルブ：アルミナ磁器・無酸素銅・銅クロム（CuCr）接点・ステンレスベローズ／操作機構：鋼](https://ygms3208.github.io/parts/vacuum-circuit-breaker/)

- [データセンター用気中遮断器（ACB） 低圧配電盤の主幹や発電機回路に使う、定格電流が数千A級で、短絡時の大電流を大気中で切る遮断器。消弧室（アークシュート）でアークを引き伸ばして細かく分け、冷やして消す。電子式の引外し装置で過電流・短絡・地絡を検出して自動で開く。 銅（導体）・銀系の複合接点・ガラス繊維入り熱硬化性樹脂（BMC・SMC）・鋼板](https://ygms3208.github.io/parts/air-circuit-breaker/)

- [データセンター用自動切替開閉器（ATS） 商用電源が止まったことを検知して負荷を発電機側へ切り替え、復電すると商用へ戻す開閉器。2つの電源が同時につながらないよう、機械と電気の両方で鎖錠（インタロック）する。データセンターでは数千A級の低圧の切替開閉器のほか、高圧では遮断器2台を組み合わせた切替盤も使われる。 銅導体・銀系接点・熱硬化性樹脂成形品・鋼板](https://ygms3208.github.io/parts/automatic-transfer-switch/)

- [データセンター用発電機並列盤（同期・負荷分担） 複数台の発電機を、電圧・周波数・位相をそろえて1つの母線に投入し、負荷を均等に分担させる制御盤。負荷に応じた運転台数の増減、1台が止まったときの負荷の優先遮断、商用との切替もまとめて受け持つ。 鋼板筐体・PLC・保護継電器・自動同期装置・制御配線](https://ygms3208.github.io/parts/generator-paralleling-switchgear/)

- [データセンター用大容量UPS（インバータ盤・蓄電池盤） 商用が止まってから発電機の電気が届くまでの間を蓄電池で埋め、サーバへ途切れない電気を送る装置。整流器で直流にして蓄電池を充電し、インバータで交流に戻す常時インバータ給電方式が基本。1台数百kVA〜1MVA級の装置やモジュールを並列にして使う。 パワー半導体（IGBTモジュール）・フィルムコンデンサ・リアクトル・銅バスバー・鋼板筐体・リチウムイオン電池／制御弁式鉛蓄電池](https://ygms3208.github.io/parts/data-center-ups/)

- [データセンター用主燃料タンク・移送ポンプユニット 発電機を長時間（数十時間級）運転できるだけの燃料を蓄える、1基数十kL級のタンクと、各発電機セットのデイタンクへ燃料を送るポンプユニット。日本では、鋼製タンクをガラス繊維強化プラスチックで覆い、すき間で漏れを検知する二重殻タンクを地下に埋める例が多い。 鋼板（SS400）・ガラス繊維強化プラスチック（二重殻の外殻）・配管用炭素鋼鋼管・ポンプ](https://ygms3208.github.io/parts/data-center-main-fuel-tank/)

## データセンター向け電気・制御系を知る

発電機の電気を配り、切り替え、途切れさせない盤・遮断器・UPSと燃料設備。板金と電気組立、そして工場試験がものづくりの中心になる。

## この系統の特徴

データセンターの電気は、商用の受電から変圧器、配電盤、UPSを通ってサーバへ届き、停電時は発電機の電気が配電盤に入ってくる。この系統の製品は、その経路で電気を「配る」配電盤、「入り切りする」遮断器、「切り替える」自動切替開閉器と並列盤、「途切れさせない」UPS、そして発電機を長時間回すための主燃料タンクである。どれも受注ごとに面数や構成が変わる少量多品種品で、発電機・UPS・配電の各段を冗長（N+1や2N）に組むため、同じ形の盤や遮断器が数多く並ぶ。

## つくり方の見どころ

- 盤の筐体は板金。[タレットパンチプレス](https://ygms3208.github.io/equipment/turret-punch-press/)や[レーザ加工機](https://ygms3208.github.io/equipment/laser-processing-machine/)で穴をあけ、[プレスブレーキ（曲げ加工機）](https://ygms3208.github.io/equipment/press-brake/)で曲げ、[粉体塗装設備](https://ygms3208.github.io/equipment/powder-coating-line/)で仕上げる。主回路の銅導体は[ブスバー加工機](https://ygms3208.github.io/equipment/busbar-processing-machine/)で切断・穴あけ・曲げする。板金機械のNC化と自動化が生産性を大きく左右する分野である。
- 精密加工と真空技術が集まるのは[データセンター用真空遮断器（VCB）](https://ygms3208.github.io/parts/vacuum-circuit-breaker/)の真空バルブ。無酸素銅や接点材の旋削、セラミックと金属を炉の中で一度に接合して封じる[ろう付け炉](https://ygms3208.github.io/equipment/brazing-furnace/)、[ヘリウムリークディテクタ](https://ygms3208.github.io/equipment/helium-leak-detector/)による気密検査など、盤とはまったく違う設備が並ぶ。
- 品質を最後に保証するのは試験。[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)による耐電圧、[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)（継電器試験装置、模擬電源）による保護・切替・同期投入の確認、[負荷試験装置（ロードバンク）](https://ygms3208.github.io/equipment/load-bank/)によるUPSの特性試験など、組み立てた後の試験に時間と設備をかける。

## 営業・現場で押さえたいポイント

- 自動車部品のような大量生産ではなく、図面が毎回違う「一品料理」に近い。求められるのは段取り替えの速い板金機械、図面からNCデータを自動でつくる仕組み、配線の自動加工（[電線切断圧着機](https://ygms3208.github.io/equipment/wire-cutting-crimping-machine/)）など、少量多品種を速く回す設備である。
- 切削の精度が効くのは、遮断器・開閉器の部品（銅導体、接点、操作機構のカム・ラッチ）が中心。[データセンター用主燃料タンク・移送ポンプユニット](https://ygms3208.github.io/parts/data-center-main-fuel-tank/)は製缶品で、[プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)、[ベンディングロール（板曲げロール）](https://ygms3208.github.io/equipment/plate-bending-roll/)、[サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)が主役になる。
- 電気の分野で「DC」は直流（Direct Current）の意味でも使われる。データセンター向けの話をするときは、略さずに言うほうが誤解がない。

## データセンター向け非常用発電のほかの系統

[データセンター向け発電機セット](https://ygms3208.github.io/systems/data-center-generator-set/)[同期発電機](https://ygms3208.github.io/systems/synchronous-generator/)[ガスタービン・ガスエンジン発電](https://ygms3208.github.io/systems/gas-turbine-gas-engine-power/)

---
出典：製造工程図鑑「データセンター向け電気・制御系の部品と製造工程」https://ygms3208.github.io/systems/data-center-power-distribution/（更新 2026-10-19、CC BY-NC 4.0）
