---
title: "工作機械のデータ活用とは｜稼働監視・MTConnect・OPC UA・予知保全とAI、IoTの進め方｜工作機械図鑑"
url: https://ygms3208.github.io/machine-tools/guide/machine-data/
description: "工作機械のIoT・データ活用の進め方。集めるデータ（稼働状態・アラーム・負荷・温度・振動・加工の記録）、稼働監視とOEE、MTConnect と OPC UA（工作機械向け共通仕様）、予知保全とAIへのつなげ方、セキュリティ、つなぐときの確認項目。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-12-03
updated: 2026-12-04
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 工作機械のデータ活用：稼働監視・MTConnect・OPC UA・予知保全と AI

工作機械のデータ活用は、まず稼働状態（運転・停止・アラーム）を集めて止まっている理由を見える化し、次に負荷・温度・振動で故障と品質の予兆をつかむ、という順に進む。メーカーの違う機械をつなぐには、MTConnect や OPC UA（工作機械向けの共通仕様）などの共通の決まりを使う。

**答え：**最初の一歩は、**機械の「運転・停止・アラーム」の時間を自動で集めて、止まっている理由の上位を潰す**こと。数台からでも効果が出る。予知保全や AI は、その上に、負荷・温度・振動と、加工の結果（寸法・不良）をつないでから進める。

## 集めるデータ

| データ | わかること | 使い方 |
|---|---|---|
| 運転・停止・アラームの状態と時間 | 稼働率・止まっている理由 | 稼働の見える化、OEE（[設備計画とOEE](https://ygms3208.github.io/machine-tools/guide/line-planning/)） |
| 主軸・送りの負荷 | 工具の摩耗・折損、過負荷 | 工具寿命の管理、異常の検出 |
| 温度 | 熱変位、冷却の異常 | 補正、暖機の管理 |
| 振動 | 軸受・主軸・ポンプの傷み | 予知保全 |
| プログラム・工具・条件 | どの条件で何を削ったか | トレーサビリティ、条件の比較 |
| 測定の結果 | 寸法の傾向、不良 | 補正、品質の予兆（SPC） |

## 機械をつなぐ共通の決まり

| 名前 | 内容 | 使いどころ |
|---|---|---|
| MTConnect | 工作機械の状態を共通の形式で読み出すための規格（米国発） | メーカーの違う機械の稼働監視 |
| OPC UA（工作機械向けの共通仕様） | 産業機器の通信の規格に、工作機械の情報の決まりを加えたもの（欧州を中心に普及。umati の取り組み） | 工場のシステムとの接続、セキュリティを含めた通信 |
| NC メーカーの通信ライブラリ・接点信号 | NC 装置から直接読む方法、古い機械は積層表示灯の信号から | 古い機械を含めた見える化 |

**規格**規格の内容と対応している機種は、工作機械メーカーと NC 装置メーカーの最新の情報で確かめる。

## 進め方

1. **見える化**：稼働状態を集め、止まっている理由（段取り・材料待ち・アラーム・チョコ停）を分類する。
2. **対策**：止まる理由の上位から潰す。段取りは[段取り替えの短縮](https://ygms3208.github.io/machine-tools/guide/setup-reduction/)、チョコ停は原因を記録。
3. **予兆**：負荷・温度・振動と、故障・不良の記録をつなぎ、しきい値で知らせる。
4. **AI**：データと結果がそろってから、予測と最適化に進む（[フィジカルAIの動き](https://ygms3208.github.io/machine-tools/guide/physical-ai-trends/)）。

## セキュリティとデータの持ち主

- 工場のネットワークと事務所・インターネットを分ける。機械のソフトの更新の方法を決める。
- 集めたデータがどこに保存され、誰が使えるか（機械メーカーのクラウドに送られるか）を契約で確かめる。
- 古い OS の機器をそのままつながない。

## データ活用のよくある質問

**Q. 古い工作機械でもデータを取れる？**

積層表示灯の信号や、電流センサで運転・停止を取るだけでも、稼働の見える化はできる。NC 装置から読めるかは、機種と NC のバージョンで確かめる。

**Q. 予知保全は何から始める？**

止まると困る機械の、主軸と油圧・クーラントのポンプから。振動・温度・負荷をしきい値で監視し、故障の記録とつなぐ。保全の考え方は[工作機械の保全](https://ygms3208.github.io/machine-tools/guide/maintenance-basics/)へ。

## ほかのガイド

- [産業用ロボットの種類と選び方：垂直多関節・スカラ・パラレル・直交・協働・AMR INDUSTRIAL ROBOTS](https://ygms3208.github.io/machine-tools/guide/industrial-robots/)

- [工作機械の自動化の進め方：段階・無人運転の条件・費用と回収・SIer との進め方 AUTOMATING MACHINE TOOLS](https://ygms3208.github.io/machine-tools/guide/automation-planning/)

- [ロボットの安全：80Wの規定と協働ロボット、柵とセンサ、ISO 10218 と特別教育 ROBOT SAFETY](https://ygms3208.github.io/machine-tools/guide/robot-safety/)

- [フィジカルAIの動き：ロボット基盤モデル・デジタルツイン・生成AIと工作機械、導入の始め方 PHYSICAL AI TRENDS](https://ygms3208.github.io/machine-tools/guide/physical-ai-trends/)

- [FA部品の基礎：センサ・アクチュエータ・空圧・伝動・軸受・制御・安全 FA COMPONENTS](https://ygms3208.github.io/machine-tools/guide/fa-components/)

- [工作機械の学び方：はじめての10ステップ START HERE](https://ygms3208.github.io/machine-tools/guide/learning-path/)

- [ガイドとハンドブックをすべて見る ALL GUIDES](https://ygms3208.github.io/machine-tools/guide/)

---
出典：製造工程図鑑「工作機械のデータ活用：稼働監視・MTConnect・OPC UA・予知保全と AI」https://ygms3208.github.io/machine-tools/guide/machine-data/（更新 2026-12-04、CC BY-NC 4.0）
