---
title: "精密ボールねじの製造工程｜工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/precision-ball-screw/
description: "工作機械や半導体製造装置の送り軸に使う、ねじ溝を研削で仕上げた精密ボールねじ。ねじ軸の溝を高周波焼入れで硬くした後、ねじ研削盤でリード（1回転で進む量）の誤差を数μm以内に仕上げる。ナットに鋼球を入れて予圧をかけ、ガタのない滑らかな動きをつくる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-11-06
updated: 2026-11-25
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[ボールねじ](https://ygms3208.github.io/systems/ball-screws/)

# 精密ボールねじの製造工程

精密ボールねじ（研削ボールねじ）

ねじ軸：クロムモリブデン鋼・軸受鋼（SCM・SUJ2）／ナット：肌焼鋼

（図：精密ボールねじ（研削ボールねじ）のイメージ（模式図））

- 工程：10
- 加工・生産設備：9
- 検査・測定：5
- 業界 機械要素・金型

工作機械や半導体製造装置の送り軸に使う、ねじ溝を研削で仕上げた精密ボールねじ。ねじ軸の溝を高周波焼入れで硬くした後、ねじ研削盤でリード（1回転で進む量）の誤差を数μm以内に仕上げる。ナットに鋼球を入れて予圧をかけ、ガタのない滑らかな動きをつくる。

## つくり方の勘どころ

- リード精度が命: ボールねじの位置決め精度は、ねじ溝のリードの誤差で決まる。精度等級はJIS B 1192-3（ISO 3408-3）で決められ、現場ではC0〜C10の呼び方が広く使われる。工作機械にはC3〜C5級が多い。
- 研削と転造: 精密品はねじ溝を研削で、安価な量産品は転造（ダイスで押し付けて溝をつくる）で仕上げる。転造品は精度等級が下がる代わりに、安く速くつくれる。
- 曲がりとの戦い: 長く細い軸は、焼入れや研削の熱で曲がる。工程の途中で何度も曲がりを測って矯正する。
- 予圧の調整: ナットとねじ軸のすき間をなくすため、少し大きな鋼球を入れるなどして予圧をかける。予圧が強すぎると発熱し、弱すぎるとガタが出る。

## 10の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 精密ボールねじ（研削ボールねじ）の工程と設備

### OP10 材料切断・矯正（素材）

棒鋼を必要な長さに切断し、曲がりを矯正する。長い軸ほど素材の真直度がその後の工程に効く。

- **設備**：[ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)、[矯正機](https://ygms3208.github.io/equipment/straightening-machine/)
- **検査**：—
- **管理ポイント**：素材の真直度、材料の識別（ミルシート）

### OP20 旋削（軸端・センタ穴）（切削）

軸端の段・ねじ部を削り、両端に研削の基準となるセンタ穴をあける。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)
- **検査**：—
- **管理ポイント**：センタ穴の品質、軸端の同軸度

### OP30 ねじ溝の荒加工（切削）

ねじ溝の形を荒く削る。旋削のほか、工具を回しながら軸の周りを回るワーリング加工を使う。転造ボールねじの場合は、ここで転造盤で溝をつくって仕上げとする。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[転造盤](https://ygms3208.github.io/equipment/form-rolling-machine/)
- **検査**：—
- **管理ポイント**：研削取り代の均一さ、溝の形

### OP40 高周波焼入れ・焼戻し（熱処理）

ねじ溝の表面だけを高周波で加熱して焼入れし、鋼球が転がる面を硬くする（HRC58以上が目安）。軸の芯は粘り強いまま残す。

- **設備**：[高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)、[焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)
- **検査**：[硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)
- **管理ポイント**：硬化層深さ、焼入れによる曲がり

### OP50 曲がり矯正（切削）

焼入れで生じた曲がりを測り、押して矯正する。研削の取り代を均一にするため、許される曲がりは小さい。

- **設備**：[矯正機](https://ygms3208.github.io/equipment/straightening-machine/)
- **検査**：[シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)
- **管理ポイント**：全長の振れ、矯正による割れ

### OP60 外径・軸端研削（研削）

軸受がはまる軸端と外径を、センタ穴を基準に研削する。ここがねじ溝研削とテーブルへの組付けの基準になる。

- **設備**：[円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)
- **検査**：[インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)
- **管理ポイント**：軸受部の真円度・同軸度

### OP70 ねじ溝研削（研削）

ねじ研削盤で、軸1回転につき正確に1リード分砥石を送り、溝を仕上げる。研削熱で軸が伸びるとリードが狂うため、クーラントの温度を厳しく管理し、リードの補正をかけながら削る。

- **設備**：[ねじ研削盤](https://ygms3208.github.io/equipment/thread-grinder/)
- **検査**：[リード測定機](https://ygms3208.github.io/equipment/lead-measuring-machine/)
- **管理ポイント**：リード誤差（累積・変動）、溝の形（ゴシックアーチ）、研削焼け

### OP80 ナットの加工と熱処理（切削）

ナットは旋削で形をつくり、鋼球を循環させる穴や溝を加工し、浸炭焼入れの後に内側のねじ溝を研削する。

- **設備**：[NC旋盤](https://ygms3208.github.io/equipment/cnc-lathe/)、[浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)、[ねじ研削盤](https://ygms3208.github.io/equipment/thread-grinder/)
- **検査**：—
- **管理ポイント**：ねじ溝の形とリード、循環部品の取付け精度

### OP90 組立・予圧調整（組立）

鋼球を等級で選別してナットに入れ、ねじ軸と組み合わせる。鋼球の大きさを選んで予圧をかけ、回すトルクを確かめながら調整する。

- **設備**：—
- **検査**：[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：鋼球の径のそろい、予圧トルク

### OP100 リード精度・トルク検査（検査）

ねじ軸を回しながらナットの移動量をレーザで測り、リードの誤差を全長で記録する。回したときのトルクの変動も測り、検査成績書を付けて出荷する。

- **設備**：—
- **検査**：[リード測定機](https://ygms3208.github.io/equipment/lead-measuring-machine/)、[機能試験装置](https://ygms3208.github.io/equipment/functional-tester/)
- **管理ポイント**：精度等級（C0〜C5など）、トルク変動

## この部品で使う設備

加工・生産設備

- [ビレットシャー・切断機](https://ygms3208.github.io/equipment/billet-cutting-machine/)

- [矯正機 ×2](https://ygms3208.github.io/equipment/straightening-machine/)

- [NC旋盤 ×3](https://ygms3208.github.io/equipment/cnc-lathe/)

- [転造盤](https://ygms3208.github.io/equipment/form-rolling-machine/)

- [高周波焼入れ装置](https://ygms3208.github.io/equipment/induction-hardening-machine/)

- [焼戻し炉](https://ygms3208.github.io/equipment/tempering-furnace/)

- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)

- [ねじ研削盤 ×2](https://ygms3208.github.io/equipment/thread-grinder/)

- [浸炭焼入れ炉](https://ygms3208.github.io/equipment/carburizing-furnace/)

検査・測定・試験機

- [硬さ試験機](https://ygms3208.github.io/equipment/hardness-tester/)

- [シャフト形状測定機](https://ygms3208.github.io/equipment/shaft-measuring-machine/)

- [インプロセス計測装置](https://ygms3208.github.io/equipment/in-process-gauge/)

- [リード測定機 ×2](https://ygms3208.github.io/equipment/lead-measuring-machine/)

- [機能試験装置 ×2](https://ygms3208.github.io/equipment/functional-tester/)

## 精密ボールねじ（研削ボールねじ）の加工法と工作機械を詳しく

[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[研削加工とは](https://ygms3208.github.io/methods/grinding/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[円筒研削盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cylindrical-grinder/)[NC旋盤の構造と仕組み](https://ygms3208.github.io/machine-tools/cnc-lathe/)

## ボールの循環を3Dで見る

ナットを透かしています。ねじ溝を転がったボールが、端まで来るとリターン経路を通って戻る様子を確かめられます。

---
出典：製造工程図鑑「精密ボールねじの製造工程」https://ygms3208.github.io/parts/precision-ball-screw/（更新 2026-11-25、CC BY-NC 4.0）
