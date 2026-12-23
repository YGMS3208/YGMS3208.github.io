---
title: "舶用エンジンの製造工程｜主機・中速機関・プロペラ34部品｜製造工程図鑑"
url: https://ygms3208.github.io/marine/
description: "船を動かす主機、船内の電気をつくる補機、過給機、減速機・プロペラ・軸系をつくる産業。設計元と機関メーカーが分業し、1隻ごとの受注生産で大型の工作機械と船級検査が欠かせない。収録系統：舶用2ストローク低速主機、舶用4ストローク中速機関…"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-10-07
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 舶用エンジンの製造工程

舶用エンジン

船を動かす主機、船内の電気をつくる補機、過給機、減速機・プロペラ・軸系をつくる産業。設計元と機関メーカーが分業し、1隻ごとの受注生産で大型の工作機械と船級検査が欠かせない。

- 系統：4
- 部品：34
- 工程：320
- 設備・検査機の種類：117

## 舶用エンジンの系統

- [13 舶用2ストローク低速主機 台板・組立式クランク軸・ライナ・排気弁を1台ずつつくる大型機関 10 PARTS 98 OPS](https://ygms3208.github.io/systems/marine-two-stroke-engine/)

- [14 舶用4ストローク中速機関 大物鋳物と一体鍛造クランク軸の受注生産 9 PARTS 91 OPS](https://ygms3208.github.io/systems/marine-medium-speed-engine/)

- [15 大型過給機・燃料噴射・排ガス処理 高速ロータ、μm級の噴射部品、大きな板金の反応器 8 PARTS 69 OPS](https://ygms3208.github.io/systems/large-engine-turbo-injection-aftertreatment/)

- [16 舶用推進系 減速機・プロペラ・軸系・船尾管 7 PARTS 62 OPS](https://ygms3208.github.io/systems/marine-propulsion/)

## 業界の構造

舶用エンジンは、造船所が船主から受注した船の仕様に合わせて発注される受注生産品である。主な需要は、ばら積み船・タンカー・コンテナ船・LNG運搬船・自動車運搬船などの商船で、造船の受注量が機関の生産量をほぼ決める。

- 2ストローク低速主機: 世界でも少数の設計元（ライセンサー）が設計し、日本・韓国・中国などの機関メーカーがライセンスを受けて製造する形が一般的。機関メーカーは設計元の図面と仕様に従い、船級協会の承認を受けながら加工・組立・試験を行う。
- 4ストローク中速機関: 機関メーカーが自社で設計・製造することが多い。船内の発電用（補機）のほか、フェリーや作業船の主機に使われ、陸上の発電所や自家発電と共通の機種もある。データセンターの非常用発電には、より小型で回転の速い高速機関が使われることが多い。
- 大物部品の分業: 組立式クランク軸、シリンダライナ、プロペラ、大型の鋳鍛造品は、専門の鍛造所・鋳造所・部品メーカーがつくることも多い。
- 燃料の転換: 排ガス規制や温室効果ガス削減の流れを受け、LNG・メタノールなどを使う二元燃料機関や、排ガス処理装置の比重が高まっている。アンモニアや水素を使う機関は開発・実用化の段階にある。

## 製品の種類と大きさ

- 舶用2ストローク低速主機: ボア30〜95cm級、毎分60〜200回転前後でプロペラ軸に直結。大きいものは高さ15m・重さ2,000t級。
- 舶用4ストローク中速機関: ボア20〜60cm前後、毎分数百〜1,000回転前後。発電機を回すか、減速機を介してプロペラを回す。
- 過給機: 排気でタービンを回し、燃焼用の空気を押し込む。大型機関には1〜数基が付く。
- 推進系: 減速機、プロペラ（固定ピッチ・可変ピッチ）、[プロペラ軸・中間軸](https://ygms3208.github.io/parts/propeller-shaft-intermediate-shaft/)、[船尾管軸受・シール](https://ygms3208.github.io/parts/stern-tube-bearing-seal/)。大型船のプロペラは直径10m級・重さ100t超。

## つくり方の特徴（自動車の量産との違い）

- 少量・大型: 同じ機種でも気筒数や仕様が船ごとに違い、部品は1個ずつ、または数個単位でつくる。専用ラインではなく、汎用の大型機を工程ごとに使い分ける。
- 工作物を動かさない: 数十〜数百tの部品はテーブルに載せて回せないため、床上形横中ぐりや門形機のように機械の側が動いて削る。1部品の加工に数日〜数週間かかることもある。
- 溶接構造物が多い: 台板・架構・減速機ケースは厚板を溶接し、応力除去焼鈍の後に機械加工することが多い。
- 測定機を持ち込む: 大物は測定室に運べないため、[レーザトラッカ](https://ygms3208.github.io/equipment/laser-tracker/)や可搬式の測定器を工作物の側に持ち込んで測る。
- 全数の工場試験: 機関は原則として1台ずつ工場で陸上運転し、船主と船級協会の立会で性能を確認してから出荷する。

## 必要とされる工作機械・設備

- [横中ぐりフライス盤](https://ygms3208.github.io/equipment/horizontal-boring-mill/)（床上形・テーブル形）、[門形マシニングセンタ](https://ygms3208.github.io/equipment/double-column-machining-center/): 台板、架構、シリンダフレーム、減速機ケース。
- [大型旋盤（重切削）](https://ygms3208.github.io/equipment/heavy-duty-lathe/)、[立形旋盤](https://ygms3208.github.io/equipment/vertical-turning-lathe/): クランク軸、[ピストン](https://ygms3208.github.io/parts/piston/)棒、プロペラ軸、ライナ、シリンダカバー、プロペラのボス。
- [円筒研削盤](https://ygms3208.github.io/equipment/cylindrical-grinder/)・[超仕上げ盤](https://ygms3208.github.io/equipment/superfinishing-machine/): クロスヘッドピン、ピストン棒、排気弁の弁棒。
- [ガンドリル・深穴加工機](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)（BTA方式）: ライナやシリンダカバーの冷却穴、ピストン棒や可変ピッチ用プロペラ軸の中心穴。
- [5軸マシニングセンタ](https://ygms3208.github.io/equipment/5-axis-machining-center/): プロペラの翼面、シリンダカバーの斜め穴。
- 大型の[ホブ盤](https://ygms3208.github.io/equipment/gear-hobbing-machine/)・[歯車研削盤](https://ygms3208.github.io/equipment/gear-grinding-machine/)・[歯車測定機](https://ygms3208.github.io/equipment/gear-measuring-machine/): 舶用減速機の歯車。
- 素材と熱処理: [自由鍛造プレス（大型）](https://ygms3208.github.io/equipment/open-die-forging-press/)、[自硬性砂型造型設備（大型鋳物）](https://ygms3208.github.io/equipment/no-bake-sand-molding/)、[遠心鋳造機](https://ygms3208.github.io/equipment/centrifugal-casting-machine/)、大型の台車炉、ピット形の浸炭炉。
- 溶接・切断: [サブマージアーク溶接機](https://ygms3208.github.io/equipment/submerged-arc-welding/)、[プラズマ・ガス切断機](https://ygms3208.github.io/equipment/plasma-gas-cutting-machine/)。
- 組立・計測: [天井クレーン（大型）](https://ygms3208.github.io/equipment/overhead-crane/)、[油圧ボルトテンショナ](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)、レーザトラッカ、大型の[三次元測定機](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)。

## 品質保証と試験

- 船級協会: 船の安全を確かめる第三者機関。機関の設計承認、材料試験、製造中の検査、工場試験に立ち会い、合格した部品と機関に証明を出す。規則は各船級協会の規則と、国際船級協会連合（IACS）の統一規則にもとづく。
- 材料と部品の試験: 鍛鋼品の超音波探傷・磁粉探傷、鋳物や冷却部の水圧試験、溶接部の非破壊検査、プロペラのISO 484による寸法検査などを行い、記録を残す。
- 工場試験（陸上運転）: 主機は水動力計、発電用は発電機と負荷装置で負荷をかけて運転し、出力・燃料消費率・各部の温度と圧力・振動を計測する。NOxの排出は国際海事機関（IMO）の規制にもとづいて確認する。
- トレーサビリティ: 主要部品は材料証明書と船級協会の刻印で管理し、どの鋼塊からどの部品をつくったかをたどれるようにする。

## 用語

- 主機・補機: 船を進める機関が主機、発電機などを回す機関が補機。
- ボア・ストローク: シリンダ内径とピストンの行程。低速主機はストロークがボアの3〜5倍前後の、行程の長い機関が多い。
- クロスヘッド形: ピストン棒とクロスヘッドを介して連接棒につなぐ形式。横向きの力をガイドで受ける。
- 掃気: 2ストローク機関で、燃焼ガスを押し出して新しい空気に入れ替えること。低速主機はライナ下部のポートから空気が入り、上部の排気弁から出る（ユニフロー掃気）。
- 組立式クランク軸（セミビルト）: ピンとウェブが一体のスローに、主軸を焼ばめで組んだクランク軸。
- デフレクション: クランク軸のウェブの開き量。据付けや軸受の状態を確かめる指標。
- 陸上運転（ショップテスト）: 工場での試運転。
- 固定ピッチ・可変ピッチ: 翼の角度が固定のプロペラと、油圧で変えられるプロペラ。

## 参考

- 国立科学博物館 産業技術史資料情報センター「技術の系統化調査報告」（舶用ディーゼル機関に関する巻）
- 日本マリンエンジニアリング学会誌（機関・推進系の解説記事）
- 日本舶用機関整備協会「舶用機関整備士指導書」
- 国際船級協会連合（IACS）統一規則（機関・軸系関係）
- 各船級協会の鋼船規則（機関・プロペラ・軸系の章）
- IMO NOxテクニカルコード
- ISO 484（船用プロペラの製作公差）
- JIS F（船舶部門）の各規格

## 舶用エンジンでよく使う設備

この図鑑に収録した34部品の工程で、使われる回数が多い順に並べています。

加工・生産設備

- [横中ぐりフライス盤 29 工程](https://ygms3208.github.io/equipment/horizontal-boring-mill/)

- [天井クレーン（大型） 26 工程](https://ygms3208.github.io/equipment/overhead-crane/)

- [焼鈍・焼ならし炉 19 工程](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)

- [立形旋盤 18 工程](https://ygms3208.github.io/equipment/vertical-turning-lathe/)

- [油圧ボルトテンショナ 16 工程](https://ygms3208.github.io/equipment/hydraulic-bolt-tensioner/)

- [NC旋盤 15 工程](https://ygms3208.github.io/equipment/cnc-lathe/)

- [横形マシニングセンタ 13 工程](https://ygms3208.github.io/equipment/horizontal-machining-center/)

- [大型旋盤（重切削） 13 工程](https://ygms3208.github.io/equipment/heavy-duty-lathe/)

- [ガンドリル・深穴加工機 12 工程](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)

- [専用組立機 12 工程](https://ygms3208.github.io/equipment/dedicated-assembly-machine/)

検査・測定・試験機

- [超音波探傷装置 21 工程](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)

- [レーザトラッカ 20 工程](https://ygms3208.github.io/equipment/laser-tracker/)

- [三次元測定機 16 工程](https://ygms3208.github.io/equipment/coordinate-measuring-machine/)

- [磁粉探傷装置 14 工程](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

- [硬さ試験機 14 工程](https://ygms3208.github.io/equipment/hardness-tester/)

- [浸透探傷設備 10 工程](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

- [リークテスタ 10 工程](https://ygms3208.github.io/equipment/leak-tester/)

- [材料試験機（引張・衝撃） 8 工程](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)

- [表面粗さ・輪郭形状測定機 7 工程](https://ygms3208.github.io/equipment/surface-profilometer/)

- [溶湯品質検査 7 工程](https://ygms3208.github.io/equipment/melt-quality-testing/)

## ほかの業界

- [自動車 量産部品を、毎分の速さでつくる。 12 SYSTEMS 81 PARTS 548 OPS](https://ygms3208.github.io/automotive/)

- [データセンター向け非常用発電 停電の数秒後に、電気を届ける。 4 SYSTEMS 32 PARTS 306 OPS](https://ygms3208.github.io/datacenter-power/)

---
出典：製造工程図鑑「舶用エンジンの製造工程」https://ygms3208.github.io/marine/（更新 2026-10-19、CC BY-NC 4.0）
