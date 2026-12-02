---
title: "軸系の据付け・アライメントの製造工程｜切削など8工程と設備を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/shafting-installation-alignment/
description: "軸系の据付け・アライメントは切削の流れでつくられる。全8工程の内容と、使う工作機械・検査機、船体の温度による変形などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[舶用推進系](https://ygms3208.github.io/systems/marine-propulsion/)

# 軸系の据付け・アライメントの製造工程

軸系の据付け・アライメント

船尾管・プロペラ軸・プロペラ・中間軸・中間軸受（造船所での据付け）

（図：軸系の据付け・アライメントのイメージ（模式図））

- 工程：8
- 加工・生産設備：4
- 検査・測定：4
- 業界 舶用エンジン

造船所のドックや船台で、船尾の穴を中ぐりして船尾管と軸受を据え、プロペラ軸・プロペラ・中間軸を組んで機関とつなぐ工程。各軸受にかかる荷重が計算どおりになるよう、軸受の高さを調整する。

## 8の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 軸系の据付け・アライメントの工程と設備

### OP10 軸心線の設定（検査）

船尾まわりの主な溶接が終わった後、機関側から船尾まで、光学機器やレーザで軸心線を設定する。日射による船体の変形を避けて夜間や早朝に測ることが多い。

- **設備**：—
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：船体の温度による変形、計測の時刻、軸心線と機関台の位置関係

### OP20 船尾骨材の現地中ぐり（切削）

船尾骨材（スタンフレーム）の穴を、両端に軸受台を据えた可搬式の中ぐり機で、軸心線に合わせて中ぐりする。

- **設備**：[可搬式中ぐり機（現地加工）](https://ygms3208.github.io/equipment/portable-line-boring-machine/)
- **検査**：—
- **管理ポイント**：穴の同軸度と径、加工中の変形、軸心線との一致

### OP30 船尾管・軸受の据付け（組立）

船尾管や軸受を挿入して位置を合わせ、すき間に樹脂を流し込んで固定する（方法は船による）。

- **設備**：[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)
- **検査**：[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)
- **管理ポイント**：芯の位置、樹脂の充填と硬化、シールの取付け

### OP40 プロペラ軸の挿入（組立）

プロペラ軸を船尾側（または船内側）から船尾管に通し、シールを組む。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)
- **検査**：—
- **管理ポイント**：軸受・シールの損傷防止、軸の向き、すき間

### OP50 プロペラの嵌合（油圧押込み）（組立）

テーパ部に高圧の油を入れてボス穴をわずかに広げながら、油圧ナットでプロペラを決められた距離だけ押し込む（キーを使わない方式）。

- **設備**：[圧入機](https://ygms3208.github.io/equipment/press-fit-machine/)
- **検査**：—
- **管理ポイント**：押込み量（温度による補正）、押込み荷重、接触面の当たり

### OP60 中間軸・中間軸受の据付け（組立）

中間軸と中間軸受を据え、継手フランジの面の開き（ギャップ）と心ずれ（サグ）を測りながら位置を合わせ、はめあいボルトで結合する。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)、[油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)
- **検査**：[軸芯出し装置](https://ygms3208.github.io/equipment/shaft-alignment-system/)
- **管理ポイント**：軸受の高さ、ギャップ・サグ、継手ボルトの締付け力

### OP70 軸系アライメント（ジャッキアップ試験）（検査）

軸受の近くを油圧ジャッキで持ち上げて荷重と変位の関係を測り、各軸受の実際の荷重が計算の範囲に入っていることを確かめる。

- **設備**：—
- **検査**：[荷重試験機](https://ygms3208.github.io/equipment/load-testing-machine/)
- **管理ポイント**：軸受荷重と計算値の差、主機・減速機との芯、喫水と温度の条件

### OP80 海上試運転での確認（検査）

船を走らせて軸受温度、ねじり振動、船尾の振動を計測し、問題がないことを確かめる。

- **設備**：—
- **検査**：[異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)
- **管理ポイント**：ねじり振動（避けるべき回転数域）、軸受温度、船尾振動

## この部品で使う設備

加工・生産設備

- [圧入機 ×2](https://ygms3208.github.io/equipment/press-fit-machine/)

- [天井クレーン（大型） ×2](https://ygms3208.github.io/equipment/overhead-crane/)

- [油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)

- [可搬式中ぐり機（現地加工）](https://ygms3208.github.io/equipment/portable-line-boring-machine/)

検査・測定・試験機

- [レーザトラッカ ×2](https://ygms3208.github.io/equipment/laser-tracker/)

- [荷重試験機](https://ygms3208.github.io/equipment/load-testing-machine/)

- [異音・振動診断装置](https://ygms3208.github.io/equipment/noise-vibration-analyzer/)

- [軸芯出し装置](https://ygms3208.github.io/equipment/shaft-alignment-system/)

## 軸系の据付け・アライメントの加工法と工作機械を詳しく

[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[切削加工とは](https://ygms3208.github.io/methods/machining/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)

---
出典：製造工程図鑑「軸系の据付け・アライメントの製造工程」https://ygms3208.github.io/parts/shafting-installation-alignment/（更新 2026-10-19、CC BY-NC 4.0）
