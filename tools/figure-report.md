# 文字だけで説明している節（図を足す候補）

`python3 tools/fig_audit.py` がガイドの各ページの h2 の節を調べ、図・表・計算ツール・3D がなく、本文が長い節を並べる。上ほど、しくみ・形・動きを説明している（図にすると分かりやすい）。図は `gx2d.py` の部品で `figs_*.py` に描き、`handbook.py` が節の最初の段落の後に入れる。

- 対象の節：342（うち、しくみ・形・動きの説明が多いもの：58）

| 優先度 | ページ | 節 | 見出し | 文字数 |
|---:|---|---|---|---:|
| 20 | defects-milling | m-size | 寸法・形が出ない | 697 |
| 19 | defects-grinding | g-shape | 形・寸法・面粗さ | 606 |
| 18 | defects-turning | t-size | 寸法が出ない・ばらつく | 665 |
| 18 | sales-qa | q-meeting | 機械を選ぶときの言葉 | 956 |
| 16 | defects-drilling | dr-hole | 穴の寸法・形 | 493 |
| 15 | bending | parts | 曲げを使う部品 | 455 |
| 14 | taper-angles | t-q | 「何度振れるか」の意味 | 311 |
| 13 | machine-accuracy |  | 位置決め精度と繰返し精度 | 433 |
| 12 | taper-angles | t-set | 角度の合わせ方 | 407 |
| 12 | vertical-vs-horizontal-mc |  | 主軸の向きが生む違い | 270 |
| 11 | 3-axis-vs-5-axis |  | 5軸の「2つの回転軸」 | 283 |
| 11 | 3-axis-vs-5-axis |  | 割出し5軸と同時5軸 | 372 |
| 11 | accuracy-testing | a-5ax | 5軸機の回転軸の精度 | 294 |
| 11 | lathe-vs-machining-center |  | 回すのはワークか工具か | 327 |
| 10 | cutting-tools | t-holder | ホルダと振れ | 220 |
| 10 | grinding-conditions | g-burn | 研削焼けの検査と管理 | 413 |
| 10 | machine-accuracy |  | 幾何精度と円運動精度 | 388 |
| 9 | cam-toolpaths | c-flow | CAMの流れ | 227 |
| 9 | cam-toolpaths | c-5ax | 5軸の工具姿勢 | 187 |
| 9 | conventional-machines | v-mill | フライス盤 | 293 |
| 9 | gear-measurement | t-steps | 1個目を合わせる手順 | 261 |
| 9 | spec-lathe-grinder | g-int | 内研軸の回転数の決め方 | 340 |
| 8 | history-industry | h-trend | 技術の流れ | 548 |
| 8 | maintenance-standards | m-std | 設備規格によく載っている項目 | 1072 |
| 8 | material-ss400 | m-parts | SS400（またはその仲間）でつくる部品 | 467 |
| 8 | other-forming | parts | これらの成形を使う部品 | 321 |
| 8 | scan-to-cad | c-flow | データの流れ | 170 |
| 7 | 3-axis-vs-5-axis |  | 5軸の注意点 | 232 |
| 7 | defects-grinding | g-chatter | びびり・模様・傷 | 291 |
| 7 | defects-milling | m-chatter | びびる・模様が出る | 421 |
| 7 | equipment-specification | e-template | ひな形：10の項目 | 601 |
| 7 | hobbing | h-next | 後の工程から逆に決める | 276 |
| 7 | hybrid-am | h-why | なぜ切削と組み合わせるのか | 184 |
| 7 | hybrid-am | h-issue | 実務の課題 | 293 |
| 7 | lathe-vs-machining-center |  | 得意な形状と精度 | 257 |
| 7 | material-scm435 | m-parts | SCM435（またはその仲間）でつくる部品 | 421 |
| 7 | saddle | s-rail | クロスレールとの関係：たわみと補正 | 290 |
| 7 | sales-qa | q-taper | テーパと旋回 | 475 |
| 7 | sales-qa | q-grind | 研削盤 | 334 |
| 7 | sheet-metal | parts | 板金の工程を使う部品 | 434 |
| 7 | ultra-precision | p-measure | 測り方 | 212 |
| 7 | vertical-vs-horizontal-mc |  | 切りくずと精度への影響 | 307 |
| 6 | 3-axis-vs-5-axis |  | 5軸のメリット | 392 |
| 6 | drawing-to-process | dp-order | 工程の順番を決める4つの決まり | 237 |
| 6 | drawing-to-process | dp-count | 工程の数と、つかみ直しの回数 | 219 |
| 6 | installation | i-floor | 床と基礎 | 317 |
| 6 | lathe-vs-machining-center |  | 自動車部品での使い分け | 321 |
| 6 | material-s45c | m-parts | S45C（またはその仲間）でつくる部品 | 651 |
| 6 | meeting-gear-machines | g-grade | 精度等級と、研削が要るか | 187 |
| 6 | rolling-extrusion | parts | 圧延・引抜き・転造を使う部品 | 312 |
| 6 | safety | s-guard | ガードとインターロック | 409 |
| 6 | sheet-metal | sm-design | 図面を描くときの注意 | 180 |
| 6 | spec-machining-center | m-stud | プルスタッドとツールホルダ | 199 |
| 6 | spec-machining-center | m-feed | 送り・精度 | 319 |
| 6 | spindle-interfaces | i-turn | 旋削用：ポリゴンテーパとボールロック式 | 212 |
| 6 | spindle-torque-chart |  | ほかのガイド | 622 |
| 6 | used-machines | u-visit | 立会いで確かめる方法 | 300 |
| 6 | vertical-vs-horizontal-mc |  | 導入費用と設置条件 | 260 |
| 5 | 3-axis-vs-5-axis |  | 選び分けの目安 | 219 |
| 5 | cutting-conditions | c-chatter | びびりを避ける | 351 |
| 5 | defects-coolant | c-chips | 切りくずとフィルタ | 429 |
| 5 | defects-turning | t-chatter | びびる・切りくずが絡む・工具がすぐ傷む | 596 |
| 5 | grinding-coolant | c-nozzle | ノズル：届かなければ意味がない | 185 |
| 5 | guideways | g-damping | なぜ「減衰」が大事なのか | 204 |
| 5 | interference-diagram | i-5axis | 5軸・複合加工機はさらに慎重に | 266 |
| 5 | interference-diagram |  | ほかのガイド | 1227 |
| 5 | material-adc12 | m-how | ADC12の削り方のポイント | 194 |
| 5 | material-ss400 | m-how | SS400の削り方のポイント | 210 |
| 5 | material-suj2 | m-parts | SUJ2（またはその仲間）でつくる部品 | 362 |
| 5 | nc-vs-conventional |  | NC工作機械を使うために必要なこと | 291 |
| 5 | rigidity-thermal | r-feed | 送り系の選び方の数字 | 278 |
| 5 | sales-qa | q-lathe | 旋盤 | 564 |
| 5 | tool-management | m-room | 工具室と在庫 | 209 |
| 5 | vertical-vs-horizontal-mc |  | 自動化との相性 | 283 |
| 5 | vertical-vs-horizontal-mc |  | 選び分けの目安 | 253 |
| 4 | automation-planning | p-steps | 進め方（SIer と一緒に） | 308 |
| 4 | careers | cr-learn | 学び方の順番 | 281 |
| 4 | conventional-machines | v-safe | 汎用機の安全 | 461 |
| 4 | cutting-conditions | c-order | 条件を決める順番 | 365 |
| 4 | deep-drawing |  | ほかのガイド | 375 |
| 4 | defects-grinding | g-burn | 焼け・割れ | 330 |
| 4 | defects-milling | m-tool | 工具が折れる・すぐ傷む・バリ | 410 |
| 4 | forming-basics |  | ほかのガイド | 368 |
| 4 | gdt | g-why | なぜ幾何公差が要るのか | 185 |
| 4 | guideways | g-maint | 保全の現場で見るところ | 458 |
| 4 | industrial-robots | r-vision | 画像と教示 | 227 |
| 4 | installation | i-move | 搬入 | 224 |
| 4 | lathe-vs-machining-center |  | 選び分けの目安 | 226 |
| 4 | machine-accuracy |  | カタログ値と加工精度が違う理由 | 312 |
| 4 | machine-accuracy |  | 選び分けの目安 | 239 |
| 4 | material-a5052 | m-how | A5052の削り方のポイント | 215 |
| 4 | material-cast-iron | m-parts | 鋳鉄（またはその仲間）でつくる部品 | 635 |
| 4 | material-suj2 | m-how | SUJ2の削り方のポイント | 231 |
| 4 | material-ti64 | m-how | Ti-6Al-4Vの削り方のポイント | 250 |
| 4 | nc-programming | n-check | 動かす前の確かめ方 | 343 |
| 4 | nc-programming | n-cam | CAM・ポストプロセッサとマクロ | 202 |
| 4 | press-machines |  | ほかのガイド | 348 |
| 4 | safety | s-grind | 研削盤・レーザ加工機の決まり | 231 |
| 4 | sales-qa | q-inst | 据付けと輸出 | 477 |
| 4 | shearing |  | ほかのガイド | 359 |
| 4 | spindle-interfaces | i-care | 保全 | 234 |
| 4 | spindle-torque-chart | t-example | 例題：この正面フライスは削れるか | 453 |
| 4 | spindle-torque-chart | t-check | 機械を選ぶときに見るところ | 358 |
| 4 | stock-grip | g-plate | 機械とバイスの間の板をつくるとき | 146 |
| 4 | tool-holders | h-care | 組付けと清掃の手順 | 291 |
| 4 | workholding | w-hyd | 油圧・空圧の治具と着座確認 | 210 |
| 3 | 3d-scanner | s-spec | 精度の数字の読み方 | 264 |
| 3 | defects-coolant |  | ほかのガイド | 391 |
| 3 | defects-measurement |  | ほかのガイド | 397 |
| 3 | defects-milling |  | ほかのガイド | 395 |
| 3 | defects-turning | t-special | 薄肉・ねじ | 438 |
| 3 | defects-turning |  | ほかのガイド | 401 |
| 3 | drawing-basics | d-steps | 図面を読む5つの手順 | 235 |
| 3 | fits-tolerances |  | ほかのガイド | 322 |
| 3 | hydraulics | y-pressure | チャックの圧力と把握力 | 195 |
| 3 | material-c3604 | m-parts | C3604（またはその仲間）でつくる部品 | 448 |
| 3 | material-inconel718 | m-parts | インコネル718（またはその仲間）でつくる部品 | 732 |
| 3 | material-plastics | m-how | エンジニアリングプラスチックの削り方のポイント | 224 |
| 3 | material-plastics | m-parts | エンジニアリングプラスチック（またはその仲間）でつくる部品 | 571 |
| 3 | material-skd11 | m-how | SKD11の削り方のポイント | 250 |
| 3 | material-sus303 | m-how | SUS303の削り方のポイント | 146 |
| 3 | meeting-internal-grinder | i-small | 小さい物と大きい物の幅が広いとき | 245 |
| 3 | nc-programming | n-alarm | 原点復帰・アラームと、途中からの再開 | 291 |
| 3 | nc-vs-conventional |  | 動かし方の違い | 338 |
| 3 | rigidity-thermal | r-dynamic | 動剛性と減衰 | 213 |
| 3 | rigidity-thermal | r-budget | 誤差を積み上げる（誤差バジェット） | 213 |
| 3 | rigidity-thermal |  | ほかのガイド | 354 |
| 3 | sales-qa | q-mc | マシニングセンタ | 524 |
| 3 | scan-to-cad | c-reverse | リバースエンジニアリング | 184 |
| 3 | setup-reduction | s-adjust | 調整をなくす | 176 |
| 3 | surface-roughness |  | ほかのガイド | 319 |
| 3 | tool-management | m-cost | 1個あたりの工具費 | 157 |
| 3 | trouble-finder |  | ほかのガイド | 393 |
| 2 | 3-axis-vs-5-axis |  | ほかのガイド | 159 |
| 2 | 3d-scanner |  | ほかのガイド | 327 |
| 2 | accuracy-testing |  | ほかのガイド | 338 |
| 2 | bending |  | ほかのガイド | 373 |
| 2 | defects-drilling | dr-break | ドリル・タップが折れる | 487 |
| 2 | defects-drilling | dr-finish | 面・バリ | 361 |
| 2 | defects-drilling |  | ほかのガイド | 386 |
| 2 | drawing-cost |  | ほかのガイド | 351 |
| 2 | drawing-dimensions |  | ほかのガイド | 351 |
| 2 | drawing-inquiry |  | ほかのガイド | 348 |
| 2 | drawing-surface-material |  | ほかのガイド | 359 |
| 2 | five-axis-utilization |  | ほかのガイド | 291 |
| 2 | forging-types |  | ほかのガイド | 368 |
| 2 | gdt | g-indep | 独立の原則と包絡の条件 | 228 |
| 2 | gdt |  | ほかのガイド | 327 |
| 2 | grinding-coolant | c-temp | 温度管理：寸法が合わない原因の多く | 161 |
| 2 | hybrid-am | h-judge | 導入を考えるとき | 142 |
| 2 | lathe-vs-machining-center |  | 中間にある機械 | 277 |
| 2 | lathe-vs-machining-center |  | ほかのガイド | 161 |
| 2 | line-planning | l-spec | 購入仕様書に書くこと | 261 |
| 2 | line-planning |  | ほかのガイド | 315 |
| 2 | machine-accuracy |  | ほかのガイド | 165 |
| 2 | maintenance-basics | m-spindle | 主軸の保全 | 270 |
| 2 | material-a5052 | m-parts | A5052（またはその仲間）でつくる部品 | 596 |
| 2 | material-a6061 | m-how | A6061の削り方のポイント | 229 |
| 2 | material-a7075 | m-parts | A7075（またはその仲間）でつくる部品 | 596 |
| 2 | material-s45c | m-how | S45Cの削り方のポイント | 271 |
| 2 | material-scm415 | m-parts | SCM415・SCM420（またはその仲間）でつくる部品 | 608 |
| 2 | material-skd11 | m-parts | SKD11（またはその仲間）でつくる部品 | 207 |
| 2 | material-sus316 | m-how | SUS316・SUS316Lの削り方のポイント | 153 |
| 2 | meeting-machine-renewal | r-bed | 新しい機械を比べる2：本体 | 212 |
| 2 | nc-vs-conventional |  | NCで何ができるようになったか | 291 |
| 2 | nc-vs-conventional |  | ほかのガイド | 159 |
| 2 | other-forming |  | ほかのガイド | 368 |
| 2 | physical-ai-trends | t-where | 工作機械のまわりで効く順番 | 154 |
| 2 | robot-safety | s-check | 導入のときの確認項目 | 190 |
| 2 | rolling-extrusion |  | ほかのガイド | 368 |
| 2 | saddle |  | ほかのガイド | 341 |
| 2 | scan-to-cad |  | ほかのガイド | 327 |
| 2 | setup-reduction |  | ほかのガイド | 314 |
| 2 | shearing | parts | 打抜きを使う部品 | 377 |
| 2 | sheet-metal |  | ほかのガイド | 368 |
| 2 | surface-roughness | sr-measure | 測り方と気を付けること | 381 |
| 2 | tool-holders | h-torque | 伝達トルクと把持力 | 269 |
| 2 | tool-presetter | p-care | 気を付けること | 263 |
| 2 | ultra-precision | p-what | 何をつくる機械か | 177 |
| 2 | ultra-precision |  | ほかのガイド | 327 |
| 2 | unattended-accuracy | a-macro | 測定のプログラムを、長く使えるようにする | 169 |
| 2 | unattended-accuracy |  | ほかのガイド | 326 |
| 2 | workholding |  | ほかのガイド | 309 |
| 2 | workpiece-feasibility | f-match | 機械の制約と照らす | 229 |
| 1 | 3d-scanner | s-prep | マーカとスプレー | 168 |
| 1 | automation-planning |  | ほかのガイド | 402 |
| 1 | coolant-mql | k-safe | ミスト・火災・皮膚 | 167 |
| 1 | defects-grinding |  | ほかのガイド | 403 |
| 1 | defects-measurement | me-temp | 温度による違い | 289 |
| 1 | defects-turning | t-surface | 面粗さが出ない・面がむしれる | 553 |
| 1 | drawing-basics |  | ほかのガイド | 354 |
| 1 | drawing-inquiry | di-why | 問い合わせが遅くなるのは、どこか | 225 |
| 1 | drawing-to-process |  | ほかのガイド | 354 |
| 1 | equipment-specification | e-accept | 検収の決め方を、発注の前に書く | 174 |
| 1 | equipment-specification |  | ほかのガイド | 356 |
| 1 | fa-components |  | ほかのガイド | 418 |
| 1 | forming-basics | f-equipment | 主な設備 | 167 |
| 1 | grinding-coolant | c-spec | 導入の打ち合わせで決めること | 324 |
| 1 | guideways |  | ほかのガイド | 209 |
| 1 | history-industry | h-mother | マザーマシンとは | 172 |
| 1 | history-industry | h-stats | 業界統計の読み方 | 331 |
| 1 | hybrid-am |  | ほかのガイド | 324 |
| 1 | hydraulics | y-air | 空圧（エア）の質 | 218 |
| 1 | hydraulics | y-energy | 省エネ | 147 |
| 1 | industrial-robots |  | ほかのガイド | 409 |
| 1 | installation | i-law | 法令と規格 | 377 |
| 1 | installation |  | ほかのガイド | 356 |
| 1 | line-planning | l-site | 据付とユーティリティ | 207 |
| 1 | machine-data | d-steps | 進め方 | 177 |
| 1 | machine-data |  | ほかのガイド | 406 |
| 1 | machine-selection | sn-check | 機種を決めた後に確かめること | 178 |
| 1 | maintenance-basics | m-hyd | 油圧・空圧ユニット | 237 |
| 1 | maintenance-standards |  | ほかのガイド | 718 |
| 1 | material-a6061 | m-parts | A6061（またはその仲間）でつくる部品 | 406 |
| 1 | material-adc12 | m-parts | ADC12（またはその仲間）でつくる部品 | 407 |
| 1 | material-c3604 | m-how | C3604の削り方のポイント | 190 |
| 1 | material-cast-iron | m-how | 鋳鉄の削り方のポイント | 240 |
| 1 | material-scm415 | m-how | SCM415・SCM420の削り方のポイント | 269 |
| 1 | material-scm435 | m-how | SCM435の削り方のポイント | 207 |
| 1 | meeting-cylindrical-grinder |  | ほかのガイド | 355 |
| 1 | meeting-gear-machines |  | ほかのガイド | 355 |
| 1 | meeting-lathe |  | ほかのガイド | 381 |
| 1 | meeting-machine-renewal |  | ほかのガイド | 355 |
| 1 | meeting-machining-center |  | ほかのガイド | 355 |
| 1 | meeting-vertical-lathe |  | ほかのガイド | 355 |
| 1 | nc-programming | n-skill | 技能検定との関係 | 146 |
| 1 | nc-vs-conventional |  | 汎用機が今も使われる理由 | 222 |
| 1 | nc-vs-conventional |  | 選び分けの目安 | 214 |
| 1 | physical-ai-trends | t-ask | AI をうたう製品で確かめること | 155 |
| 1 | press-machines | p-safety | プレスの安全 | 287 |
| 1 | quote-estimator |  | ほかのガイド | 383 |
| 1 | robot-safety | s-measures | 対策の部品 | 170 |
| 1 | robot-safety |  | ほかのガイド | 410 |
| 1 | safety | s-law | 法令と規格の体系 | 362 |
| 1 | safety | s-export | 輸出管理 | 243 |
| 1 | sales-qa |  | ほかのガイド | 394 |
| 1 | scan-to-cad | c-map | カラーマップの読み方 | 160 |
| 1 | shearing | s-fb | ファインブランキング（精密打抜き） | 145 |
| 1 | spec-lathe-grinder |  | ほかのガイド | 356 |
| 1 | spec-machining-center |  | ほかのガイド | 356 |
| 1 | spindle-interfaces | i-choose | 選び方 | 174 |
| 1 | stock-grip |  | ほかのガイド | 308 |
| 1 | taper-angles |  | ほかのガイド | 356 |
| 1 | tool-presetter | p-what | プリセッタとは | 151 |
| 1 | used-machines | u-law | 法令と安全 | 365 |
| 1 | used-machines |  | ほかのガイド | 324 |
| 1 | workpiece-feasibility |  | ほかのガイド | 382 |
| 0 | accuracy-testing | a-unc | 測った値の合否をどう判定するか | 409 |
| 0 | cam-toolpaths | c-tol | 公差・点の間隔・スムージング | 145 |
| 0 | cam-toolpaths |  | ほかのガイド | 274 |
| 0 | careers |  | ほかのガイド | 330 |
| 0 | conventional-machines |  | ほかのガイド | 342 |
| 0 | cutting-conditions |  | ほかのガイド | 289 |
| 0 | cutting-tools | t-coat | コーティング | 238 |
| 0 | cutting-tools |  | ほかのガイド | 284 |
| 0 | deep-drawing | parts | 絞りを使う部品 | 340 |
| 0 | defects-coolant | c-rot | 腐敗・におい・泡 | 275 |
| 0 | defects-coolant | c-rust | さび・手荒れ | 224 |
| 0 | defects-measurement | me-tool | 測定器と測り方 | 602 |
| 0 | drawing-cost | dc-va | 商社・営業の価値が出る所 | 198 |
| 0 | fa-components | fa-safety | 安全：どう止めるか | 161 |
| 0 | fa-components | fa-maint | 止めないための保全 | 157 |
| 0 | fits-tolerances | ft-shop | 加工と測定で気を付けること | 323 |
| 0 | forging-types | parts | 鍛造を使う部品 | 365 |
| 0 | gear-measurement |  | ほかのガイド | 275 |
| 0 | grinding-conditions |  | ほかのガイド | 143 |
| 0 | grinding-coolant |  | ほかのガイド | 220 |
| 0 | hardness-conversion | hd-measure | 測るときの注意 | 202 |
| 0 | hardness-conversion |  | ほかのガイド | 375 |
| 0 | history-industry |  | ほかのガイド | 344 |
| 0 | hobbing |  | ほかのガイド | 275 |
| 0 | hybrid-am | h-safe | 粉末の扱いと安全 | 212 |
| 0 | hydraulics |  | ほかのガイド | 241 |
| 0 | industrial-robots | r-stats | 数字で見るロボット | 254 |
| 0 | installation | i-level | レベル出しと再調整 | 176 |
| 0 | learning-path | lp-next | その先へ | 166 |
| 0 | learning-path |  | ほかのガイド | 314 |
| 0 | line-planning | l-launch | 量産立上げの日程 | 278 |
| 0 | line-planning | l-energy | 消費電力も仕様に入れる | 190 |
| 0 | machine-selection |  | ほかのガイド | 320 |
| 0 | machine-tool-makers |  | ほかのガイド | 329 |
| 0 | maintenance-basics | m-feed | ボールねじ・リニアガイドの潤滑 | 211 |
| 0 | maintenance-basics | m-elec | 電気・NCの保全 | 300 |
| 0 | maintenance-basics |  | ほかのガイド | 239 |
| 0 | maintenance-standards | m-why | なぜ保全部隊は細かく指定するのか | 258 |
| 0 | maintenance-standards | m-tips | うまく進めるコツ | 368 |
| 0 | market-trends |  | ほかのガイド | 330 |
| 0 | material-a5052 |  | ほかのガイド | 375 |
| 0 | material-a6061 |  | ほかのガイド | 375 |
| 0 | material-a7075 | m-how | A7075の削り方のポイント | 157 |
| 0 | material-a7075 |  | ほかのガイド | 375 |
| 0 | material-adc12 |  | ほかのガイド | 375 |
| 0 | material-c3604 |  | ほかのガイド | 375 |
| 0 | material-cast-iron |  | ほかのガイド | 375 |
| 0 | material-inconel718 | m-how | インコネル718の削り方のポイント | 270 |
| 0 | material-inconel718 |  | ほかのガイド | 375 |
| 0 | material-plastics |  | ほかのガイド | 375 |
| 0 | material-s45c |  | ほかのガイド | 375 |
| 0 | material-scm415 |  | ほかのガイド | 359 |
| 0 | material-scm435 |  | ほかのガイド | 371 |
| 0 | material-skd11 |  | ほかのガイド | 375 |
| 0 | material-skd61 | m-how | SKD61の削り方のポイント | 172 |
| 0 | material-skd61 |  | ほかのガイド | 375 |
| 0 | material-ss400 |  | ほかのガイド | 373 |
| 0 | material-suj2 |  | ほかのガイド | 375 |
| 0 | material-sus303 | m-parts | SUS303（またはその仲間）でつくる部品 | 778 |
| 0 | material-sus303 |  | ほかのガイド | 375 |
| 0 | material-sus304 | m-how | SUS304の削り方のポイント | 266 |
| 0 | material-sus304 | m-parts | SUS304（またはその仲間）でつくる部品 | 778 |
| 0 | material-sus304 |  | ほかのガイド | 375 |
| 0 | material-sus316 | m-parts | SUS316・SUS316L（またはその仲間）でつくる部品 | 786 |
| 0 | material-sus316 |  | ほかのガイド | 375 |
| 0 | material-sus440c | m-parts | SUS440C（またはその仲間）でつくる部品 | 779 |
| 0 | material-sus440c |  | ほかのガイド | 375 |
| 0 | material-ti64 | m-parts | Ti-6Al-4V（またはその仲間）でつくる部品 | 502 |
| 0 | material-ti64 |  | ほかのガイド | 375 |
| 0 | meeting-internal-grinder |  | ほかのガイド | 363 |
| 0 | nc-programming |  | ほかのガイド | 274 |
| 0 | other-machine-tools |  | ほかのガイド | 319 |
| 0 | physical-ai-trends |  | ほかのガイド | 402 |
| 0 | press-machines | parts | プレスを使う部品 | 349 |
| 0 | safety | s-ra | リスクアセスメントの3ステップ | 219 |
| 0 | safety | s-fs | 機能安全：安全装置の信頼性 | 322 |
| 0 | safety | s-robot | ロボットセル | 239 |
| 0 | safety | s-global | 海外の規格 | 229 |
| 0 | safety |  | ほかのガイド | 239 |
| 0 | setup-reduction | s-measure | 動画で測って分ける | 143 |
| 0 | setup-reduction | s-effect | 効果の計算 | 183 |
| 0 | spindle-interfaces |  | ほかのガイド | 273 |
| 0 | threads-tap-drill |  | ほかのガイド | 273 |
| 0 | tool-holders |  | ほかのガイド | 265 |
| 0 | tool-management | m-nc | NCの寿命管理と予備工具 | 178 |
| 0 | tool-management |  | ほかのガイド | 275 |
| 0 | tool-presetter | p-spec | 選ぶときに決めること | 197 |
| 0 | tool-presetter |  | ほかのガイド | 283 |
| 0 | ultra-precision | p-env | 温度・振動・空気の管理 | 195 |
| 0 | unattended-accuracy | a-cmm | 機械の中の値と、測定機の値を突き合わせる | 237 |
| 0 | unattended-maintenance | u-supply | 足す作業を、人から離す | 150 |
| 0 | unattended-maintenance | u-check | 帰る前の10項目 | 142 |
| 0 | unattended-maintenance |  | ほかのガイド | 215 |
| 0 | vertical-vs-horizontal-mc |  | ほかのガイド | 159 |
| 0 | work-materials |  | ほかのガイド | 373 |
