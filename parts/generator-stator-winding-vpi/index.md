---
title: "同期発電機 固定子巻線・真空加圧含浸の製造工程｜巻線から熱処理まで10工程を図解｜製造工程図鑑"
url: https://ygms3208.github.io/parts/generator-stator-winding-vpi/
description: "同期発電機固定子巻線・真空加圧含浸は巻線→接合→表面処理→熱処理の流れでつくられる。全10工程の内容と、使う工作機械・検査機、端部の折り返し（カフ）などの管理のポイントを図解で解説。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
[同期発電機](https://ygms3208.github.io/systems/synchronous-generator/)

# 同期発電機 固定子巻線・真空加圧含浸の製造工程

同期発電機 固定子巻線・真空加圧含浸

固定子鉄心・丸線（エナメル線）または形巻コイル・絶縁紙・ウェッジ（ガラスエポキシ）・含浸樹脂（エポキシ・ポリエステル）

（図：同期発電機 固定子巻線・真空加圧含浸のイメージ（模式図））

- 工程：10
- 加工・生産設備：6
- 検査・測定：1
- 業界 データセンター向け非常用発電

鉄心のスロットにコイルを納めて結線し、全体を樹脂の真空加圧含浸（VPI）で固めた固定子。低圧機（1kV以下）は丸線のランダム巻が多く（大容量では平角線の形巻もある）、高圧機は形巻コイルを使う。耐熱クラスF・H（155℃・180℃）が多く、絶縁の出来が寿命を決める。

## 10の工程で、できあがる。

各工程の加工原理と主な設備の模式図です。選ぶと工程図と設備を開きます。

## 同期発電機 固定子巻線・真空加圧含浸の工程と設備

### OP10 スロット絶縁の挿入（巻線）

スロットに絶縁紙（アラミド紙とポリエステルフィルムの積層品など）を折り曲げて差し込む。高圧機は形巻コイル自体の対地絶縁が主体になる。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：端部の折り返し（カフ）、破れ、はみ出し長さ

### OP20 低圧コイルの巻線（巻線）

丸線を数本〜十数本まとめて並列にし、巻型に決まったターン数巻いて相ごとのコイル群をつくる。

- **設備**：[巻線機](https://ygms3208.github.io/equipment/coil-winding-machine/)
- **検査**：—
- **管理ポイント**：ターン数、張力、被膜の傷、素線の交差

### OP30 コイル挿入・ウェッジ（巻線）

低圧のコイルは手作業またはインサータでスロットに落とし込み、高圧の形巻コイルは1本ずつ押し込む。上下2層の間にスペーサを入れ、スロットの口をウェッジで閉じる。

- **設備**：[巻線機](https://ygms3208.github.io/equipment/coil-winding-machine/)、[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：被膜・対地絶縁の損傷、ウェッジの締まり、コイルの浮き

### OP40 結線・ろう付け（接合）

コイルどうしを相ごとにつなぎ、口出し線を付ける。接続部はろう付けや圧着で接合し、絶縁スリーブやテープで覆う。

- **設備**：[誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)
- **検査**：—
- **管理ポイント**：接続抵抗、ろうの回り、絶縁の重なり、相の取り違え

### OP50 コイルエンドの固定（巻線）

コイルエンドを整形し、ガラス繊維のコードや樹脂を含ませたテープで縛る。高圧機ではサポートリングに固定する。短絡事故のときの大きな電磁力でも動かないようにする。

- **設備**：[専用組立機](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)
- **検査**：—
- **管理ポイント**：回転子・フレームとのすき間、縛りの間隔・強さ

### OP60 含浸前の電気試験（検査）

巻線抵抗、絶縁抵抗、耐電圧、サージ比較試験で、結線違いやターン間の短絡を見つける。含浸後は手直しが難しいため、ここで確実に除く。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：相ごとの抵抗のばらつき、絶縁抵抗、サージ波形の差

### OP70 予熱・真空加圧含浸（VPI）（表面処理）

固定子を予熱して湿気を飛ばし、含浸タンクの中で真空に引いてから樹脂を注入し、さらに数気圧で加圧して絶縁の奥まで樹脂を押し込む。

- **設備**：[含浸装置](https://ygms3208.github.io/equipment/vacuum-impregnation-system/)
- **検査**：—
- **管理ポイント**：真空度・保持時間、加圧力・時間、樹脂の粘度・温度（劣化管理）、予熱温度

### OP80 回転硬化（熱処理）

樹脂が垂れないよう固定子を回しながら、炉で150℃前後に加熱して樹脂を硬化させる。

- **設備**：[熱硬化炉](https://ygms3208.github.io/equipment/post-curing-oven/)
- **検査**：—
- **管理ポイント**：硬化温度・時間、回転の有無（樹脂のたれ）、硬化度

### OP90 含浸後の電気試験（検査）

絶縁抵抗と成極指数、耐電圧を測り、高圧機では誘電正接（tanδ）と部分放電も測って絶縁の出来を確かめる。

- **設備**：—
- **検査**：[絶縁・耐圧試験器](https://ygms3208.github.io/equipment/insulation-hipot-tester/)
- **管理ポイント**：絶縁抵抗・成極指数、tanδの電圧による変化、部分放電の大きさ

### OP100 フレームへの挿入（組立）

巻線済みの鉄心をフレームに納め、フレームを加熱して膨らませ冷えて縮む力で固定する焼ばめや、キー止め・溶接で固定する。鉄心をフレームの中で直接積む方式では、この工程はなくフレームごと含浸する。

- **設備**：[天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)、[誘導加熱装置](https://ygms3208.github.io/equipment/induction-heater/)
- **検査**：—
- **管理ポイント**：締め代、挿入時の巻線の傷、軸方向の位置

## この部品で使う設備

加工・生産設備

- [専用組立機 ×3](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

- [誘導加熱装置 ×2](https://ygms3208.github.io/equipment/induction-heater/)

- [巻線機 ×2](https://ygms3208.github.io/equipment/coil-winding-machine/)

- [熱硬化炉](https://ygms3208.github.io/equipment/post-curing-oven/)

- [含浸装置](https://ygms3208.github.io/equipment/vacuum-impregnation-system/)

- [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)

検査・測定・試験機

- [絶縁・耐圧試験器 ×2](https://ygms3208.github.io/equipment/insulation-hipot-tester/)

## 同期発電機 固定子巻線・真空加圧含浸の加工法と工作機械を詳しく

[モータの巻線（ヘアピン巻線）とは](https://ygms3208.github.io/methods/coil-winding/)[溶接・接合とは](https://ygms3208.github.io/methods/joining/)[自動車部品の検査とは](https://ygms3208.github.io/methods/inspection/)[表面処理とは](https://ygms3208.github.io/methods/surface-treatment/)[熱処理とは](https://ygms3208.github.io/methods/heat-treatment/)[組立（締結・圧入・かしめ）とは](https://ygms3208.github.io/methods/assembly/)

---
出典：製造工程図鑑「同期発電機 固定子巻線・真空加圧含浸の製造工程」https://ygms3208.github.io/parts/generator-stator-winding-vpi/（更新 2026-10-19、CC BY-NC 4.0）
