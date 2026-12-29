# 文字だけで説明している節（図を足す候補）

`python3 tools/fig_audit.py` がガイドの各ページの h2 の節を調べ、図・表・計算ツール・3D がなく、本文が長い節を並べる。上ほど、しくみ・形・動きを説明している（図にすると分かりやすい）。図は `gx2d.py` の部品で `figs_*.py` に描き、`handbook.py` が節の最初の段落の後に入れる。

- 対象の節：343（うち、しくみ・形・動きの説明が多いもの：58）

| 優先度 | ページ | 節 | 見出し | 文字数 |
|---:|---|---|---|---:|
| 20 | defects-milling | m-size | 寸法・ 形が 出ない | 697 |
| 19 | defects-grinding | g-shape | 形・ 寸法・ 面粗さ | 606 |
| 18 | defects-turning | t-size | 寸法が 出ない・ ばらつく | 665 |
| 18 | sales-qa | q-meeting | 機械を 選ぶ ときの 言葉 | 956 |
| 16 | defects-drilling | dr-hole | 穴の 寸法・ 形 | 493 |
| 15 | bending | parts | 曲げを 使う 部品 | 455 |
| 14 | taper-angles | t-q | 「何度 振れるか 」の 意味 | 311 |
| 13 | machine-accuracy |  | 位置決め精度と 繰返し精度 | 433 |
| 12 | taper-angles | t-set | 角度の 合わせ方 | 407 |
| 12 | vertical-vs-horizontal-mc |  | 主軸の 向きが 生む 違い | 270 |
| 11 | 3-axis-vs-5-axis |  | 5軸の 「2つの 回転軸」 | 283 |
| 11 | 3-axis-vs-5-axis |  | 割出し5軸と 同時5軸 | 372 |
| 11 | accuracy-testing | a-5ax | 5軸機の 回転軸の 精度 | 294 |
| 11 | lathe-vs-machining-center |  | 回すのは ワークか 工具か | 327 |
| 10 | cutting-tools | t-holder | ホルダと 振れ | 220 |
| 10 | grinding-conditions | g-burn | 研削焼けの 検査と 管理 | 413 |
| 10 | machine-accuracy |  | 幾何精度と 円運動精度 | 388 |
| 9 | cam-toolpaths | c-flow | CAMの 流れ | 227 |
| 9 | cam-toolpaths | c-5ax | 5軸の 工具姿勢 | 187 |
| 9 | conventional-machines | v-mill | フライス盤 | 293 |
| 9 | gear-measurement | t-steps | 1個目を 合わせる 手順 | 261 |
| 9 | spec-lathe-grinder | g-int | 内研軸の 回転数の 決め方 | 340 |
| 8 | history-industry | h-trend | 技術の流れ | 548 |
| 8 | maintenance-standards | m-std | 設備規格に よく 載っている 項目 | 1073 |
| 8 | material-ss400 | m-parts | SS400 （またはその仲間 ）で つくる 部品 | 467 |
| 8 | other-forming | parts | これらの 成形を 使う 部品 | 321 |
| 8 | scan-to-cad | c-flow | データの 流れ | 170 |
| 7 | 3-axis-vs-5-axis |  | 5軸の 注意点 | 232 |
| 7 | defects-grinding | g-chatter | びびり・ 模様・ 傷 | 291 |
| 7 | defects-milling | m-chatter | びびる・ 模様が 出る | 421 |
| 7 | equipment-specification | e-template | ひな形： 10の 項目 | 601 |
| 7 | hobbing | h-next | 後の 工程から 逆に 決める | 276 |
| 7 | hybrid-am | h-why | なぜ切削と 組み合わせるのか | 184 |
| 7 | hybrid-am | h-issue | 実務の課題 | 293 |
| 7 | lathe-vs-machining-center |  | 得意な 形状と 精度 | 257 |
| 7 | material-scm435 | m-parts | SCM435 （またはその仲間 ）で つくる 部品 | 421 |
| 7 | saddle | s-rail | クロスレールとの 関係： たわみと 補正 | 290 |
| 7 | sales-qa | q-taper | テーパと 旋回 | 475 |
| 7 | sales-qa | q-grind | 研削盤 | 334 |
| 7 | sheet-metal | parts | 板金の 工程を 使う 部品 | 434 |
| 7 | ultra-precision | p-measure | 測り方 | 212 |
| 7 | vertical-vs-horizontal-mc |  | 切りくずと 精度への 影響 | 307 |
| 6 | 3-axis-vs-5-axis |  | 5軸の メリット | 392 |
| 6 | drawing-to-process | dp-order | 工程の 順番を 決める 4つの 決まり | 237 |
| 6 | drawing-to-process | dp-count | 工程の 数と、 つかみ直しの 回数 | 219 |
| 6 | installation | i-floor | 床と基礎 | 317 |
| 6 | lathe-vs-machining-center |  | 自動車部品での 使い分け | 321 |
| 6 | material-s45c | m-parts | S45C （またはその仲間 ）で つくる 部品 | 651 |
| 6 | meeting-gear-machines | g-grade | 精度等級と、 研削が 要るか | 187 |
| 6 | rolling-extrusion | parts | 圧延・ 引抜き・ 転造を 使う 部品 | 312 |
| 6 | safety | s-guard | ガードと インターロック | 409 |
| 6 | sheet-metal | sm-design | 図面を 描く ときの 注意 | 180 |
| 6 | spec-machining-center | m-stud | プルスタッドと ツールホルダ | 199 |
| 6 | spec-machining-center | m-feed | 送り・精度 | 319 |
| 6 | spindle-interfaces | i-turn | 旋削用： ポリゴンテーパと ボールロック式 | 212 |
| 6 | spindle-torque-chart |  | ほかの ガイド | 622 |
| 6 | used-machines | u-visit | 立会いで 確かめる 方法 | 300 |
| 6 | vertical-vs-horizontal-mc |  | 導入費用と 設置条件 | 260 |
| 5 | 3-axis-vs-5-axis |  | 選び分けの 目安 | 219 |
| 5 | cutting-conditions | c-chatter | びびりを 避ける | 351 |
| 5 | defects-coolant | c-chips | 切りくずと フィルタ | 429 |
| 5 | defects-turning | t-chatter | びびる・ 切りくずが 絡む・ 工具が すぐ 傷む | 596 |
| 5 | grinding-coolant | c-nozzle | ノズル： 届かなければ 意味が ない | 185 |
| 5 | guideways | g-damping | なぜ 「減衰 」が 大事なのか | 204 |
| 5 | interference-diagram | i-5axis | 5軸・ 複合加工機は さらに 慎重に | 266 |
| 5 | interference-diagram |  | ほかの ガイド | 1227 |
| 5 | material-adc12 | m-how | ADC12の 削り方の ポイント | 194 |
| 5 | material-ss400 | m-how | SS400の 削り方の ポイント | 210 |
| 5 | material-suj2 | m-parts | SUJ2 （またはその仲間 ）で つくる 部品 | 362 |
| 5 | nc-vs-conventional |  | NC工作機械を 使う ために 必要な こと | 291 |
| 5 | rigidity-thermal | r-feed | 送り系の 選び方の 数字 | 278 |
| 5 | sales-qa | q-lathe | 旋盤 | 564 |
| 5 | tool-management | m-room | 工具室と 在庫 | 209 |
| 5 | vertical-vs-horizontal-mc |  | 自動化との 相性 | 283 |
| 5 | vertical-vs-horizontal-mc |  | 選び分けの 目安 | 253 |
| 4 | automation-planning | p-steps | 進め方 （SIer と一緒に） | 308 |
| 4 | careers | cr-learn | 学び方の 順番 | 281 |
| 4 | conventional-machines | v-safe | 汎用機の 安全 | 461 |
| 4 | cutting-conditions | c-order | 条件を 決める 順番 | 365 |
| 4 | deep-drawing |  | ほかの ガイド | 375 |
| 4 | defects-grinding | g-burn | 焼け・割れ | 330 |
| 4 | defects-milling | m-tool | 工具が 折れる・ すぐ 傷む・ バリ | 410 |
| 4 | forming-basics |  | ほかの ガイド | 368 |
| 4 | gdt | g-why | なぜ 幾 何公差が 要るのか | 185 |
| 4 | guideways | g-maint | 保全の 現場で 見るところ | 458 |
| 4 | industrial-robots | r-vision | 画像と教示 | 227 |
| 4 | installation | i-move | 搬入 | 224 |
| 4 | lathe-vs-machining-center |  | 選び分けの 目安 | 226 |
| 4 | machine-accuracy |  | カタログ値と 加工精度が 違う 理由 | 312 |
| 4 | machine-accuracy |  | 選び分けの 目安 | 239 |
| 4 | material-a5052 | m-how | A5052の 削り方の ポイント | 215 |
| 4 | material-cast-iron | m-parts | 鋳鉄 （またはその仲間 ）で つくる 部品 | 635 |
| 4 | material-suj2 | m-how | SUJ2の 削り方の ポイント | 231 |
| 4 | material-ti64 | m-how | Ti-6Al-4Vの 削り方の ポイント | 250 |
| 4 | nc-programming | n-check | 動かす前の 確かめ方 | 343 |
| 4 | nc-programming | n-cam | CAM・ ポストプロセッサと マクロ | 202 |
| 4 | press-machines |  | ほかの ガイド | 348 |
| 4 | safety | s-grind | 研削盤・ レーザ加工機の 決まり | 231 |
| 4 | sales-qa | q-inst | 据付けと 輸出 | 477 |
| 4 | shearing |  | ほかの ガイド | 359 |
| 4 | spindle-interfaces | i-care | 保全 | 234 |
| 4 | spindle-torque-chart | t-example | 例題： この 正面フライスは 削れるか | 453 |
| 4 | spindle-torque-chart | t-check | 機械を 選ぶ ときに 見る ところ | 358 |
| 4 | stock-grip | g-plate | 機械と バイスの 間の 板を つくる とき | 146 |
| 4 | tool-holders | h-care | 組付けと 清掃の 手順 | 291 |
| 4 | workholding | w-hyd | 油圧・ 空圧の 治具と 着座確認 | 210 |
| 3 | 3d-scanner | s-spec | 精度の 数字の 読み方 | 264 |
| 3 | defects-coolant |  | ほかの ガイド | 391 |
| 3 | defects-measurement |  | ほかの ガイド | 397 |
| 3 | defects-milling |  | ほかの ガイド | 395 |
| 3 | defects-turning | t-special | 薄肉・ねじ | 438 |
| 3 | defects-turning |  | ほかの ガイド | 401 |
| 3 | drawing-basics | d-steps | 図面を 読む 5つの 手順 | 235 |
| 3 | fits-tolerances |  | ほかの ガイド | 322 |
| 3 | hydraulics | y-pressure | チャックの 圧力と 把握力 | 195 |
| 3 | material-c3604 | m-parts | C3604 （またはその仲間 ）で つくる 部品 | 448 |
| 3 | material-inconel718 | m-parts | インコネル718 （またはその仲間 ）で つくる 部品 | 732 |
| 3 | material-plastics | m-how | エンジニアリング プラスチックの 削り方の ポイント | 224 |
| 3 | material-plastics | m-parts | エンジニアリング プラスチック （またはその仲間 ）で つくる 部品 | 571 |
| 3 | material-skd11 | m-how | SKD11の 削り方の ポイント | 250 |
| 3 | material-sus303 | m-how | SUS303の 削り方の ポイント | 146 |
| 3 | meeting-internal-grinder | i-small | 小さい 物と 大きい 物の 幅が 広いとき | 245 |
| 3 | nc-programming | n-alarm | 原点復帰・ アラームと、 途中からの 再開 | 291 |
| 3 | nc-vs-conventional |  | 動かし方の 違い | 338 |
| 3 | rigidity-thermal | r-dynamic | 動剛性と 減衰 | 213 |
| 3 | rigidity-thermal | r-budget | 誤差を 積み上げる （誤差 バジェット） | 213 |
| 3 | rigidity-thermal |  | ほかの ガイド | 354 |
| 3 | sales-qa | q-mc | マシニングセンタ | 524 |
| 3 | scan-to-cad | c-reverse | リバース エンジニアリング | 184 |
| 3 | setup-reduction | s-adjust | 調整を なくす | 176 |
| 3 | surface-roughness |  | ほかの ガイド | 319 |
| 3 | tool-management | m-cost | 1個あたりの 工具費 | 157 |
| 3 | trouble-finder |  | ほかの ガイド | 393 |
| 2 | 3-axis-vs-5-axis |  | ほかの ガイド | 159 |
| 2 | 3d-scanner |  | ほかの ガイド | 327 |
| 2 | accuracy-testing |  | ほかの ガイド | 338 |
| 2 | bending |  | ほかの ガイド | 373 |
| 2 | defects-drilling | dr-break | ドリル・ タップが 折れる | 487 |
| 2 | defects-drilling | dr-finish | 面・バリ | 361 |
| 2 | defects-drilling |  | ほかの ガイド | 386 |
| 2 | drawing-cost |  | ほかの ガイド | 351 |
| 2 | drawing-dimensions |  | ほかの ガイド | 351 |
| 2 | drawing-inquiry |  | ほかの ガイド | 348 |
| 2 | drawing-surface-material |  | ほかの ガイド | 359 |
| 2 | five-axis-utilization |  | ほかの ガイド | 291 |
| 2 | forging-types |  | ほかの ガイド | 368 |
| 2 | gdt | g-indep | 独立の 原則と 包絡の 条件 | 228 |
| 2 | gdt |  | ほかの ガイド | 327 |
| 2 | grinding-coolant | c-temp | 温度管理： 寸法が 合わない 原因の 多く | 161 |
| 2 | hybrid-am | h-judge | 導入を 考える とき | 142 |
| 2 | lathe-vs-machining-center |  | 中間に ある 機械 | 277 |
| 2 | lathe-vs-machining-center |  | ほかの ガイド | 161 |
| 2 | line-planning | l-spec | 購入仕様書に 書く こと | 261 |
| 2 | line-planning |  | ほかの ガイド | 315 |
| 2 | machine-accuracy |  | ほかの ガイド | 165 |
| 2 | maintenance-basics | m-spindle | 主軸の保全 | 270 |
| 2 | material-a5052 | m-parts | A5052 （またはその仲間 ）で つくる 部品 | 596 |
| 2 | material-a6061 | m-how | A6061の 削り方の ポイント | 229 |
| 2 | material-a7075 | m-parts | A7075 （またはその仲間 ）で つくる 部品 | 596 |
| 2 | material-s45c | m-how | S45Cの 削り方の ポイント | 271 |
| 2 | material-scm415 | m-parts | SCM415・ SCM420 （またはその仲間 ）で つくる 部品 | 608 |
| 2 | material-skd11 | m-parts | SKD11 （またはその仲間 ）で つくる 部品 | 207 |
| 2 | material-sus316 | m-how | SUS316・ SUS316Lの 削り方の ポイント | 153 |
| 2 | meeting-machine-renewal | r-bed | 新しい 機械を 比べる 2： 本体 | 212 |
| 2 | nc-vs-conventional |  | NCで 何が できるようになったか | 291 |
| 2 | nc-vs-conventional |  | ほかの ガイド | 159 |
| 2 | other-forming |  | ほかの ガイド | 368 |
| 2 | physical-ai-trends | t-where | 工作機械の まわりで 効く 順番 | 154 |
| 2 | robot-safety | s-check | 導入の ときの 確認項目 | 190 |
| 2 | rolling-extrusion |  | ほかの ガイド | 368 |
| 2 | saddle |  | ほかの ガイド | 341 |
| 2 | scan-to-cad |  | ほかの ガイド | 327 |
| 2 | setup-reduction |  | ほかの ガイド | 314 |
| 2 | shearing | parts | 打抜きを 使う 部品 | 377 |
| 2 | sheet-metal |  | ほかの ガイド | 368 |
| 2 | surface-roughness | sr-measure | 測り方と 気を 付ける こと | 381 |
| 2 | tool-holders | h-torque | 伝達トルクと 把持力 | 269 |
| 2 | tool-presetter | p-care | 気を 付ける こと | 263 |
| 2 | ultra-precision | p-what | 何を つくる 機械か | 177 |
| 2 | ultra-precision |  | ほかの ガイド | 327 |
| 2 | unattended-accuracy | a-macro | 測定の プログラムを、 長く 使えるように する | 169 |
| 2 | unattended-accuracy |  | ほかの ガイド | 326 |
| 2 | workholding |  | ほかの ガイド | 309 |
| 2 | workpiece-feasibility | f-match | 機械の 制約と 照らす | 229 |
| 1 | 3d-scanner | s-prep | マーカと スプレー | 168 |
| 1 | automation-planning |  | ほかの ガイド | 402 |
| 1 | coolant-mql | k-safe | ミスト・ 火災・ 皮膚 | 167 |
| 1 | defects-grinding |  | ほかの ガイド | 403 |
| 1 | defects-measurement | me-temp | 温度に よる 違い | 289 |
| 1 | defects-turning | t-surface | 面粗さが 出ない・ 面が むしれる | 553 |
| 1 | drawing-basics |  | ほかの ガイド | 354 |
| 1 | drawing-inquiry | di-why | 問い合わせが 遅くなるのは、 どこか | 225 |
| 1 | drawing-to-process |  | ほかの ガイド | 354 |
| 1 | equipment-specification | e-accept | 検収の 決め方を、 発注の 前に 書く | 174 |
| 1 | equipment-specification |  | ほかの ガイド | 356 |
| 1 | fa-components |  | ほかの ガイド | 418 |
| 1 | forming-basics | f-equipment | 主な設備 | 167 |
| 1 | grinding-coolant | c-spec | 導入の 打ち合わせで 決める こと | 324 |
| 1 | guideways |  | ほかの ガイド | 209 |
| 1 | history-industry | h-mother | マザーマシンとは | 172 |
| 1 | history-industry | h-stats | 業界統計の 読み方 | 331 |
| 1 | hybrid-am |  | ほかの ガイド | 324 |
| 1 | hydraulics | y-air | 空圧 （エア ）の 質 | 218 |
| 1 | hydraulics | y-energy | 省エネ | 147 |
| 1 | industrial-robots |  | ほかの ガイド | 409 |
| 1 | installation | i-law | 法令と規格 | 377 |
| 1 | installation |  | ほかの ガイド | 356 |
| 1 | line-planning | l-site | 据付と ユーティリティ | 207 |
| 1 | machine-data | d-steps | 進め方 | 177 |
| 1 | machine-data |  | ほかの ガイド | 406 |
| 1 | machine-selection | sn-check | 機種を 決めた 後に 確かめる こと | 178 |
| 1 | maintenance-basics | m-hyd | 油圧・ 空圧ユニット | 237 |
| 1 | maintenance-standards |  | ほかの ガイド | 718 |
| 1 | material-a6061 | m-parts | A6061 （またはその仲間 ）で つくる 部品 | 406 |
| 1 | material-adc12 | m-parts | ADC12 （またはその仲間 ）で つくる 部品 | 407 |
| 1 | material-c3604 | m-how | C3604の 削り方の ポイント | 190 |
| 1 | material-cast-iron | m-how | 鋳鉄の 削り方の ポイント | 240 |
| 1 | material-scm415 | m-how | SCM415・ SCM420の 削り方の ポイント | 269 |
| 1 | material-scm435 | m-how | SCM435の 削り方の ポイント | 207 |
| 1 | meeting-cylindrical-grinder |  | ほかの ガイド | 355 |
| 1 | meeting-gear-machines |  | ほかの ガイド | 355 |
| 1 | meeting-lathe |  | ほかの ガイド | 381 |
| 1 | meeting-machine-renewal |  | ほかの ガイド | 355 |
| 1 | meeting-machining-center |  | ほかの ガイド | 355 |
| 1 | meeting-vertical-lathe |  | ほかの ガイド | 355 |
| 1 | nc-programming | n-skill | 技能検定との 関係 | 146 |
| 1 | nc-vs-conventional |  | 汎用機が 今も 使われる 理由 | 222 |
| 1 | nc-vs-conventional |  | 選び分けの 目安 | 214 |
| 1 | physical-ai-trends | t-ask | AI を うたう 製品で 確かめる こと | 155 |
| 1 | press-machines | p-safety | プレスの 安全 | 287 |
| 1 | quote-estimator |  | ほかの ガイド | 383 |
| 1 | robot-safety | s-measures | 対策の部品 | 170 |
| 1 | robot-safety |  | ほかの ガイド | 410 |
| 1 | safety | s-law | 法令と 規格の 体系 | 362 |
| 1 | safety | s-export | 輸出管理 | 243 |
| 1 | sales-qa |  | ほかの ガイド | 394 |
| 1 | scan-to-cad | c-map | カラーマップの 読み方 | 160 |
| 1 | shearing | s-fb | ファインブランキング （精密打抜き） | 145 |
| 1 | spec-lathe-grinder |  | ほかの ガイド | 356 |
| 1 | spec-machining-center |  | ほかの ガイド | 356 |
| 1 | spindle-interfaces | i-choose | 選び方 | 174 |
| 1 | stock-grip |  | ほかの ガイド | 308 |
| 1 | taper-angles |  | ほかの ガイド | 356 |
| 1 | tool-presetter | p-what | プリセッタとは | 151 |
| 1 | used-machines | u-law | 法令と安全 | 365 |
| 1 | used-machines |  | ほかの ガイド | 324 |
| 1 | workpiece-feasibility | f-miss | よく ある 見落とし | 163 |
| 1 | workpiece-feasibility |  | ほかの ガイド | 382 |
| 0 | accuracy-testing | a-unc | 測った 値の 合否を どう 判定するか | 409 |
| 0 | cam-toolpaths | c-tol | 公差・ 点の 間隔・ スムージング | 145 |
| 0 | cam-toolpaths |  | ほかの ガイド | 274 |
| 0 | careers |  | ほかの ガイド | 330 |
| 0 | conventional-machines |  | ほかの ガイド | 342 |
| 0 | cutting-conditions |  | ほかの ガイド | 289 |
| 0 | cutting-tools | t-coat | コーティング | 238 |
| 0 | cutting-tools |  | ほかの ガイド | 284 |
| 0 | deep-drawing | parts | 絞りを 使う 部品 | 340 |
| 0 | defects-coolant | c-rot | 腐敗・ に おい・ 泡 | 275 |
| 0 | defects-coolant | c-rust | さび・ 手荒れ | 224 |
| 0 | defects-measurement | me-tool | 測定器と 測り方 | 602 |
| 0 | drawing-cost | dc-va | 商社・ 営業の 価値が 出る 所 | 198 |
| 0 | fa-components | fa-safety | 安全： どう 止めるか | 161 |
| 0 | fa-components | fa-maint | 止めないための 保全 | 157 |
| 0 | fits-tolerances | ft-shop | 加工と 測定で 気を 付ける こと | 323 |
| 0 | forging-types | parts | 鍛造を 使う 部品 | 365 |
| 0 | gear-measurement |  | ほかの ガイド | 275 |
| 0 | grinding-conditions |  | ほかの ガイド | 143 |
| 0 | grinding-coolant |  | ほかの ガイド | 220 |
| 0 | hardness-conversion | hd-measure | 測る ときの 注意 | 202 |
| 0 | hardness-conversion |  | ほかの ガイド | 375 |
| 0 | history-industry |  | ほかの ガイド | 344 |
| 0 | hobbing |  | ほかの ガイド | 275 |
| 0 | hybrid-am | h-safe | 粉末の 扱いと 安全 | 212 |
| 0 | hydraulics |  | ほかの ガイド | 241 |
| 0 | industrial-robots | r-stats | 数字で 見るロボット | 254 |
| 0 | installation | i-level | レベル出しと 再調整 | 176 |
| 0 | learning-path | lp-next | その先へ | 166 |
| 0 | learning-path |  | ほかの ガイド | 314 |
| 0 | line-planning | l-launch | 量産立上げの 日程 | 278 |
| 0 | line-planning | l-energy | 消費電力も 仕様に 入れる | 190 |
| 0 | machine-selection |  | ほかの ガイド | 320 |
| 0 | machine-tool-makers |  | ほかの ガイド | 329 |
| 0 | maintenance-basics | m-feed | ボールねじ・ リニアガイドの 潤滑 | 211 |
| 0 | maintenance-basics | m-elec | 電気・ NCの 保全 | 300 |
| 0 | maintenance-basics |  | ほかの ガイド | 239 |
| 0 | maintenance-standards | m-why | なぜ 保全部隊は 細かく 指定するのか | 258 |
| 0 | maintenance-standards | m-tips | うまく 進める コツ | 368 |
| 0 | market-trends |  | ほかの ガイド | 330 |
| 0 | material-a5052 |  | ほかの ガイド | 375 |
| 0 | material-a6061 |  | ほかの ガイド | 375 |
| 0 | material-a7075 | m-how | A7075の 削り方の ポイント | 157 |
| 0 | material-a7075 |  | ほかの ガイド | 375 |
| 0 | material-adc12 |  | ほかの ガイド | 375 |
| 0 | material-c3604 |  | ほかの ガイド | 375 |
| 0 | material-cast-iron |  | ほかの ガイド | 375 |
| 0 | material-inconel718 | m-how | インコネル718の 削り方の ポイント | 270 |
| 0 | material-inconel718 |  | ほかの ガイド | 375 |
| 0 | material-plastics |  | ほかの ガイド | 375 |
| 0 | material-s45c |  | ほかの ガイド | 375 |
| 0 | material-scm415 |  | ほかの ガイド | 359 |
| 0 | material-scm435 |  | ほかの ガイド | 371 |
| 0 | material-skd11 |  | ほかの ガイド | 375 |
| 0 | material-skd61 | m-how | SKD61の 削り方の ポイント | 172 |
| 0 | material-skd61 |  | ほかの ガイド | 375 |
| 0 | material-ss400 |  | ほかの ガイド | 373 |
| 0 | material-suj2 |  | ほかの ガイド | 375 |
| 0 | material-sus303 | m-parts | SUS303 （またはその仲間 ）で つくる 部品 | 778 |
| 0 | material-sus303 |  | ほかの ガイド | 375 |
| 0 | material-sus304 | m-how | SUS304の 削り方の ポイント | 266 |
| 0 | material-sus304 | m-parts | SUS304 （またはその仲間 ）で つくる 部品 | 778 |
| 0 | material-sus304 |  | ほかの ガイド | 375 |
| 0 | material-sus316 | m-parts | SUS316・ SUS316L （またはその仲間 ）で つくる 部品 | 786 |
| 0 | material-sus316 |  | ほかの ガイド | 375 |
| 0 | material-sus440c | m-parts | SUS440C （またはその仲間 ）で つくる 部品 | 779 |
| 0 | material-sus440c |  | ほかの ガイド | 375 |
| 0 | material-ti64 | m-parts | Ti-6Al-4V （またはその仲間 ）で つくる 部品 | 502 |
| 0 | material-ti64 |  | ほかの ガイド | 375 |
| 0 | meeting-internal-grinder |  | ほかの ガイド | 363 |
| 0 | nc-programming |  | ほかの ガイド | 274 |
| 0 | other-machine-tools |  | ほかの ガイド | 319 |
| 0 | physical-ai-trends |  | ほかの ガイド | 402 |
| 0 | press-machines | parts | プレスを 使う 部品 | 349 |
| 0 | safety | s-ra | リスクアセスメントの 3ステップ | 219 |
| 0 | safety | s-fs | 機能安全： 安全装置の 信頼性 | 322 |
| 0 | safety | s-robot | ロボットセル | 239 |
| 0 | safety | s-global | 海外の規格 | 229 |
| 0 | safety |  | ほかの ガイド | 239 |
| 0 | setup-reduction | s-measure | 動画で 測って 分ける | 143 |
| 0 | setup-reduction | s-effect | 効果の計算 | 183 |
| 0 | spindle-interfaces |  | ほかの ガイド | 273 |
| 0 | threads-tap-drill |  | ほかの ガイド | 273 |
| 0 | tool-holders |  | ほかの ガイド | 265 |
| 0 | tool-management | m-nc | NCの 寿命管理と 予備工具 | 178 |
| 0 | tool-management |  | ほかの ガイド | 275 |
| 0 | tool-presetter | p-spec | 選ぶ ときに 決める こと | 197 |
| 0 | tool-presetter |  | ほかの ガイド | 283 |
| 0 | ultra-precision | p-env | 温度・ 振動・ 空気の 管理 | 195 |
| 0 | unattended-accuracy | a-cmm | 機械の 中の 値と、 測定機の 値を 突き合わせる | 237 |
| 0 | unattended-maintenance | u-supply | 足す作業を、 人から 離す | 150 |
| 0 | unattended-maintenance | u-check | 帰る 前の 10項目 | 142 |
| 0 | unattended-maintenance |  | ほかの ガイド | 215 |
| 0 | vertical-vs-horizontal-mc |  | ほかの ガイド | 159 |
| 0 | work-materials |  | ほかの ガイド | 373 |
