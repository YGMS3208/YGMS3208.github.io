---
title: "クランクシャフトの製造工程｜鍛造から研削まで16工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/crankshaft/
description: "クランクシャフトは鍛造→熱処理→切削→研削→…の流れでつくられる。全16工程の内容と、使う工作機械・検査機、加熱温度（スケール・脱炭）などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[エンジン](https://ygms3208.github.io/systems/engine/)

# クランクシャフトの製造工程

クランクシャフト

炭素鋼（S45C・S50C）・非調質鋼／ダクタイル鋳鉄（FCD700）

（図：クランクシャフトのイメージ（模式図））

- 工程：16
- 加工・生産設備：17
- 検査・測定：6
- 搭載するパワートレイン ガソリン ディーゼル ハイブリッド 軽 EV

ピストンの往復運動を回転に変える、エンジンで最も重要な回転部品。鍛造→機械加工→高周波焼入れ→研削の流れで、ピン・ジャーナルの真円度は1〜3μmが求められる。

## 部位と断面

1. 1
**メインジャーナル**5か所。軸受メタルで支持、真円度1〜3μm
2. 2
**クランクピン**コンロッドが付く偏心軸。ストローク・位相を管理
3. 3
**カウンタウェイト**回転のつり合いをとる。バランス修正の穴をあける
4. 4
**フィレットR**ピン・ジャーナル根元の隅R。疲労強度の要（焼入れ・ロール）
5. 5
**油穴**ジャーナルからピンへ油を送る斜め穴
6. 6
**フランジ**フライホイール取付面。振れ・ボルト穴位置
7. 7
**前端（スナウト）**プーリ・タイミングギヤの取付部

## 16の工程で、できあがる。

青い線はその工程で加工する面です。選ぶと工程図と設備を開きます。

## クランクシャフトの工程と設備

### OP10 素材切断・加熱（鍛造）

棒鋼を定寸に切断し、誘導加熱で1,200〜1,250℃に加熱する。

- **設備**：[ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)、[誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)
- **検査**：—
- **管理ポイント**：加熱温度（スケール・脱炭）、重量ばらつき

### OP20 熱間鍛造（鍛造）

前成形→荒打ち→仕上げ打ちでクランク形状をつくる。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)
- **検査**：—
- **管理ポイント**：欠肉・かぶり（しわ）、型寿命、型温度・潤滑

### OP30 バリ抜き・ひねり・コイニング（鍛造）

余分なバリを抜き、必要に応じてひねりで位相を付け、寸法を整える。

- **設備**：[トリミングプレス](https://ygms3208.github.io/equipment/trim-press/)
- **検査**：—
- **管理ポイント**：バリの残り、曲がり

### OP40 制御冷却・ショット（熱処理）

非調質鋼は鍛造後の冷却速度で強度を出す。冷却後にスケールをショットで落とす。

- **設備**：[制御冷却装置](https://ygms3208.github.io/equipment/controlled-cooling-system/)、[ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)
- **検査**：—
- **管理ポイント**：冷却速度（硬さ・組織）、スケール

### OP50 探傷・硬さ検査（検査）

鍛造割れ・かぶりと硬さを確認する。

- **設備**：—
- **検査**：[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)、[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：鍛造欠陥、硬さ

### OP60 マスセンタリング（切削）

質量中心を測ってセンタ穴を加工し、後のバランス修正量を最小にする。

- **設備**：[マスセンタリングマシン](https://ygms3208.github.io/equipment/mass-centering-machine/)
- **検査**：—
- **管理ポイント**：初期アンバランス量

### OP70 端面・フランジ旋削（切削）

フランジ、前端、ジャーナル端面を旋削する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：全長、フランジの振れ

### OP80 ピン・ジャーナル荒加工（切削）

内刃式／外刃式ミーリングまたはターンブローチで、ピンとジャーナルを荒加工する。

- **設備**：[クランクシャフトミラー](https://ygms3208.github.io/equipment/crankshaft-milling-machine/)、[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：取り代、カウンタウェイトの形状

### OP90 油穴加工（切削）

ジャーナルからピンへ通じる斜め油穴をガンドリルで加工する。

- **設備**：[ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)
- **検査**：—
- **管理ポイント**：穴位置、貫通、交差部のバリ

### OP100 高周波焼入れ（熱処理）

ピン・ジャーナル・フィレット部を高周波で焼き入れ、耐摩耗性と疲労強度を上げる。

- **設備**：[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)
- **検査**：[渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)、[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬化層深さ・パターン、表面硬さ、焼割れ

### OP110 曲がり矯正（鍛造）

焼入れで生じた曲がりをプレスで矯正する。

- **設備**：[矯正機](https://ygms3208.github.io/equipment/straightening-machine/)
- **検査**：—
- **管理ポイント**：振れ量、矯正による割れ

### OP120 ピン・ジャーナル研削（研削）

CBN砥石でジャーナルとピンを研削する。ジャーナルを回転中心にしたまま、砥石台を追従させてピンを研削する。

- **設備**：[クランクシャフト研削盤](https://ygms3208.github.io/equipment/crankshaft-grinder/)
- **検査**：[インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)
- **管理ポイント**：真円度（1〜3μm）、径寸法、ピンのストローク・位相、研削焼け

### OP130 フィレットロール（表面処理）

フィレット部をローラで押し固めて圧縮残留応力を与え、疲労強度を上げる（焼入れの代わりに使うこともある）。

- **設備**：[フィレットロール機](https://ygms3208.github.io/equipment/fillet-rolling-machine/)
- **検査**：—
- **管理ポイント**：ロール荷重、疲労強度

### OP140 ラッピング（マイクロフィニッシュ）（研削）

テープや砥石でジャーナル・ピンの表面を仕上げ、軸受との油膜を安定させる。

- **設備**：[超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)
- **検査**：[表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)
- **管理ポイント**：表面粗さ（Ra0.1〜0.2μm）、形状の崩れ

### OP150 バランス修正（検査）

回転アンバランスを測り、カウンタウェイトに穴をあけて修正する。

- **設備**：[バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)
- **検査**：—
- **管理ポイント**：残留アンバランス量

### OP160 洗浄・最終検査（検査）

洗浄後、ピン・ジャーナル径、真円度、位相を全数自動測定する。

- **設備**：[洗浄機](https://ygms3208.github.io/equipment/parts-washer/)
- **検査**：[シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)、[磁粉探傷装置](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)
- **管理ポイント**：寸法の全数保証、清浄度、微細割れ

## この部品で使う設備

加工・生産設備

- [NC旋盤 ×2](https://ygms3208.github.io/equipment/cnc-lathe/)

- [クランクシャフトミラー](https://ygms3208.github.io/equipment/crankshaft-milling-machine/)

- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [クランクシャフト研削盤](https://ygms3208.github.io/equipment/crankshaft-grinder/)

- [超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/)

- [フィレットロール機](https://ygms3208.github.io/equipment/fillet-rolling-machine/)

- [トリミングプレス](https://ygms3208.github.io/equipment/trim-press/)

- [ショットブラスト機](https://ygms3208.github.io/equipment/shot-blasting-machine/)

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)

- [ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)

- [矯正機](https://ygms3208.github.io/equipment/straightening-machine/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [制御冷却装置](https://ygms3208.github.io/equipment/controlled-cooling-system/)

- [洗浄機](https://ygms3208.github.io/equipment/parts-washer/)

- [マスセンタリングマシン](https://ygms3208.github.io/equipment/mass-centering-machine/)

- [バランシングマシン](https://ygms3208.github.io/equipment/balancing-machine/)

検査・測定・試験機

- [磁粉探傷装置 ×2](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [硬さ試験機 ×2](https://ygms3208.github.io/equipment/hardness-tester/)

- [インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)

- [表面粗さ・輪郭形状測定機](https://ygms3208.github.io/equipment/surface-profilometer/)

- [シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)

- [渦流探傷装置](https://ygms3208.github.io/equipment/eddy-current-tester/)

## クランクシャフトの加工法と工作機械を詳しく

[鍛造とは](https://ygms3208.github.io/methods/forging/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)

---
出典：製造工程図鑑「クランクシャフトの製造工程」https://ygms3208.github.io/parts/crankshaft/（更新 2026-10-19、CC BY-NC 4.0）
