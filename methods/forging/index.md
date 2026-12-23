---
title: "鍛造とは｜種類・工程と部品の例を図解｜製造工程図鑑"
url: https://ygms3208.github.io/methods/forging/
description: "鍛造とは、金属の塊や棒に大きな力を加えてたたいたり押しつぶしたりし、割らずに変形させて形をつくる加工法である。内部の組織が緻密になり強さと粘り強さが増すため、クランクシャフトやギヤなど大きな力を受ける部品の素材に使われる。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 鍛造

鍛造とは、金属の塊や棒に大きな力を加えてたたいたり押しつぶしたりし、割らずに変形させて形をつくる加工法である。内部の組織が緻密になり強さと粘り強さが増すため、クランクシャフトやギヤなど大きな力を受ける部品の素材に使われる。

- 工程：61
- 部品：42
- 設備：33

## 仕組み

金属には、力を加えると元に戻らない変形（塑性変形）をする性質がある。鍛造はこれを利用し、プレスやハンマで素材を金型に押し込んで形をつくる。削って形をつくる切削と違い、材料をほとんど捨てずに済む。

鍛造すると素材内部の小さな空隙がつぶれ、結晶粒が細かくなる。さらに、鋼材の繊維状の組織（鍛流線、ファイバーフロー）が製品の外形に沿ってつながるため、棒材から削り出した場合より疲労強度が高くなりやすい。

加工温度で3つに分かれる。熱間鍛造は、鋼では目安として1,100〜1,250℃程度に加熱し、変形しにくさ（変形抵抗）を下げて大きく変形させる。冷間鍛造は常温で行い、寸法精度と表面がよい反面、大きな加工力が要る。温間鍛造はその中間の温度で行う。この図鑑では、転造・引抜き・曲げ・ばねのコイリングなどの塑性加工も鍛造に含める。

## 主な種類と違い

| 種類 | 原理・型 | 向いている部品 | 特徴 |
|---|---|---|---|
| 熱間型鍛造 | 加熱した素材を上下の金型で数工程に分けて打ち、余肉はバリとして抜く | [クランクシャフト](https://ygms3208.github.io/parts/crankshaft/)、[コネクティングロッド](https://ygms3208.github.io/parts/connecting-rod/)、[ハブベアリング（第3世代）](https://ygms3208.github.io/parts/hub-bearing/) | 大きく複雑な形に対応できる。表面に酸化被膜（スケール）ができ、削り代が必要 |
| 冷間鍛造・圧造 | 常温で押出し・据え込みを行う。パーツフォーマで多段に圧造する | [変速機シャフト](https://ygms3208.github.io/parts/transmission-shaft/)、[高強度ボルト](https://ygms3208.github.io/parts/high-strength-bolt/)、[タイロッド・ボールジョイント](https://ygms3208.github.io/parts/tie-rod-ball-joint/) | 寸法精度が高く、後の切削を減らせる。大きな加工力が必要 |
| 温間鍛造 | 熱間と冷間の中間の温度で成形する | [変速機ギヤ](https://ygms3208.github.io/parts/transmission-gear/)（小径品） | 熱間より精度がよく、冷間より成形荷重が小さい |
| リングローリング | 穴をあけた素材をロールで挟み、回転させながら径を広げる | [ディファレンシャルギヤ（ハイポイド）](https://ygms3208.github.io/parts/hypoid-gear/)と[動力分割機構（遊星歯車）](https://ygms3208.github.io/parts/power-split-device/)のリングギヤ、[転がり軸受（深溝玉軸受）](https://ygms3208.github.io/parts/ball-bearing/) | 継ぎ目のないリングを材料のむだ少なくつくれる |
| 転造 | 溝の付いたダイスで素材を転がし、ねじやスプラインを成形する | 高強度ボルト、変速機シャフト、[モータシャフト（中空）・レゾルバ](https://ygms3208.github.io/parts/motor-shaft-resolver/) | 切りくずが出ず、表面が加工硬化するため切削より強度が高い |
| 電気アプセット | 棒の端に電流を流して加熱し、軸方向に押して玉状に据え込む | [吸排気バルブ](https://ygms3208.github.io/parts/engine-valve/) | 細い軸の端に大きな頭部を少ない材料でつくれる |

## 自動車部品での使われ方

大きな繰り返し荷重を受ける鋼部品の多くは、鍛造素材から始まる。

- エンジン：クランクシャフトとコネクティングロッドは熱間鍛造でつくる。吸排気バルブは電気アプセットと型鍛造で傘部をつくる。[コモンレール・高圧燃料ポンプ（ディーゼル）](https://ygms3208.github.io/parts/diesel-common-rail/)のレールは、鍛造後に内部へ高い圧力をかける自緊処理で疲労強度を上げる。
- 駆動系：変速機ギヤ、[CVTプーリ](https://ygms3208.github.io/parts/cvt-pulley/)、ディファレンシャルギヤ（ハイポイド）の素材（ギヤブランク）を鍛造する。変速機シャフトは冷間押出しとスプライン転造、[ドライブシャフト（等速ジョイント）](https://ygms3208.github.io/parts/driveshaft-cv-joint/)の外輪は熱間鍛造と冷間しごきでつくる。
- シャシー：[アルミ鍛造アーム](https://ygms3208.github.io/parts/forged-aluminum-control-arm/)、ハブベアリング（第3世代）、タイロッド・ボールジョイント。[コイルスプリング](https://ygms3208.github.io/parts/coil-spring/)のコイリングや[スタビライザ](https://ygms3208.github.io/parts/stabilizer-bar/)の曲げも塑性加工である。
- 締結部品：高強度ボルトは冷間圧造で頭部をつくり、ねじを転造する。

クランクシャフトなどでは、鍛造後の冷却速度を制御して強度を出す非調質鋼を使い、焼入れ焼戻しを省くことも多い。

## 管理ポイントと典型的な不良

- 加熱温度：高すぎると結晶粒の粗大化や表面の脱炭、低すぎると型への充満不良や割れが起きる。誘導加熱では素材ごとに温度を測る。
- 欠肉：型の隅まで材料が満たない不良。素材の重量と前成形の形状で防ぐ。
- かぶさりきず：材料が折れ重なり、表面にしわ状のきずが残る不良。前成形と型の設計で防ぐ。
- 割れ：変形の限界を超えた場合や、素材表面のきずを起点に生じる。磁粉探傷で確認する。
- スケール・脱炭：熱間鍛造で表面にできる酸化被膜と、表層の炭素が抜ける現象。ショットブラストで除き、削り代で見込む。
- 金型の摩耗・割れ：高温と衝撃を繰り返し受けるため、型の寿命管理と潤滑が品質を左右する。

## EV・電動化で変わること

クランクシャフト、コネクティングロッド、吸排気バルブなどエンジン用の鍛造品は減る。一方で、[e-Axle減速機ギヤ](https://ygms3208.github.io/parts/e-axle-reduction-gear/)やモータシャフト（中空）・レゾルバなど電動駆動系の鍛造品が増える。高回転のモータには軽く回転の慣性が小さい中空シャフトが求められ、鋼管を冷間鍛造で絞るか、鍛造後に深穴をあけてつくる。

最終形状に近い形まで鍛造して後の切削を減らすニアネットシェイプ化や、アルミ鍛造アームによる足回りの軽量化も重視されている。

## 参考

- JIS B 0112 鍛造加工用語
- JIS B 0415 鋼の熱間型鍛造品公差（ハンマ及びプレス加工）
- JIS G 4053 機械構造用合金鋼鋼材

## 鍛造で使う設備

[熱間鍛造プレス22](https://ygms3208.github.io/equipment/hot-forging-press/)[自由鍛造プレス（大型）13](https://ygms3208.github.io/equipment/open-die-forging-press/)[誘導加熱装置6](https://ygms3208.github.io/equipment/induction-heater/)[冷間鍛造プレス4](https://ygms3208.github.io/equipment/cold-forging-press/)[転造盤3](https://ygms3208.github.io/equipment/form-rolling-machine/)[トリミングプレス3](https://ygms3208.github.io/equipment/trim-press/)[パーツフォーマ（冷間圧造機）3](https://ygms3208.github.io/equipment/cold-former/)[ビレットシャー・切断機3](https://ygms3208.github.io/equipment/billet-cutting-machine/)[リングローリングミル3](https://ygms3208.github.io/equipment/ring-rolling-mill/)[パイプベンダー3](https://ygms3208.github.io/equipment/tube-bender/)[天井クレーン（大型）3](https://ygms3208.github.io/equipment/overhead-crane/)[アプセッタ（電気アプセット）2](https://ygms3208.github.io/equipment/electric-upsetter/)[矯正機2](https://ygms3208.github.io/equipment/straightening-machine/)[焼鈍・焼ならし炉2](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)[超音波探傷装置2](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)[高圧自緊処理装置（オートフレッテージ）2](https://ygms3208.github.io/equipment/autofrettage-machine/)[NC旋盤1](https://ygms3208.github.io/equipment/cnc-lathe/)[ガンドリル・深穴加工機1](https://ygms3208.github.io/equipment/deep-hole-drilling-machine/)[ショットブラスト機1](https://ygms3208.github.io/equipment/shot-blasting-machine/)[リング圧延機（薄帯）1](https://ygms3208.github.io/equipment/thin-ring-rolling-mill/)[伸線機1](https://ygms3208.github.io/equipment/wire-drawing-machine/)[引抜き・造管機1](https://ygms3208.github.io/equipment/tube-drawing-machine/)[コイリングマシン1](https://ygms3208.github.io/equipment/spring-coiling-machine/)[セッチング装置1](https://ygms3208.github.io/equipment/spring-presetting-machine/)[フィン成形機1](https://ygms3208.github.io/equipment/fin-forming-machine/)[ロール成形機1](https://ygms3208.github.io/equipment/roll-forming-machine/)[高周波焼入れ装置1](https://ygms3208.github.io/equipment/induction-hardening-machine/)[焼戻し炉1](https://ygms3208.github.io/equipment/tempering-furnace/)[窒化・軟窒化炉1](https://ygms3208.github.io/equipment/nitriding-furnace/)[レーザ溶接機1](https://ygms3208.github.io/equipment/laser-welding-machine/)[自動計測機（エア・電気マイクロ）1](https://ygms3208.github.io/equipment/automatic-gauging-system/)[渦流探傷装置1](https://ygms3208.github.io/equipment/eddy-current-tester/)[磁粉探傷装置1](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)

## この図鑑での鍛造の工程

### エンジン10

[**クランクシャフト**OP10素材切断・加熱棒鋼を定寸に切断し、誘導加熱で1,200〜1,250℃に加熱する。ビレットシャー・切断機、誘導加熱装置](https://ygms3208.github.io/parts/crankshaft/#op10)[**クランクシャフト**OP20熱間鍛造前成形→荒打ち→仕上げ打ちでクランク形状をつくる。熱間鍛造プレス](https://ygms3208.github.io/parts/crankshaft/#op20)[**クランクシャフト**OP30バリ抜き・ひねり・コイニング余分なバリを抜き、必要に応じてひねりで位相を付け、寸法を整える。トリミングプレス](https://ygms3208.github.io/parts/crankshaft/#op30)[**クランクシャフト**OP110曲がり矯正焼入れで生じた曲がりをプレスで矯正する。矯正機](https://ygms3208.github.io/parts/crankshaft/#op110)[**カムシャフト**OP20カムロブ製造カムを鍛造または焼結でつくり、軸穴を加工して焼き入れる。パーツフォーマ（冷間圧造機）、高周波焼入れ装置](https://ygms3208.github.io/parts/camshaft/#op20)[**コネクティングロッド**OP10熱間鍛造棒鋼を加熱し、ロッド形状に鍛造する。誘導加熱装置、熱間鍛造プレス](https://ygms3208.github.io/parts/connecting-rod/#op10)[**コネクティングロッド**OP20バリ抜き・ショット・探傷バリを抜き、ショットで表面を整え、割れを確認する。トリミングプレス、ショットブラスト機](https://ygms3208.github.io/parts/connecting-rod/#op20)[**吸排気バルブ**OP20電気アプセット・傘部鍛造軸端を通電加熱して玉状に据え込み、型鍛造で傘部をつくる。アプセッタ（電気アプセット）、熱間鍛造プレス](https://ygms3208.github.io/parts/engine-valve/#op20)[**コモンレール・高圧燃料ポンプ（ディーゼル）**OP10レール鍛造丸棒を熱間鍛造し、インジェクタ接続部のボスを成形する。熱間鍛造プレス](https://ygms3208.github.io/parts/diesel-common-rail/#op10)[**コモンレール・高圧燃料ポンプ（ディーゼル）**OP50自緊処理（オートフレッテージ）使用圧力より高い圧力を内部にかけて内面を塑性変形させ、圧縮残留応力で疲労強度を上げる。高圧自緊処理装置（オートフレッテージ）](https://ygms3208.github.io/parts/diesel-common-rail/#op50)

### 駆動系7

[**変速機ギヤ**OP10鍛造棒鋼を加熱し、ギヤブランクに鍛造する。小径品は冷間・温間鍛造も使う。誘導加熱装置、熱間鍛造プレス](https://ygms3208.github.io/parts/transmission-gear/#op10)[**変速機シャフト**OP10冷間鍛造（押出し）段付き形状を冷間鍛造で押し出し、取り代を減らす。冷間鍛造プレス](https://ygms3208.github.io/parts/transmission-shaft/#op10)[**変速機シャフト**OP30スプライン転造ラックまたは丸ダイスでスプラインを転造する。切削より強度が高い。転造盤](https://ygms3208.github.io/parts/transmission-shaft/#op30)[**CVTプーリ**OP10鍛造軸と一体のシーブを熱間鍛造する。熱間鍛造プレス](https://ygms3208.github.io/parts/cvt-pulley/#op10)[**CVTスチールベルト**OP30リング製造薄板を溶接でリングにし、圧延で薄く延ばして周長を調整、溶体化・時効・窒化で強化する。レーザ溶接機、リング圧延機（薄帯）、窒化・軟窒化炉](https://ygms3208.github.io/parts/cvt-steel-belt/#op30)[**ディファレンシャルギヤ（ハイポイド）**OP10鍛造リングギヤはリングローリング、ピニオンは熱間鍛造でつくる。リングローリングミル、熱間鍛造プレス](https://ygms3208.github.io/parts/hypoid-gear/#op10)[**ドライブシャフト（等速ジョイント）**OP10外輪鍛造熱間鍛造後、冷間しごきでボール溝をほぼ最終形状まで成形する。熱間鍛造プレス、冷間鍛造プレス](https://ygms3208.github.io/parts/driveshaft-cv-joint/#op10)

### シャシー11

[**アルミ鍛造アーム**OP10素材切断・加熱押出材や鋳造ビレットを切断し、加熱する。ビレットシャー・切断機、誘導加熱装置](https://ygms3208.github.io/parts/forged-aluminum-control-arm/#op10)[**アルミ鍛造アーム**OP20熱間鍛造前成形（ロール・ベンダ）後に型鍛造する。熱間鍛造プレス](https://ygms3208.github.io/parts/forged-aluminum-control-arm/#op20)[**アルミ鍛造アーム**OP30トリミングバリを抜く。トリミングプレス](https://ygms3208.github.io/parts/forged-aluminum-control-arm/#op30)[**コイルスプリング**OP10伸線・皮削り線材の表面欠陥を皮削りで除き、所定の径に引き抜く。伸線機](https://ygms3208.github.io/parts/coil-spring/#op10)[**コイルスプリング**OP30コイリングCNCコイリングマシンで径とピッチを可変にしながら巻く。コイリングマシン](https://ygms3208.github.io/parts/coil-spring/#op30)[**コイルスプリング**OP60セッチング使用荷重以上で押し縮め（ホットセッチング）、使用中のへたりを抑える。セッチング装置](https://ygms3208.github.io/parts/coil-spring/#op60)[**ショックアブソーバ**OP10シリンダ・シェル造管電縫管を引き抜いて、内外径を仕上げる。引抜き・造管機](https://ygms3208.github.io/parts/shock-absorber/#op10)[**スタビライザ**OP10切断・曲げ棒材または鋼管を切断し、CNCで3次元に曲げる。パイプベンダー](https://ygms3208.github.io/parts/stabilizer-bar/#op10)[**スタビライザ**OP20端末成形両端のアイ部を鍛造・プレスで成形する。熱間鍛造プレス](https://ygms3208.github.io/parts/stabilizer-bar/#op20)[**ハブベアリング（第3世代）**OP10鍛造外輪（フランジ付き）とハブ輪を熱間鍛造する。熱間鍛造プレス](https://ygms3208.github.io/parts/hub-bearing/#op10)[**タイロッド・ボールジョイント**OP10ボールスタッド冷間圧造線材を冷間圧造でボールスタッドにし、ねじを転造する。パーツフォーマ（冷間圧造機）、転造盤](https://ygms3208.github.io/parts/tie-rod-ball-joint/#op10)

### 電動化ユニット3

[**モータシャフト（中空）・レゾルバ**OP10中空素材の成形鋼管を冷間鍛造で絞るか、中実材を鍛造してからガンドリルで貫通穴をあける。冷間鍛造プレス、ガンドリル・深穴加工機](https://ygms3208.github.io/parts/motor-shaft-resolver/#op10)[**動力分割機構（遊星歯車）**OP10リングギヤ素材リングローリングで継ぎ目のないリング素材をつくる。リングローリングミル](https://ygms3208.github.io/parts/power-split-device/#op10)[**e-Axle減速機ギヤ**OP10鍛造・焼鈍熱間鍛造し、等温焼鈍で組織を整える。熱間鍛造プレス、焼鈍・焼ならし炉](https://ygms3208.github.io/parts/e-axle-reduction-gear/#op10)

### 内装・安全部品1

[**シート**OP20パイプ曲げ鋼管をCNCで曲げる。パイプベンダー](https://ygms3208.github.io/parts/seat/#op20)

### 熱マネジメント3

[**ラジエータ・熱交換器**OP10フィン成形薄板を波形に成形し、ルーバを切り起こす。フィン成形機](https://ygms3208.github.io/parts/radiator-heat-exchanger/#op10)[**ラジエータ・熱交換器**OP20チューブ成形板をロール成形して扁平チューブにするか、多穴押出管を使う。ロール成形機](https://ygms3208.github.io/parts/radiator-heat-exchanger/#op20)[**電動コンプレッサ（スクロール）**OP10スクロール素材アルミを鍛造または鋳造してスクロールの素材をつくる。熱間鍛造プレス](https://ygms3208.github.io/parts/electric-compressor/#op10)

### 締結・共通部品3

[**高強度ボルト**OP20冷間圧造パーツフォーマで頭部とフランジを多段に圧造する。パーツフォーマ（冷間圧造機）](https://ygms3208.github.io/parts/high-strength-bolt/#op20)[**高強度ボルト**OP30ねじ転造平ダイスでねじを転造する。転造盤](https://ygms3208.github.io/parts/high-strength-bolt/#op30)[**転がり軸受（深溝玉軸受）**OP10リング鍛造・旋削熱間鍛造やリングローリングで素材をつくり、旋削する。熱間鍛造プレス、NC旋盤](https://ygms3208.github.io/parts/ball-bearing/#op10)

### 舶用2ストローク低速主機6

[**舶用クランク軸（組立式）**OP20スローの鍛造加熱した鋼塊を大型の自由鍛造プレスで鍛える。厚板状に鍛えて外形を切り出す方法、鍛流線（ファイバ）がピンとウェブに沿うよう型の中で曲げ・据え込む方法、鋳鋼でつくる方法がある。自由鍛造プレス（大型）、天井クレーン（大型）](https://ygms3208.github.io/parts/marine-crankshaft-semi-built/#op20)[**低速機関ピストン（クラウン・ピストン棒）**OP10クラウンの鍛造Cr-Mo系の耐熱鋼を加熱し、据込みや型鍛造で厚い円盤状の素材にする。自由鍛造プレス（大型）](https://ygms3208.github.io/parts/low-speed-engine-piston/#op10)[**低速機関ピストン（クラウン・ピストン棒）**OP80ピストン棒の鍛造・熱処理長い丸棒を鍛造し、焼ならし・焼戻しなどで組織を整える。自由鍛造プレス（大型）、焼鈍・焼ならし炉](https://ygms3208.github.io/parts/low-speed-engine-piston/#op80)[**クロスヘッド（ピン・シュー）**OP10ピンの鍛造・熱処理鍛鋼の丸棒素材を鍛造し、熱処理で強度を出してから内部を探傷する。自由鍛造プレス（大型）、焼戻し炉](https://ygms3208.github.io/parts/low-speed-engine-crosshead/#op10)[**低速機関排気弁（油圧駆動）**OP10スピンドルの鍛造Ni基耐熱合金または耐熱鋼の棒材を加熱し、傘部を据込み鍛造する。電気アプセットで端部をふくらませてから型で鍛造する方法もある。アプセッタ（電気アプセット）、熱間鍛造プレス](https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/#op10)[**低速機関シリンダカバー**OP10鍛造鋼塊を大型の自由鍛造プレスで据え込み・延ばして、厚い円盤にする。自由鍛造プレス（大型）、天井クレーン（大型）](https://ygms3208.github.io/parts/low-speed-engine-cylinder-cover/#op10)

### 舶用4ストローク中速機関6

[**中速機関クランク軸（一体鍛造）**OP20自由鍛造（据え込み・伸ばし）鋼塊を1,200℃前後に加熱し、大型プレスで据え込みと伸ばしを繰り返して内部の空隙を圧着させ、軸状の素材にする。自由鍛造プレス（大型）](https://ygms3208.github.io/parts/medium-speed-engine-crankshaft/#op20)[**中速機関クランク軸（一体鍛造）**OP30スローの成形比較的小さいものは型鍛造で、大きいものは専用の型装置を付けたプレスでピン部を1スローずつ据え込み・曲げて、鍛流線（ファイバ）がクランクの形に沿って途切れない素材にする。ブロック状に鍛えた素材からスローを削り出す方法もある。自由鍛造プレス（大型）、熱間鍛造プレス](https://ygms3208.github.io/parts/medium-speed-engine-crankshaft/#op30)[**中速機関コンロッド（斜め割り・マリン形）**OP10鍛造加熱した鋼材を大型の型鍛造または自由鍛造で棒状にし、大端・小端部をふくらませた形に打つ。熱間鍛造プレス、自由鍛造プレス（大型）](https://ygms3208.github.io/parts/medium-speed-engine-connecting-rod/#op10)[**中速機関ピストン（組立式）**OP10クラウンの鍛造鋼材を加熱して型鍛造し、クラウンの素形をつくる。熱間鍛造プレス](https://ygms3208.github.io/parts/medium-speed-engine-piston/#op10)[**中速機関カム軸**OP10鍛造区分ごとの軸を型鍛造または自由鍛造し、カムの部分をふくらませた素形をつくる。熱間鍛造プレス](https://ygms3208.github.io/parts/medium-speed-engine-camshaft/#op10)[**中速機関カム軸**OP60曲がり矯正焼入れで生じた曲がりを測ってプレスで押し戻す。矯正機](https://ygms3208.github.io/parts/medium-speed-engine-camshaft/#op60)

### 大型過給機・燃料噴射・排ガス処理4

[**舶用過給機コンプレッサ羽根車**OP10素材鍛造アルミ合金の鋳塊を加熱して据え込み・型鍛造し、羽根車の外形に近い円盤状の素材にする。自由鍛造プレス（大型）](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/#op10)[**中速機関高圧燃料管・コモンレール**OP20管端の成形管の端を据え込んで継手のシール面になる頭部をつくるか、継手を溶接・ねじ止めする。冷間鍛造プレス](https://ygms3208.github.io/parts/medium-speed-high-pressure-fuel-line/#op20)[**中速機関高圧燃料管・コモンレール**OP30曲げ加工機関の配置に合わせて、厚肉管を3次元に曲げる。パイプベンダー](https://ygms3208.github.io/parts/medium-speed-high-pressure-fuel-line/#op30)[**中速機関高圧燃料管・コモンレール**OP50自緊処理使用圧力を上回る超高圧を内部にかけて内面に圧縮の残留応力を残し、圧力の繰返しによる疲労割れを防ぐ（行うものがある）。高圧自緊処理装置（オートフレッテージ）](https://ygms3208.github.io/parts/medium-speed-high-pressure-fuel-line/#op50)

### 舶用推進系2

[**舶用減速機歯車**OP10鍛造ピニオン軸は鋼塊から自由鍛造し、大歯車のリム（歯を切る外周部）はリング圧延などで素材をつくる。自由鍛造プレス（大型）、リングローリングミル](https://ygms3208.github.io/parts/marine-reduction-gear/#op10)[**プロペラ軸・中間軸**OP10鋼塊・自由鍛造大型鋼塊を加熱し、自由鍛造プレスで延ばしてフランジ付きの長い軸にする。自由鍛造プレス（大型）、天井クレーン（大型）](https://ygms3208.github.io/parts/propeller-shaft-intermediate-shaft/#op10)

### 同期発電機1

[**同期発電機 回転子軸**OP10自由鍛造鋼片を加熱し、自由鍛造プレスで延ばして段付きの軸形状に近づける。小さめの軸は丸棒から削り出すこともある。自由鍛造プレス（大型）](https://ygms3208.github.io/parts/generator-rotor-shaft/#op10)

### ガスタービン・ガスエンジン発電4

[**ガスタービン 圧縮機翼（動翼・静翼）**OP10加熱・精密型鍛造棒材を切断して加熱し、根元のブロックと薄い翼部をスクリュープレスなどで型鍛造する。翼面の取り代を少なくした精密鍛造を使うことが多い。ビレットシャー・切断機、誘導加熱装置、熱間鍛造プレス](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/#op10)[**ガスタービン タービンディスク**OP20ビレット鍛造鋼塊を加熱し、自由鍛造プレスで延ばしと据え込みを繰り返して組織を細かくし、丸いビレットにする。自由鍛造プレス（大型）](https://ygms3208.github.io/parts/gas-turbine-disk/#op20)[**ガスタービン タービンディスク**OP30型鍛造ビレットを切断して据え込み、大型の型鍛造プレスで円板の形にする。温度の範囲が狭いNi基合金では、型を加熱して温度を保つ恒温鍛造を使うこともある。熱間鍛造プレス](https://ygms3208.github.io/parts/gas-turbine-disk/#op30)[**ガスエンジン 副室・ガス供給弁**OP10副室の素材耐熱鋼の棒材を型鍛造するか、丸棒から削り出す。精密鋳造でつくるものもある。誘導加熱装置、熱間鍛造プレス](https://ygms3208.github.io/parts/gas-engine-prechamber-gas-valve/#op10)

---
出典：製造工程図鑑「鍛造」https://ygms3208.github.io/methods/forging/（更新 2026-10-19、CC BY-NC 4.0）
