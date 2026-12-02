---
title: "車体溶接工場（ボデー）の製造工程｜接合など6工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/body-shop/
description: "車体溶接工場（ボデー）は接合の流れでつくられる。全6工程の内容と、使う工作機械・検査機、溶接電流・加圧力・通電時間などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[完成車工場](https://ygms3208.github.io/systems/vehicle-assembly/)

# 車体溶接工場（ボデー）の製造工程

車体溶接工場（ボデー）

プレスパネル・購入パネル（ホットスタンプ材・パッチ類）

（図：車体溶接工場（ボデー）のイメージ（模式図））

- 工程：6
- 加工・生産設備：9
- 検査・測定：7
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

約300〜400点のパネルを3,000〜5,000点のスポット溶接と接着・レーザ溶接でつなぎ、ホワイトボディ（BIW）をつくる。自動化率は90%を超える。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 車体溶接工場（ボデー）の工程と設備

### OP10 サブアッセンブリ（接合）

ピラー、ダッシュ、フロア、サイドメンバなどを小物から順に組み上げる。ナット・ボルトはプロジェクション溶接で付ける。

- **設備**：[スポット溶接ロボット](https://ygms3208.github.io/equipment/spot-welding-robot/)、[抵抗溶接機（プロジェクション・シーム）](https://ygms3208.github.io/equipment/resistance-welding-machine/)、[アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)、[破壊検査（たがね・剥離）](https://ygms3208.github.io/equipment/destructive-weld-testing/)
- **管理ポイント**：溶接電流・加圧力・通電時間、チップドレス管理、ナゲット径、打点数

### OP20 アンダーボディ組立（接合）

フロント・センター・リアのフロアを結合して車体の土台をつくる。構造用接着剤を併用して剛性を上げる。

- **設備**：[スポット溶接ロボット](https://ygms3208.github.io/equipment/spot-welding-robot/)、[シーラー・接着剤塗布装置](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：基準穴位置、接着剤の塗布量・位置、溶接打点

### OP30 メインボデー組立（フレーミング）（接合）

左右ボディサイド、ルーフ、アンダーボディを総組治具で一度に拘束し、仮付け溶接する。車体精度の大半がここで決まる。

- **設備**：[ボデー総組治具（フレーミングシステム）](https://ygms3208.github.io/equipment/body-framing-system/)、[スポット溶接ロボット](https://ygms3208.github.io/equipment/spot-welding-robot/)、[レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)
- **検査**：—
- **管理ポイント**：基準穴位置（±0.5〜1.0mm）、クランプ順序、治具の熱変形、打点抜け

### OP40 増打ち（リスポット）（接合）

総組では最小限の打点で形を決め、治具から外した後に残りの打点を増打ちして強度を確保する。

- **設備**：[スポット溶接ロボット](https://ygms3208.github.io/equipment/spot-welding-robot/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：打点抜け、散り（スパッタ）、電極摩耗

### OP50 蓋物組付け（ドア・フード・トランク）（接合）

ドア・フードはアウターパネルの縁をインナーに折り返すヘミングで一体化し、ボデーにヒンジで取り付ける。アルミ材は機械的接合を使う。

- **設備**：[ヘミング装置](https://ygms3208.github.io/equipment/hemming-machine/)、[機械的接合装置（SPR・FDS）](https://ygms3208.github.io/equipment/mechanical-joining-system/)、[ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)
- **検査**：[隙間・段差計測装置](https://ygms3208.github.io/equipment/gap-flush-measuring-system/)
- **管理ポイント**：建付け（隙間・段差 ±0.5mm級）、ヘム部の巻き込み不良、ヘム割れ

### OP60 メタルフィニッシュ・車体精度検査（検査）

外板のブツ・へこみを手直しし、全数インライン計測と抜取CMM測定で車体精度を保証する。

- **設備**：—
- **検査**：[インライン車体計測システム](https://ygms3208.github.io/equipment/inline-body-measuring-system/)、[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)、[面ひずみ検査装置](https://ygms3208.github.io/equipment/panel-surface-inspection/)
- **管理ポイント**：車体寸法の工程能力（Cpk）、外板のへこみ・ブツ、シーラー前の清浄度

## この部品で使う設備

加工・生産設備

- [スポット溶接ロボット ×4](https://ygms3208.github.io/equipment/spot-welding-robot/)

- [ヘミング装置](https://ygms3208.github.io/equipment/hemming-machine/)

- [アーク溶接ロボット](https://ygms3208.github.io/equipment/arc-welding-robot/)

- [抵抗溶接機（プロジェクション・シーム）](https://ygms3208.github.io/equipment/resistance-welding-machine/)

- [レーザ溶接機](https://ygms3208.github.io/equipment/laser-welding-machine/)

- [機械的接合装置（SPR・FDS）](https://ygms3208.github.io/equipment/mechanical-joining-system/)

- [シーラー・接着剤塗布装置](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)

- [ボデー総組治具（フレーミングシステム）](https://ygms3208.github.io/equipment/body-framing-system/)

- [ナットランナー](https://ygms3208.github.io/equipment/nutrunner/)

検査・測定・試験機

- [超音波探傷装置 ×2](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [インライン車体計測システム](https://ygms3208.github.io/equipment/inline-body-measuring-system/)

- [隙間・段差計測装置](https://ygms3208.github.io/equipment/gap-flush-measuring-system/)

- [面ひずみ検査装置](https://ygms3208.github.io/equipment/panel-surface-inspection/)

- [破壊検査（たがね・剥離）](https://ygms3208.github.io/equipment/destructive-weld-testing/)

## 車体溶接工場（ボデー）の加工法と工作機械を詳しく

[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)

---
出典：製造工程図鑑「車体溶接工場（ボデー）の製造工程」https://ygms3208.github.io/parts/body-shop/（更新 2026-10-19、CC BY-NC 4.0）
