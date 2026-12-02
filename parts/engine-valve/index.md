---
title: "吸排気バルブの製造工程｜接合から研削まで8工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/engine-valve/
description: "吸排気バルブは接合→鍛造→熱処理→切削→…の流れでつくられる。全8工程の内容と、使う工作機械・検査機、接合強度などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[エンジン](https://ygms3208.github.io/systems/engine/)

# 吸排気バルブの製造工程

吸排気バルブ

耐熱鋼（SUH35・SUH11）・Ni基合金（NCF751）

（図：吸排気バルブのイメージ（模式図））

- 工程：8
- 加工・生産設備：11
- 検査・測定：3
- 搭載するパワートレイン ガソリン ×16 ディーゼル ×16 ハイブリッド ×16 軽 ×12 EV

燃焼室を開閉する。排気側は800℃級にさらされるため、傘部と軸部を別材料で摩擦圧接するのが一般的。

## 部位と断面

1. 1
**傘部（フェース）**燃焼室側。排気側は耐熱鋼・Ni基合金
2. 2
**シート面（45°）**バルブシートに当たる面。ステライト肉盛り＋研削
3. 3
**軸部（ステム）**ガイドを往復する。径公差数μm・窒化/めっき
4. 4
**コッター溝**リテーナとコッターで保持する溝
5. 5
**軸端**ロッカー・リフタが当たる。端面焼入れ
6. 6
**摩擦圧接部**傘部材と軸部材の接合位置（異材）

## 8の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## 吸排気バルブの工程と設備

### OP10 摩擦圧接（接合）

傘部用の耐熱鋼と軸部用の鋼を回転させて押し付け、摩擦熱で接合する。

- **設備**：[摩擦圧接機](https://ygms3208.github.io/equipment/friction-welding-machine/)
- **検査**：[渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)
- **管理ポイント**：接合強度、バリ

### OP20 電気アプセット・傘部鍛造（鍛造）

軸端を通電加熱して玉状に据え込み、型鍛造で傘部をつくる。

- **設備**：[アプセッタ（電気アプセット）](https://ygms3208.github.io/equipment/electric-upsetter/)、[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：欠肉、メタルフロー

### OP30 熱処理（熱処理）

材料に応じて溶体化・時効や焼入れ焼戻しを行う。

- **設備**：[溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)
- **検査**：—
- **管理ポイント**：硬さ

### OP40 フェース肉盛り（接合）

排気バルブのシート面にステライトなどの耐摩耗合金をプラズマ粉体肉盛りする。

- **設備**：[PTA肉盛り溶接機](https://ygms3208.github.io/equipment/pta-hardfacing-machine/)
- **検査**：—
- **管理ポイント**：肉盛り厚、希釈率、割れ

### OP50 旋削（切削）

傘部と軸部を旋削する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：寸法

### OP60 軸部・シート面研削（研削）

軸部をセンタレス研削し、シート面（45°）をアンギュラ研削する。軸端は焼き入れる。

- **設備**：[センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)、[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)、[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)
- **検査**：—
- **管理ポイント**：軸径（数μm）、シート面の振れ

### OP70 表面処理（表面処理）

軸部に窒化や硬質クロムめっきを施して耐摩耗性を上げる。

- **設備**：[窒化・軟窒化炉](https://ygms3208.github.io/equipment/nitriding-furnace/)、[めっき設備](https://ygms3208.github.io/equipment/plating-line/)
- **検査**：—
- **管理ポイント**：窒化層深さ、めっき膜厚

### OP80 検査（検査）

寸法・外観・接合部を全数確認する。

- **設備**：—
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)、[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)
- **管理ポイント**：寸法、シート面の傷

## この部品で使う設備

加工・生産設備

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [アプセッタ（電気アプセット）](https://ygms3208.github.io/equipment/electric-upsetter/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [溶体化・時効炉](https://ygms3208.github.io/equipment/solution-aging-furnace/)

- [窒化・軟窒化炉](https://ygms3208.github.io/equipment/nitriding-furnace/)

- [めっき設備](https://ygms3208.github.io/equipment/plating-line/)

- [PTA肉盛り溶接機](https://ygms3208.github.io/equipment/pta-hardfacing-machine/)

- [摩擦圧接機](https://ygms3208.github.io/equipment/friction-welding-machine/)

検査・測定・試験機

- [自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)

## 吸排気バルブの加工法と工作機械を詳しく

[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[センタレス研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/centerless-grinder/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)

---
出典：製造工程図鑑「吸排気バルブの製造工程」https://ygms3208.github.io/parts/engine-valve/（更新 2026-10-19、CC BY-NC 4.0）
