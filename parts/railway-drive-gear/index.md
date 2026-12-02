---
title: "駆動歯車装置の製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/railway-drive-gear/
description: "電車のモータの回転を、減速して車軸に伝える歯車の組。モータ側の小歯車と、車軸に圧入した大歯車がはすば歯車でかみ合い、歯数比はおよそ1：6前後。浸炭焼入れした歯を研削で仕上げ、静かに長く回るように歯当たりを整える。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-30
updated: 2026-12-01
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[台車・輪軸](https://ygms3208.github.io/systems/railway-running-gear/)

# 駆動歯車装置の製造工程

駆動歯車装置（大歯車・小歯車）

浸炭鋼（SNCM など）の鍛造品

（図：駆動歯車装置（大歯車・小歯車）のイメージ（模式図））

- 工程：6
- 加工・生産設備：11
- 検査・測定：6
- 業界 鉄道車両

電車のモータの回転を、減速して車軸に伝える歯車の組。モータ側の小歯車と、車軸に圧入した大歯車がはすば歯車でかみ合い、歯数比はおよそ1：6前後。浸炭焼入れした歯を研削で仕上げ、静かに長く回るように歯当たりを整える。

## つくり方の勘どころ

- 静かさは歯の研削で: 浸炭焼入れでひずんだ歯を研削で仕上げ、JIS 4〜5級（目安）の精度にそろえる。歯形と歯すじに少しのふくらみ（クラウニング）を付けて片当たりを防ぐ。
- 大歯車は車軸に圧入: 車軸にはめる穴は、締め代を管理して圧入する。圧入の荷重の曲線を記録する。
- 長い寿命: 数十年、数百万kmを走る。歯面の焼けや割れを1つも残さない。
- 歯車箱の油: 歯車箱の中の油の量と清浄度が、歯面の寿命を左右する。

## 6の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 駆動歯車装置（大歯車・小歯車）の工程と設備

### OP10 鍛造・焼ならし（鍛造）

素材を鍛造してリング・軸の形にし、焼ならしで削りやすい組織にそろえる。

- **設備**：[熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)、[焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)
- **検査**：[超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)
- **管理ポイント**：組織、内部欠陥

### OP20 旋削（切削）

内径・外径・端面を削り、歯切りの基準をつくる。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)
- **検査**：—
- **管理ポイント**：基準面の振れ

### OP30 歯切り（歯車）

ホブで歯を切り、歯の角を面取りする。

- **設備**：[ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)、[歯車面取り・バリ取り機](https://ygms3208.github.io/equipment/gear-chamfering-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)
- **管理ポイント**：研削代

### OP40 浸炭焼入れ・焼戻し（熱処理）

歯の表面を浸炭して焼入れし、焼戻す。ひずみを小さくするため、置き方と冷やし方を管理する。

- **設備**：[浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬化層深さ、ひずみ

### OP50 内径・歯の研削（研削）

内径を研削して基準にし、歯を歯車研削盤で仕上げる。歯面の研削焼けを検査する。

- **設備**：[内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)、[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)
- **検査**：[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/)、[金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)
- **管理ポイント**：JIS 精度等級、研削焼け

### OP60 圧入・歯当たり確認（組立）

大歯車を車軸に圧入し、歯車箱に組んで歯当たりと音を確かめる。

- **設備**：[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)
- **検査**：[歯車かみあい試験機](https://ygms3208.github.io/equipment/gear-rolling-tester/)、[駆動系試験装置（NVH）](https://ygms3208.github.io/equipment/drivetrain-nvh-test-bench/)
- **管理ポイント**：圧入荷重、歯当たり、音

## この部品で使う設備

加工・生産設備

- [熱間鍛造プレス](https://ygms3208.github.io/equipment/hot-forging-press/)

- [焼鈍・焼ならし炉](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)

- [立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)

- [歯車面取り・バリ取り機](https://ygms3208.github.io/equipment/gear-chamfering-machine/)

- [浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [内面研削盤](https://ygms3208.github.io/equipment/internal-grinder/)

- [歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)

- [圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)

検査・測定・試験機

- [超音波探傷装置](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [歯車測定機 ×2](https://ygms3208.github.io/equipment/gear-measuring-machine/)

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [金属顕微鏡・断面観察](https://ygms3208.github.io/equipment/metallographic-microscope/)

- [歯車かみあい試験機](https://ygms3208.github.io/equipment/gear-rolling-tester/)

- [駆動系試験装置（NVH）](https://ygms3208.github.io/equipment/drivetrain-nvh-test-bench/)

## 駆動歯車装置（大歯車・小歯車）の加工法と工作機械を詳しく

[切削加工とは](https://ygms3208.github.io/methods/machining/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[歯切り・歯車加工とは](https://ygms3208.github.io/methods/gear-cutting/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)[立形旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/vertical-turning-lathe/)[ホブ盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-hobbing-machine/)[内面研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/internal-grinder/)[歯車研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/gear-grinding-machine/)

---
出典：製造工程図鑑「駆動歯車装置の製造工程」https://ygms3208.github.io/parts/railway-drive-gear/（更新 2026-12-01、CC BY-NC 4.0）
