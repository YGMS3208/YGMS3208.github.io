---
title: "チタンファスナの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/titanium-fastener/
description: "機体の外板や桁を締結する、チタン合金の高強度ボルト。1機に数十万本使われる。頭部を熱間で圧造し、ねじは熱処理の後に転造してねじ底に圧縮の残留応力を残し、疲労強度を上げる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[機体構造・降着装置](https://ygms3208.github.io/systems/airframe-structures/)

# チタンファスナの製造工程

チタンファスナ（航空機用ボルト）

チタン合金（Ti-6Al-4V）

（図：チタンファスナ（航空機用ボルト）のイメージ（模式図））

- 工程：6
- 加工・生産設備：8
- 検査・測定：8
- 業界 航空機・宇宙

機体の外板や桁を締結する、チタン合金の高強度ボルト。1機に数十万本使われる。頭部を熱間で圧造し、ねじは熱処理の後に転造してねじ底に圧縮の残留応力を残し、疲労強度を上げる。

## つくり方の勘どころ

- ねじは熱処理の後に転造: 削ったねじより、転造したねじのほうが、ねじ底に圧縮の応力が残って疲労に強い。熱処理の後に転造するのが航空機用の決まり。
- 頭の下の丸み: 頭と軸のつなぎの丸み（フィレット）は応力が集まる所。丸みを付けたうえでフィレットロールして強くする。
- はめあいの精度: 穴と軸のすき間をほとんどなくす（締まりばめに近い）ため、軸径は研削で数μmにそろえる。
- ロットの記録: 材料の溶解ロットから熱処理・検査まで、ロットごとに記録をつなぐ。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## チタンファスナ（航空機用ボルト）の工程と設備

### OP10 線材の切断・熱間圧造（鍛造）

チタンの線材を切り、誘導加熱して頭部を圧造する。チタンは冷間では割れやすいため、温度を管理して熱間で成形する。

- **設備**：[誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)、[パーツフォーマ（冷間圧造機）](https://ygms3208.github.io/equipment/cold-former/)
- **検査**：—
- **管理ポイント**：頭部の形、割れ

### OP20 溶体化・時効（熱処理）

熱処理で引張強さ 1,100MPa 級に合わせる。表面の酸化層（アルファケース）が残らないよう雰囲気を管理する。

- **設備**：[真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)
- **検査**：[材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)、[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：強さ、アルファケースがないこと

### OP30 軸径の研削・頭部の仕上げ（研削）

軸径をセンタレス研削で仕上げ、頭部の形と座面を旋削で整える。

- **設備**：[センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)、[自動旋盤（主軸移動形）](https://ygms3208.github.io/equipment/swiss-type-lathe/)
- **検査**：[自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)
- **管理ポイント**：軸径、真円度

### OP40 フィレットロール・ねじ転造（切削）

頭の下の丸みをロールで押し固め、ねじを転造する。どちらも表面に圧縮の残留応力をつくる。

- **設備**：[フィレットロール機](https://ygms3208.github.io/equipment/fillet-rolling-machine/)、[転造盤](https://ygms3208.github.io/equipment/form-rolling-machine/)
- **検査**：[金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)
- **管理ポイント**：ねじ山の形、折れ込みがないこと

### OP50 表面処理（表面処理）

かじり止めと電食を防ぐために、アルミのコーティングや潤滑皮膜をつける。

- **設備**：[コーティング装置](https://ygms3208.github.io/equipment/coating-machine/)
- **検査**：[膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)
- **管理ポイント**：皮膜の厚さ

### OP60 検査・試験（検査）

ねじと寸法を全数測り、抜き取りで引張・疲労試験を行う。表面の割れは浸透探傷で確かめる。

- **設備**：—
- **検査**：[画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)、[疲労・耐久試験機](https://ygms3208.github.io/equipment/fatigue-testing-machine/)、[浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)
- **管理ポイント**：ねじの合否、疲労寿命

## この部品で使う設備

加工・生産設備

- [誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)

- [パーツフォーマ（冷間圧造機）](https://ygms3208.github.io/equipment/cold-former/)

- [真空熱処理炉](https://ygms3208.github.io/equipment/vacuum-heat-treatment-furnace/)

- [センタレス研削盤](https://ygms3208.github.io/equipment/centerless-grinder/)

- [自動旋盤（主軸移動形）](https://ygms3208.github.io/equipment/swiss-type-lathe/)

- [フィレットロール機](https://ygms3208.github.io/equipment/fillet-rolling-machine/)

- [転造盤](https://ygms3208.github.io/equipment/form-rolling-machine/)

- [コーティング装置](https://ygms3208.github.io/equipment/coating-machine/)

検査・測定・試験機

- [材料試験機（引張・衝撃）](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [自動計測機（エア・電気マイクロ）](https://ygms3208.github.io/equipment/automatic-gauging-system/)

- [金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)

- [膜厚計](https://ygms3208.github.io/equipment/coating-thickness-gauge/)

- [画像検査装置](https://ygms3208.github.io/equipment/vision-inspection-system/)

- [疲労・耐久試験機](https://ygms3208.github.io/equipment/fatigue-testing-machine/)

- [浸透探傷設備](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

## チタンファスナ（航空機用ボルト）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[センタレス研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/centerless-grinder/)[主軸移動形自動旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/swiss-type-lathe/)

---
出典：製造工程図鑑「チタンファスナの製造工程」https://ygms3208.github.io/parts/titanium-fastener/（更新 2026-12-01、CC BY-NC 4.0）
