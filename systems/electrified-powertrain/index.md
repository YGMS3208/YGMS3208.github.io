---
title: "電動化ユニットの部品と製造工程｜12部品・82工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/systems/electrified-powertrain/
description: "BEV・HEV・PHEVの心臓部。化学プロセスの電池、電磁鋼板と銅線のモータ、半導体のインバータ、高精度歯車の減速機と、自動車の中でも工程の性格が最も多様な領域。収録部品：リチウムイオン電池セル（角形）、電池モジュール・パック…"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
SYSTEM 06

# 電動化ユニットの部品と製造工程

電動化ユニット

BEV・HEV・PHEV の心臓部。化学プロセスの電池、電磁鋼板と銅線のモータ、半導体のインバータ、高精度歯車の減速機と、自動車の中でも工程の性格が最も多様な領域。

- 部品：12
- 工程：82
- 機械加工の工程：16
- 詳細工程図のある部品：3

## 電動化ユニットの部品

- [リチウムイオン電池セル（角形） 電極をつくる前工程、セルに組み立てる中工程、化成・検査の後工程に分かれる。ドライルームと異物管理が品質を左右する。 正極：NCM・LFP＋導電助剤＋PVDF／負極：黒鉛＋CMC・SBR／セパレータ・電解液・アルミ缶](https://ygms3208.github.io/parts/prismatic-lithium-ion-cell/)

- [電池モジュール・パック セルを数十〜数百個つなぎ、冷却・監視・保護の機能を持たせて車体床下に積む。高電圧の安全と気密が最優先。 セル・アルミ押出材またはダイカスト・鋼板](https://ygms3208.github.io/parts/battery-pack/)

- [駆動モータ ステータ 電磁鋼板を積層したコアに銅線を巻いたもの。平角線をU字に曲げて挿入する「ヘアピン巻線」で銅の占積率を高めるのが主流。 無方向性電磁鋼板（0.2〜0.3mm）・平角銅線（エナメル被覆）](https://ygms3208.github.io/parts/traction-motor-stator/)

- [駆動モータ ロータ 磁石を埋め込んだ回転子（IPMモータ）。毎分1.5〜2万回転で回るため、磁石の固定とバランスが重要。 電磁鋼板・ネオジム焼結磁石・機械構造用鋼（シャフト）](https://ygms3208.github.io/parts/traction-motor-rotor/)

- [モータ・e-Axleハウジング モータ・減速機・インバータを収める大型ケース。冷却水路を持つものも多い。 アルミ合金（ADC12）](https://ygms3208.github.io/parts/e-axle-housing/)

- [パワーモジュール（SiC・IGBT） インバータの中核で、電池の直流をモータの交流に変える。ウェハ工程は半導体メーカーが担い、ここではチップを組み立てる後工程を扱う。 SiC・Siパワー半導体チップ・セラミック絶縁基板・銅ベース](https://ygms3208.github.io/parts/power-module/)

- [インバータ（組立） モータを駆動する電力変換器。パワーモジュール、平滑コンデンサ、バスバー、制御基板を冷却器付きのケースにまとめる。 パワーモジュール・制御基板・コンデンサ・アルミダイカストケース](https://ygms3208.github.io/parts/inverter/)

- [バッテリケース（電池パック筐体） 数百kgの電池を床下で守る長さ2m級の箱。衝突からセルを守る強度、冷却水路の気密、IP67相当の防水を両立させる。アルミ押出材を摩擦攪拌接合（FSW）で組む構造が主流で、一体ダイカストや鋼板プレスの筐体もある。 アルミ押出形材（6000系）・アルミダイカスト・超ハイテン鋼板](https://ygms3208.github.io/parts/battery-case/)

- [モータシャフト（中空）・レゾルバ ロータを支え、毎分1.5〜2万回転で回る軸。軽量化と冷却油路のため中空にし、スプライン、軸受部、ロータの圧入部、回転角を検出するレゾルバの取付部を精密に仕上げる。 機械構造用鋼（SCM440）・肌焼鋼、電磁鋼板（レゾルバ）](https://ygms3208.github.io/parts/motor-shaft-resolver/)

- [動力分割機構（遊星歯車） ハイブリッドのトランスアクスルで、エンジン・発電機・モータの回転を分けて合わせる遊星歯車。内歯のリングギヤ、中心のサンギヤ、その周りを回るピニオンをキャリアで束ねる。 肌焼鋼（SCr420H・SCM420H）・焼結合金（キャリア）](https://ygms3208.github.io/parts/power-split-device/)

- [e-Axle減速機ギヤ モータの高回転を減速してタイヤへ伝える。エンジンの音にかき消されないため、変速機以上に歯面精度とNVH対策が厳しい。 肌焼鋼（SCr420H・SCM420H）](https://ygms3208.github.io/parts/e-axle-reduction-gear/)

- [e-Axle組立・試験 モータ、インバータ、減速機を一体化した駆動ユニットを組み立て、全数を実働試験する。 モータ・インバータ・減速機・ハウジング](https://ygms3208.github.io/parts/e-axle-assembly/)

## 自動車のほかの系統

[完成車工場](https://ygms3208.github.io/systems/vehicle-assembly/)[ボディ部品](https://ygms3208.github.io/systems/body/)[エンジン](https://ygms3208.github.io/systems/engine/)[駆動系](https://ygms3208.github.io/systems/drivetrain/)[シャシー](https://ygms3208.github.io/systems/chassis/)[電装・電子](https://ygms3208.github.io/systems/electrical-electronics/)[内装・安全部品](https://ygms3208.github.io/systems/interior-safety/)[外装・ガラス](https://ygms3208.github.io/systems/exterior/)[タイヤ・ホイール](https://ygms3208.github.io/systems/tires-wheels/)[熱マネジメント](https://ygms3208.github.io/systems/thermal-management/)[締結・共通部品](https://ygms3208.github.io/systems/fasteners-components/)

---
出典：製造工程図鑑「電動化ユニットの部品と製造工程」https://ygms3208.github.io/systems/electrified-powertrain/（更新 2026-10-19、CC BY-NC 4.0）
