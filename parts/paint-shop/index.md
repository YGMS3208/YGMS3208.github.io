---
title: "塗装工場の製造工程｜表面処理から塗装まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/paint-shop/
description: "塗装工場は表面処理→塗装の流れでつくられる。全8工程の内容と、使う工作機械・検査機、油分除去（水切れ性）などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[完成車工場](https://ygms3208.github.io/systems/vehicle-assembly/)

# 塗装工場の製造工程

塗装工場

前処理薬剤・電着塗料・中塗り／ベース／クリア塗料

（図：塗装工場のイメージ（模式図））

- 工程：8
- 加工・生産設備：7
- 検査・測定：4
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

ホワイトボディに防錆と外観の塗膜（総膜厚100〜130μm前後）をつくる。温湿度とゴミを極限まで管理する工場で、車両工場のエネルギー消費の半分近くを占める。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 塗装工場の工程と設備

### OP10 脱脂・水洗（表面処理）

プレス油と溶接スパッタ、鉄粉を浸漬とスプレーで除去する。

- **設備**：[化成処理設備（前処理）](https://ygms3208.github.io/equipment/conversion-coating-line/)
- **検査**：—
- **管理ポイント**：油分除去（水切れ性）、液温・濃度、鉄粉の持ち込み

### OP20 化成処理（表面処理）

リン酸亜鉛またはジルコニウム系の皮膜をつくり、電着塗膜の密着性と耐食性を高める。

- **設備**：[化成処理設備（前処理）](https://ygms3208.github.io/equipment/conversion-coating-line/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：皮膜量・結晶サイズ、液管理（遊離酸度・全酸度）

### OP30 電着塗装（カチオン電着）（塗装）

車体を電着槽に沈めて通電し、袋部の内側まで均一な防錆塗膜（15〜25μm）をつける。

- **設備**：[電着塗装設備](https://ygms3208.github.io/equipment/electrocoating-line/)、[乾燥・焼付炉](https://ygms3208.github.io/equipment/paint-curing-oven/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：つきまわり性（袋部膜厚）、膜厚、ピンホール、焼付条件

### OP40 シーリング・アンダーコート（塗装）

パネルの合わせ目にシーラーを塗って水の浸入を防ぎ、床下にPVCアンダーコートを吹いて飛び石から守る。

- **設備**：[シーラー・接着剤塗布装置](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：塗布位置・ビード幅、水漏れ・錆の防止、はみ出し

### OP50 中塗り（塗装）

耐チッピング性と下地の平滑化を担う層。近年は中塗りを省く、またはウェットオンウェットで焼付回数を減らす工法が主流。

- **設備**：[塗装ロボット](https://ygms3208.github.io/equipment/painting-robot/)、[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)、[乾燥・焼付炉](https://ygms3208.github.io/equipment/paint-curing-oven/)
- **検査**：—
- **管理ポイント**：膜厚、耐チッピング性、ブツ・タレ、ブースの温湿度

### OP60 ベース・クリア塗装（塗装）

色とメタリック感を出すベースを2ステージで塗り、フラッシュオフ後にクリアを重ねて一度に焼き付ける（3コート1ベーク）。

- **設備**：[塗装ロボット](https://ygms3208.github.io/equipment/painting-robot/)、[塗装ブース](https://ygms3208.github.io/equipment/paint-booth/)、[乾燥・焼付炉](https://ygms3208.github.io/equipment/paint-curing-oven/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：色・肌（オレンジピール）、膜厚、メタリックのムラ、ブツ・ハジキ

### OP70 塗装検査・手直し（検査）

焼付後に照明トンネルで全数を検査し、ブツは研いで磨き、大きな欠陥は補修ラインへ回す。

- **設備**：[塗装補修・研磨設備](https://ygms3208.github.io/equipment/paint-repair-station/)
- **検査**：[塗装外観検査装置](https://ygms3208.github.io/equipment/paint-inspection-system/)、[色差・光沢計](https://ygms3208.github.io/equipment/color-gloss-meter/)
- **管理ポイント**：ブツ・ハジキ・タレの直行率、色差（ΔE）、肌

### OP80 キャビティワックス（塗装）

ドアやサイドシルの袋部にワックスを注入・噴霧し、内側からの錆を防ぐ。

- **設備**：[シーラー・接着剤塗布装置](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)
- **検査**：—
- **管理ポイント**：注入量、袋部への到達、垂れ

## この部品で使う設備

加工・生産設備

- [乾燥・焼付炉 ×3](https://ygms3208.github.io/equipment/paint-curing-oven/)

- [化成処理設備（前処理） ×2](https://ygms3208.github.io/equipment/conversion-coating-line/)

- [シーラー・接着剤塗布装置 ×2](https://ygms3208.github.io/equipment/sealer-adhesive-dispenser/)

- [塗装ロボット ×2](https://ygms3208.github.io/equipment/painting-robot/)

- [塗装ブース ×2](https://ygms3208.github.io/equipment/paint-booth/)

- [電着塗装設備](https://ygms3208.github.io/equipment/electrocoating-line/)

- [塗装補修・研磨設備](https://ygms3208.github.io/equipment/paint-repair-station/)

検査・測定・試験機

- [膜厚計 ×3](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [塗装外観検査装置](https://ygms3208.github.io/equipment/paint-inspection-system/)

- [色差・光沢計](https://ygms3208.github.io/equipment/color-gloss-meter/)

## 塗装工場の加工法と工作機械を詳しく

[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[自動車の塗装とは](https://ygms3208.github.io/methods/painting/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)

---
出典：製造工程図鑑「塗装工場の製造工程」https://ygms3208.github.io/parts/paint-shop/（更新 2026-10-19、CC BY-NC 4.0）
