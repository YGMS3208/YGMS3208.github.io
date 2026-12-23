---
title: "熱処理とは｜種類・工程と部品の例を図解｜製造工程図鑑"
url: https://ygms3208.github.io/methods/heat-treatment/
description: "熱処理とは、金属を決められた温度に加熱して保持し、決められた速さで冷やすことで、形を変えずに内部の組織を変え、硬さや強さ、粘り強さを調整する加工法である。ギヤや軸の表面を硬くして摩耗や疲労に耐えるようにするなど、部品の寿命を左右する。"
author: Machine Tool Scout（製造工程図鑑）
published: 2026-09-29
updated: 2026-10-19
license: CC BY-NC 4.0（https://creativecommons.org/licenses/by-nc/4.0/）
language: ja
---
# 熱処理

熱処理とは、金属を決められた温度に加熱して保持し、決められた速さで冷やすことで、形を変えずに内部の組織を変え、硬さや強さ、粘り強さを調整する加工法である。ギヤや軸の表面を硬くして摩耗や疲労に耐えるようにするなど、部品の寿命を左右する。

- 工程：64
- 部品：59
- 設備：28

## 仕組み

鋼は温度によって内部の組織が変わる。目安として800〜900℃程度に加熱するとオーステナイトという組織になり、ここから水や油で急冷すると、非常に硬いマルテンサイトになる。これが焼入れである。焼入れしたままでは硬いがもろいため、比較的低い温度に再加熱する焼戻しで粘り強さ（靱性）を取り戻す。

表面だけを硬くする表面硬化も多い。浸炭焼入れは、炭素の少ない肌焼鋼の表面に炭素をしみ込ませてから焼入れし、表面は硬く内部は粘り強い状態をつくる。高周波焼入れは、コイルに高周波電流を流して表面だけを短時間で加熱し、焼入れする。窒化は比較的低い温度で表面に窒素を拡散させる方法で、ひずみが小さい。

アルミ合金では、高温で合金元素を溶け込ませて急冷する溶体化処理と、その後に適度な温度で保持して微細な粒子を析出させる時効処理で強度を上げる。この組合せはT6などの質別記号で表す。

## 主な種類と違い

| 種類 | 原理・型 | 向いている部品 | 特徴 |
|---|---|---|---|
| 焼入れ・焼戻し | 部品全体を加熱して急冷し、焼戻しで靱性を戻す | [高強度ボルト](https://ygms3208.github.io/parts/high-strength-bolt/)、[転がり軸受（深溝玉軸受）](https://ygms3208.github.io/parts/ball-bearing/)、[スタビライザ](https://ygms3208.github.io/parts/stabilizer-bar/)、[コイルスプリング](https://ygms3208.github.io/parts/coil-spring/) | 全体を均一に強くできる。形状によっては焼割れやひずみに注意が必要 |
| 浸炭焼入れ | 肌焼鋼の表面に炭素を拡散させてから焼入れ・焼戻しする | [変速機ギヤ](https://ygms3208.github.io/parts/transmission-gear/)、[ディファレンシャルギヤ（ハイポイド）](https://ygms3208.github.io/parts/hypoid-gear/)、[CVTプーリ](https://ygms3208.github.io/parts/cvt-pulley/)、[e-Axle減速機ギヤ](https://ygms3208.github.io/parts/e-axle-reduction-gear/) | 表面は硬く内部は粘り強い。歯面強度に優れるが、ひずみが出やすい |
| 高周波焼入れ | 誘導加熱で必要な部分の表面だけを急速に加熱し、焼入れする | [クランクシャフト](https://ygms3208.github.io/parts/crankshaft/)、[ドライブシャフト（等速ジョイント）](https://ygms3208.github.io/parts/driveshaft-cv-joint/)、[ハブベアリング（第3世代）](https://ygms3208.github.io/parts/hub-bearing/)、[電動パワーステアリング（ラック＆ピニオン）](https://ygms3208.github.io/parts/electric-power-steering/) | 部分的に短時間で処理でき、加工ラインに組み込みやすい |
| 窒化 | 比較的低い温度で表面に窒素を拡散させて硬くする | [CVTスチールベルト](https://ygms3208.github.io/parts/cvt-steel-belt/)（リング） | ひずみが小さく、耐摩耗性と疲労強度を上げられる |
| 焼なまし・焼ならし | 加熱後にゆっくり冷やし（焼ならしは空冷）、組織を均一にして軟らかくする | 変速機ギヤ・e-Axle減速機ギヤの素材（等温焼鈍）、コイルスプリング（低温焼鈍） | 削りやすくし、焼入れひずみのばらつきを減らす。加工で残った応力も除く |
| 溶体化・時効 | アルミ合金を溶体化して急冷し、時効で強度を上げる | [シリンダーヘッド](https://ygms3208.github.io/parts/cylinder-head/)、[ピストン](https://ygms3208.github.io/parts/piston/)、[アルミホイール](https://ygms3208.github.io/parts/aluminum-wheel/)、[アルミ鍛造アーム](https://ygms3208.github.io/parts/forged-aluminum-control-arm/) | アルミ部品の強度と寸法安定性を高める。急冷時のひずみに注意する |

## 自動車部品での使われ方

- 駆動系の歯車：変速機ギヤやディファレンシャルギヤ（ハイポイド）は、一般に930℃前後で浸炭してから焼入れ・焼戻しする。ハイポイドのリングギヤは、型で押さえながら焼入れする[プレスクエンチ](https://ygms3208.github.io/equipment/quench-press/)で変形を抑える。
- エンジン：クランクシャフトは非調質鋼の制御冷却で素材の強度を出し、ピン・ジャーナル・フィレット部を高周波焼入れする。アルミの[シリンダーブロック](https://ygms3208.github.io/parts/cylinder-block/)はT5またはT6、シリンダーヘッドとピストンは溶体化と時効で強度と寸法安定性を出す。
- シャシー：ドライブシャフト（等速ジョイント）やハブベアリング（第3世代）は、高周波焼入れで必要な部分だけを硬くする。コイルスプリングやスタビライザは焼入れ焼戻しで高い強度を得る。
- 車体：[ホットスタンプ部品（Bピラー等）](https://ygms3208.github.io/parts/hot-stamped-parts/)は、鋼板を900〜950℃に加熱し、水冷した金型で成形と同時に焼入れする。
- 締結・共通部品：高強度ボルトはメッシュベルト炉（網状のベルトで部品を運ぶ連続炉）で焼入れ焼戻しする。

## 管理ポイントと典型的な不良

- 硬さ・硬化層深さ：表面の硬さと硬くなった層の深さを、断面の硬さ分布で確認する。浸炭や高周波焼入れの硬化層深さの測り方はJISで定められている。
- 熱処理ひずみ：焼入れで寸法や形が変わる。ばらつきが大きいと研削の取り代が増え、歯車では騒音の原因になる。素材組織の均一化、治具への並べ方、冷却条件で抑える。
- 焼割れ：急冷時の大きな応力で割れる不良。角や肉厚が急に変わる部分で起きやすい。
- 焼入れ不足・軟点：加熱温度の不足や冷却のむらで、硬くならない部分が残る不良。
- 脱炭・粒界酸化：加熱中の雰囲気が適切でないと、表面の炭素が抜けて硬さが落ちる。ガス浸炭では表層の結晶粒の境界が酸化する粒界酸化が生じることがある。
- 工程の記録：炉の温度、雰囲気、時間を連続して記録し、ロットごとに処理条件をたどれるようにする。

## EV・電動化で変わること

e-Axle減速機ギヤや[動力分割機構（遊星歯車）](https://ygms3208.github.io/parts/power-split-device/)では、かみ合い音を抑えるために熱処理ひずみを小さくすることが重視され、真空浸炭が選ばれることが多い。真空浸炭は減圧した炉の中で炭化水素ガスを使って浸炭する方法で、粒界酸化が起きにくく、ガスで冷却して焼入れすることもできる。

一方で、クランクシャフトの高周波焼入れなどエンジン部品の熱処理は減る。車体では電池を守る骨格の強化に向けて、ホットスタンプ部品（Bピラー等）のように焼入れを伴う成形の重要性が高まっている。

## 参考

- JIS B 6905 金属製品熱処理用語
- JIS G 0557 鋼の浸炭硬化層深さ測定方法
- JIS G 0559 鋼の炎焼入及び高周波焼入硬化層深さ測定方法
- JIS H 0001 アルミニウム，マグネシウム及びそれらの合金―質別記号

## 熱処理で使う設備

[硬さ試験機24](https://ygms3208.github.io/equipment/hardness-tester/)[焼鈍・焼ならし炉20](https://ygms3208.github.io/equipment/annealing-normalizing-furnace/)[焼戻し炉12](https://ygms3208.github.io/equipment/tempering-furnace/)[溶体化・時効炉11](https://ygms3208.github.io/equipment/solution-aging-furnace/)[高周波焼入れ装置8](https://ygms3208.github.io/equipment/induction-hardening-machine/)[浸炭焼入れ炉6](https://ygms3208.github.io/equipment/carburizing-furnace/)[真空浸炭炉6](https://ygms3208.github.io/equipment/vacuum-carburizing-furnace/)[超音波探傷装置6](https://ygms3208.github.io/equipment/ultrasonic-flaw-detector/)[材料試験機（引張・衝撃）6](https://ygms3208.github.io/equipment/tensile-impact-testing-machine/)[連続焼入れ炉4](https://ygms3208.github.io/equipment/continuous-hardening-furnace/)[金属顕微鏡・断面観察3](https://ygms3208.github.io/equipment/metallographic-microscope/)[熱硬化炉2](https://ygms3208.github.io/equipment/post-curing-oven/)[磁粉探傷装置2](https://ygms3208.github.io/equipment/magnetic-particle-inspection/)[セラミック焼成炉2](https://ygms3208.github.io/equipment/ceramic-firing-kiln/)[熱間等方圧加圧装置（HIP）2](https://ygms3208.github.io/equipment/hot-isostatic-press/)[バリ取り装置1](https://ygms3208.github.io/equipment/deburring-machine/)[トリミングプレス1](https://ygms3208.github.io/equipment/trim-press/)[ショットブラスト機1](https://ygms3208.github.io/equipment/shot-blasting-machine/)[矯正機1](https://ygms3208.github.io/equipment/straightening-machine/)[ホットスタンプライン1](https://ygms3208.github.io/equipment/hot-stamping-line/)[窒化・軟窒化炉1](https://ygms3208.github.io/equipment/nitriding-furnace/)[プレスクエンチ1](https://ygms3208.github.io/equipment/quench-press/)[制御冷却装置1](https://ygms3208.github.io/equipment/controlled-cooling-system/)[通電加熱焼入れ装置1](https://ygms3208.github.io/equipment/conduction-hardening-machine/)[焼結炉1](https://ygms3208.github.io/equipment/sintering-furnace/)[画像検査装置1](https://ygms3208.github.io/equipment/vision-inspection-system/)[渦流探傷装置1](https://ygms3208.github.io/equipment/eddy-current-tester/)[浸透探傷設備1](https://ygms3208.github.io/equipment/dye-penetrant-inspection/)

## この図鑑での熱処理の工程

### ボディ部品1

[**ホットスタンプ部品（Bピラー等）**OP20加熱（オーステナイト化）ブランクを900〜950℃に加熱してオーステナイト組織にする。Al-Siめっきは加熱中にFe-Al-Si合金層になる。ホットスタンプライン](https://ygms3208.github.io/parts/hot-stamped-parts/#op20)

### エンジン8

[**シリンダーブロック**OP40熱処理（T5／T6）強度と寸法安定性のために時効または溶体化＋時効処理を行う。溶体化・時効炉](https://ygms3208.github.io/parts/cylinder-block/#op40)[**シリンダーヘッド**OP40熱処理（T6）溶体化・焼入れ・時効で強度を出す。溶体化・時効炉](https://ygms3208.github.io/parts/cylinder-head/#op40)[**クランクシャフト**OP40制御冷却・ショット非調質鋼は鍛造後の冷却速度で強度を出す。冷却後にスケールをショットで落とす。制御冷却装置、ショットブラスト機](https://ygms3208.github.io/parts/crankshaft/#op40)[**クランクシャフト**OP100高周波焼入れピン・ジャーナル・フィレット部を高周波で焼き入れ、耐摩耗性と疲労強度を上げる。高周波焼入れ装置](https://ygms3208.github.io/parts/crankshaft/#op100)[**ピストン**OP20熱処理（T6・T7）溶体化・時効で強度と寸法安定性を出す。溶体化・時効炉](https://ygms3208.github.io/parts/piston/#op20)[**吸排気バルブ**OP30熱処理材料に応じて溶体化・時効や焼入れ焼戻しを行う。溶体化・時効炉](https://ygms3208.github.io/parts/engine-valve/#op30)[**燃料噴射インジェクタ（直噴）**OP30熱処理真空焼入れ・浸炭で耐摩耗性を持たせる。真空浸炭炉](https://ygms3208.github.io/parts/fuel-injector/#op30)[**排気系・触媒コンバータ**OP20焼成・目封じ乾燥・焼成して担体にする。ディーゼル用DPFはセルの入口と出口を交互に目封じする。セラミック焼成炉](https://ygms3208.github.io/parts/catalytic-converter/#op20)

### 駆動系7

[**変速機ギヤ**OP20等温焼鈍被削性を上げ、後の浸炭焼入れでのひずみばらつきを減らすために組織を整える。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/transmission-gear/#op20)[**変速機ギヤ**OP80浸炭焼入れ・焼戻し930℃前後で表面に炭素を拡散させて焼入れし、焼戻しで靱性を戻す。低ひずみが必要な部品は真空浸炭やプレスクエンチを使う。浸炭焼入れ炉、真空浸炭炉](https://ygms3208.github.io/parts/transmission-gear/#op80)[**変速機シャフト**OP50熱処理浸炭焼入れまたは高周波焼入れで表面を硬化させる。浸炭焼入れ炉、高周波焼入れ装置](https://ygms3208.github.io/parts/transmission-shaft/#op50)[**CVTプーリ**OP40浸炭焼入れ表面を硬化させる。浸炭焼入れ炉](https://ygms3208.github.io/parts/cvt-pulley/#op40)[**CVTスチールベルト**OP20エレメント熱処理・研磨焼入れ焼戻しの後、バレル研磨でエッジを整える。連続焼入れ炉、バリ取り装置](https://ygms3208.github.io/parts/cvt-steel-belt/#op20)[**ディファレンシャルギヤ（ハイポイド）**OP40浸炭焼入れ浸炭焼入れ。リングギヤはプレスクエンチで変形を抑える。浸炭焼入れ炉、プレスクエンチ](https://ygms3208.github.io/parts/hypoid-gear/#op40)[**ドライブシャフト（等速ジョイント）**OP30高周波焼入れボール溝と軸部を高周波焼入れする。高周波焼入れ装置](https://ygms3208.github.io/parts/driveshaft-cv-joint/#op30)

### シャシー7

[**アルミ鍛造アーム**OP40熱処理（T6）溶体化・焼入れ・時効で強度を出す。溶体化・時効炉](https://ygms3208.github.io/parts/forged-aluminum-control-arm/#op40)[**コイルスプリング**OP20オイルテンパー処理線材を連続で焼入れ焼戻しし、高強度線にする（冷間コイリング用）。連続焼入れ炉](https://ygms3208.github.io/parts/coil-spring/#op20)[**コイルスプリング**OP40低温焼鈍巻いたときの加工ひずみ（残留応力）を除く。焼戻し炉](https://ygms3208.github.io/parts/coil-spring/#op40)[**スタビライザ**OP30焼入れ焼戻し通電加熱で焼き入れ、焼戻して強度を出す。通電加熱焼入れ装置](https://ygms3208.github.io/parts/stabilizer-bar/#op30)[**ハブベアリング（第3世代）**OP30高周波焼入れ軌道面とシール部を高周波焼入れする。高周波焼入れ装置](https://ygms3208.github.io/parts/hub-bearing/#op30)[**ブレーキパッド**OP40熱処理（ポストキュア）樹脂の硬化を完了させる。熱硬化炉](https://ygms3208.github.io/parts/brake-pad/#op40)[**電動パワーステアリング（ラック＆ピニオン）**OP40高周波焼入れラック歯とねじ溝を高周波焼入れする。高周波焼入れ装置](https://ygms3208.github.io/parts/electric-power-steering/#op40)

### 電動化ユニット3

[**モータシャフト（中空）・レゾルバ**OP40高周波焼入れ軸受部とスプラインを高周波で焼き入れる。高周波焼入れ装置](https://ygms3208.github.io/parts/motor-shaft-resolver/#op40)[**動力分割機構（遊星歯車）**OP50浸炭焼入れ真空浸炭でひずみを抑えて焼き入れる。真空浸炭炉](https://ygms3208.github.io/parts/power-split-device/#op50)[**e-Axle減速機ギヤ**OP40浸炭焼入れ低ひずみのため真空浸炭が選ばれることが多い。真空浸炭炉](https://ygms3208.github.io/parts/e-axle-reduction-gear/#op40)

### タイヤ・ホイール1

[**アルミホイール**OP40熱処理（T6）溶体化・時効で強度を出す。溶体化・時効炉](https://ygms3208.github.io/parts/aluminum-wheel/#op40)

### 締結・共通部品3

[**高強度ボルト**OP40熱処理メッシュベルト炉で焼入れ焼戻しする。連続焼入れ炉](https://ygms3208.github.io/parts/high-strength-bolt/#op40)[**焼結部品**OP30焼結1,120〜1,250℃で焼結する。焼結炉](https://ygms3208.github.io/parts/sintered-parts/#op30)[**転がり軸受（深溝玉軸受）**OP20熱処理焼入れ焼戻しする。連続焼入れ炉](https://ygms3208.github.io/parts/ball-bearing/#op20)

### 舶用2ストローク低速主機8

[**主機台板（溶接構造）**OP50応力除去焼鈍溶接で残った応力を除き、後の加工で形が狂わないよう、大型の台車炉で全体を600℃前後に加熱して徐冷することが多い。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/low-speed-engine-bedplate/#op50)[**架構（フレームボックス）**OP50応力除去焼鈍溶接の残留応力を除き、ガイド面の加工後に形が変わらないようにする。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/low-speed-engine-frame-box/#op50)[**シリンダフレーム（掃気室一体）**OP40焼鈍・鋳物検査鋳造応力を除くため焼鈍することがある。外観・肉厚・硬さを調べ、取り代を確かめる。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/low-speed-engine-cylinder-frame/#op40)[**舶用クランク軸（組立式）**OP30熱処理大型の台車炉で焼ならし・焼戻し（または焼入れ焼戻し）を行い、組織を整えて所定の強度と靱性を出す。焼鈍・焼ならし炉、焼戻し炉](https://ygms3208.github.io/parts/marine-crankshaft-semi-built/#op30)[**低速機関シリンダライナ**OP30焼鈍・組織検査鋳造応力を除く焼鈍を行い、試験片で組織と硬さを確かめる。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/low-speed-engine-cylinder-liner/#op30)[**低速機関ピストン（クラウン・ピストン棒）**OP20焼入れ焼戻し焼入れ焼戻しで高温での強度と靱性を出し、試験片で機械的性質を確かめる。焼鈍・焼ならし炉、焼戻し炉](https://ygms3208.github.io/parts/low-speed-engine-piston/#op20)[**低速機関排気弁（油圧駆動）**OP20溶体化・時効処理Ni基合金は溶体化処理の後に時効処理を行い、高温での強度を出す。溶体化・時効炉](https://ygms3208.github.io/parts/low-speed-engine-exhaust-valve/#op20)[**低速機関シリンダカバー**OP20熱処理焼ならし・焼戻し（または焼入れ焼戻し）で組織を整え、試験片で機械的性質を確かめる。焼鈍・焼ならし炉、焼戻し炉](https://ygms3208.github.io/parts/low-speed-engine-cylinder-cover/#op20)

### 舶用4ストローク中速機関7

[**中速機関シリンダブロック**OP50応力除去焼鈍台車炉で500〜600℃前後に加熱してゆっくり冷やし、鋳造時の残留応力を除いて加工後のひずみを防ぐ（省く機種もある）。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/medium-speed-engine-block/#op50)[**中速機関クランク軸（一体鍛造）**OP50焼入れ焼戻し（調質）竪型炉に吊り下げて加熱し、焼入れ槽に沈めて焼き入れ、焼戻しで必要な強さとねばさを出す。吊り下げるのは自重による曲がりを防ぐため。焼鈍・焼ならし炉、焼戻し炉](https://ygms3208.github.io/parts/medium-speed-engine-crankshaft/#op50)[**中速機関クランク軸（一体鍛造）**OP100表面硬化（機種による）負荷の高い機関では、ピン・ジャーナルを高周波焼入れしたり、全体を窒化したりして摩耗と疲労に強くする。調質のままで使う機種も多い。高周波焼入れ装置、窒化・軟窒化炉](https://ygms3208.github.io/parts/medium-speed-engine-crankshaft/#op100)[**中速機関コンロッド（斜め割り・マリン形）**OP20調質・材料検査焼入れ焼戻しで強さとねばさを出し、試験片で強度を、超音波で内部欠陥がないことを確かめる。焼戻し炉](https://ygms3208.github.io/parts/medium-speed-engine-connecting-rod/#op20)[**中速機関ピストン（組立式）**OP20調質・探傷焼入れ焼戻しで強さとねばさを出し、超音波で内部欠陥がないことを確かめる。焼戻し炉](https://ygms3208.github.io/parts/medium-speed-engine-piston/#op20)[**中速機関シリンダライナ**OP30応力除去焼鈍鋳造時の残留応力を除き、加工中や使用中の変形を防ぐ。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/medium-speed-engine-cylinder-liner/#op30)[**中速機関カム軸**OP50表面硬化カム面やジャーナルを浸炭焼入れ・高周波焼入れ・窒化のいずれかで硬くし、高い面圧と摩耗に耐えるようにする。浸炭焼入れ炉、高周波焼入れ装置](https://ygms3208.github.io/parts/medium-speed-engine-camshaft/#op50)

### 大型過給機・燃料噴射・排ガス処理5

[**舶用過給機タービン翼車・ロータ**OP50HIP・熱処理必要に応じて、内部の小さな引け巣を高温・高圧のガスでつぶし（HIP）、熱処理で組織と強度を整える。熱間等方圧加圧装置（HIP）、溶体化・時効炉](https://ygms3208.github.io/parts/marine-turbocharger-turbine-rotor/#op50)[**舶用過給機コンプレッサ羽根車**OP20熱処理溶体化処理して急冷し、時効処理で強度を出す。溶体化・時効炉](https://ygms3208.github.io/parts/marine-turbocharger-compressor-wheel/#op20)[**中速機関燃料噴射ポンプ（プランジャ・バレル）**OP30焼入れ・サブゼロ・焼戻し真空炉で焼き入れ、寸法が時間とともに変わらないよう低温処理（サブゼロ）をしてから焼き戻す。真空浸炭炉、焼戻し炉](https://ygms3208.github.io/parts/medium-speed-fuel-injection-pump/#op30)[**中速機関燃料弁（ノズル・電子制御噴射弁）**OP30熱処理浸炭焼入れや真空焼入れで、座と案内面を硬くする。真空浸炭炉](https://ygms3208.github.io/parts/medium-speed-fuel-injection-valve/#op30)[**舶用SCR脱硝装置（反応器・触媒）**OP20乾燥・焼成ひびが入らないようゆっくり乾燥させ、焼成して強度と触媒の働きを出す。セラミック焼成炉](https://ygms3208.github.io/parts/marine-scr-denox-system/#op20)

### 舶用推進系5

[**舶用減速機歯車**OP20予備熱処理・探傷焼ならし・焼戻しで組織を整え、超音波で内部の欠陥を調べる。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/marine-reduction-gear/#op20)[**舶用減速機歯車**OP50浸炭焼入れ・焼戻し竪型（ピット形）の大型浸炭炉で数十時間かけて浸炭し、油焼入れ・焼戻しを行う。大物ほど時間がかかり、ひずみも大きくなる。浸炭焼入れ炉、焼戻し炉](https://ygms3208.github.io/parts/marine-reduction-gear/#op50)[**舶用減速機（ケース・組立試験）**OP20応力除去焼鈍溶接の残留応力を除き、軸受穴の加工後に形が変わらないようにする。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/marine-gearbox-assembly/#op20)[**可変ピッチプロペラ（ハブ・翼・油圧機構）**OP20熱処理・鋳物検査材料に応じて焼入れ焼戻しや応力除去を行い、内部と表面の欠陥を調べる。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/controllable-pitch-propeller/#op20)[**プロペラ軸・中間軸**OP20熱処理焼ならし・焼戻しで組織を整える。長い軸は曲がりを防ぐため立てて処理することがある。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/propeller-shaft-intermediate-shaft/#op20)

### データセンター向け発電機セット1

[**発電機セット共通台床（ベースフレーム）**OP50応力除去溶接で残った応力が、後の機械加工や運転中にひずみとして出ないよう、大型のものや精度の厳しいものは炉で600℃前後に加熱して応力を抜く。振動を加えて応力をならす方法をとる工場もある。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/genset-base-frame/#op50)

### 同期発電機3

[**同期発電機 固定子フレーム**OP40応力除去焼鈍溶接の残留応力を除き、機械加工のあとや運転中に形が変わらないようにする。台車式の大型炉で600℃前後に加熱し、ゆっくり冷やす。振動を与えて応力を下げる方法（振動応力除去）を使う工場もある。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/generator-stator-frame/#op40)[**同期発電機 固定子巻線・真空加圧含浸**OP80回転硬化樹脂が垂れないよう固定子を回しながら、炉で150℃前後に加熱して樹脂を硬化させる。熱硬化炉](https://ygms3208.github.io/parts/generator-stator-winding-vpi/#op80)[**同期発電機 回転子軸**OP20熱処理焼ならし、または焼入れ焼戻し（調質）で組織を整え、強さと粘りを出す。軸端の余長部から試験片を取り、引張・衝撃試験を行うこともある。焼鈍・焼ならし炉、焼戻し炉](https://ygms3208.github.io/parts/generator-rotor-shaft/#op20)

### ガスタービン・ガスエンジン発電5

[**ガスタービン 圧縮機翼（動翼・静翼）**OP20バリ抜き・熱処理バリを抜き、焼入れ焼戻し（12Cr鋼）や析出硬化処理（17-4PH相当）で強さを出す。ねじれや曲がりはプレスで矯正する。トリミングプレス、焼戻し炉、矯正機](https://ygms3208.github.io/parts/gas-turbine-compressor-blades/#op20)[**ガスタービン タービン動翼（一方向凝固・単結晶）**OP70熱処理（HIP・溶体化）必要に応じてHIPで内部の微小な空隙をつぶし、真空炉で溶体化処理して強化相（γ′相）の大きさと分布を整える。時効処理は、コーティングの拡散処理を兼ねてコーティング後に行うことが多い。熱間等方圧加圧装置（HIP）、溶体化・時効炉](https://ygms3208.github.io/parts/gas-turbine-turbine-blade/#op70)[**ガスタービン タービンディスク**OP40熱処理Ni基合金は溶体化・時効処理、鋼は焼入れ焼戻しで強さと粘りを出す。ディスクの余肉などから取った試験片で、引張やクリープなどの材料試験を行う。溶体化・時効炉、焼戻し炉](https://ygms3208.github.io/parts/gas-turbine-disk/#op40)[**ガスタービン 燃焼器（ライナ・尾筒）**OP50熱処理成形・溶接で生じた残留応力とひずみを取り、組織を整える。酸化を避けて真空炉で処理する。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/gas-turbine-combustor/#op50)[**ガスタービン ケーシング**OP20熱処理・探傷焼なましや焼ならしで組織と応力を整え、鋳造欠陥を探傷する。欠陥は削り取って補修溶接し、もう一度探傷する。焼鈍・焼ならし炉](https://ygms3208.github.io/parts/gas-turbine-casing/#op20)

---
出典：製造工程図鑑「熱処理」https://ygms3208.github.io/methods/heat-treatment/（更新 2026-10-19、CC BY-NC 4.0）
