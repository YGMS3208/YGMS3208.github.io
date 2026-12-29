# tools — サイトの生成スクリプト

サイト（このリポジトリのルート以下の HTML・sitemap・検索インデックスなど）は、ここにあるスクリプトで生成している。
基準コミット `5ca5a0e` の状態に戻してから、上から順に手を加えていく方式。**同じ入力なら毎回同じ出力になる。**

## 実行

```bash
pip install fonttools brotli budoux   # 初回だけ
bash tools/pipeline.sh
```

実行すると、`tools/` と `CLAUDE.md` 以外の生成物は直前のコミットの状態にいったん戻されてから作り直される。
サイトの HTML を手で直しても次の実行で消えるので、**変更は必ずここのスクリプトかデータに入れる**こと。

## ファイル

| ファイル | 役割 |
|---|---|
| `pipeline.sh` | 全体の実行順 |
| `build.py` | 基準コミットへのリセット、デザイン層（`atlas.css`）と動き（`atlas.js`）の適用、明朝体サブセットの生成、トップページ |
| `atlas.css` / `atlas.js` | 全ページ共通のデザインと動き。動きのルールは `CLAUDE.md` の表を参照 |
| `practice.py` + `practice_data.py` + `qa_data.py` | 工作機械ページの「仕様打ち合わせ」「使用方法」「気を付けること」「想定問答」 |
| `products.py` + `products_data.py` | 機械要素・金型の業界、部品・工程・設備ページ、メニュー、検索、sitemap、llms.txt |
| `industries.py` + `industries_data.py` + `industries_more.py` + `drawings_ind.py` | 航空機・建設機械・鉄道・医療機器・ロボット・半導体製造装置の業界・系統・部品・工程ページと、件数・メニュー・逆リンク・検索などの更新 |
| `mt_hub.py` | 工作機械のハブ：短い答え・18機種の一覧表・よくある質問 |
| `ilu_check.py` | 図の水準の点検（図形の数・輪郭線・文字・大きさ・未定義クラス）。満たさなければパイプラインを止める。`/_preview_ilu.html` で元の図と並べて見る |
| `gx2d.py` + `figs_a.py`〜`figs_c.py` + `figdefs.py` + `fig_audit.py` | ガイドの説明図（2D）：`gx2d.py` が部品（鋼の軸・砥石・刃物・断面・寸法・引出線）とグラデーション、`figs_*.py` が節ごとの図（`handbook.py` が節に入れる）、`figdefs.py` が説明図のあるページにグラデーションを入れ、`fig_audit.py` がまだ文字だけの節を `figure-report.md` に出す。`python3 tools/gx2d.py` で `/_preview_fig.html` |
| `gtk.py` + `gterms_a.py`〜`gterms_g.py` | 用語辞典の説明図（370語に1つずつ）：`gtk.py` が `gx2d.py` に足した部品（機械の全体図・軸受・歯車・ラック・引出線）、`gterms_*.py` が分野ごとの `FIG[用語の id]`。`glossary.py` が用語ページと一覧（`fig.json` を後読み）に入れる。`python3 tools/gx2d.py gl:[id]` で `/_preview_fig.html` |
| `drawings.py` + `iso.py` | 新しい部品・設備の等角図（SVG）を描くライブラリと図 |
| `gear_guide.py` | 歯車の解説ページ |
| `guides.py` | ガイド（トルク線図、干渉図、案内面、クーラント、保全基準）とフィジカルAIのページ |
| `glossary.py` + `glossary_data.py`（＋`glossary_more.py`・`glossary_fa.py`） | 用語辞典（FA部品・塑性加工を含む12の分類）、用語ページ、本文中の用語リンク |
| `m3d.py` + `m3d/` | 3D ビュー。`m3d/src.js`（シーン）を `m3d/build.sh` で `m3d/m3d.bundle.js` にビルドしてコミットする（Node と `npm install` が必要なのはこのときだけ）。`m3d.py` がバンドルを `/assets` へ置き、`PAGES` のページに図を入れる。工作機械は `src.js` の `MACHINES`（機種ごとの組み立て）と `m3d.py` の `MACHINE_TEXT` |
| `handbook.py` + `handbook_a〜q.py` + `handbook_lib.py` | 実務ハンドブック95ページ（`handbook_q.py` は選定ナビ）（7分野）、学びの順路、困りごとから探す、トップ・ハブ・機種ページからのリンク |
| `searchx.py` | 検索の索引に用語の別名・読み・英語名を入れる |
| `og/export.py` + `og/make_cards.js` + `ogmeta.py` | 用語・ハンドブックの共有画像。画像は `og/make_cards.js`（Playwright が必要）で `tools/og/img/` につくって保存し、`ogmeta.py` が `/og` に写してページに設定する |
| `social.py` | 公式X（@kotei_zukan）：フッター、`twitter:site`、`sameAs`、「この図鑑について」、`llms.txt` |
| `navmenu.py` | メニューとトップに「工作機械の選定ナビ」へのリンクを足す（`<main>` の外なので更新日は変わらない） |
| `profile.py` | 運営者の紹介（工作機械に携わる人間）と図鑑の説明：「この図鑑について」、トップの導入、全ページの Person・WebSite の構造化データ |
| `making.py` | 「この図鑑の作り方」（`/making/`）：運営者のnote（AIへの指示と手順）の紹介。共通の `.lp-*`、画面の写真は `tools/making/`、noteのURLは `NOTE_URL` |
| `callouts.py` + `callout_parts.json` | 構造図の番号ごとに、指す部品（分解の部品番号）を固定する。部品番号は図を `class="el"` で区切った順（0 始まり）。最初の部品に引出線の点が付いて動く |
| `seo_boost.py` | 検索：1つの話題に1ページ（用語と詳しいページの重複をまとめる）、用語ページの使われ方の文、FAQPage、短い説明文の補い、フォントの先読みと app.js の後読み |
| `geo.py` | AI検索・LLM向け：robots.txt（AIクローラーの方針）、各ページの Markdown 版と alternate リンク、Article の構造化データ（作成者・日付・ライセンス）、用語の DefinedTermSet、`data/atlas.json` と Dataset、llms.txt の案内と llms-full.txt、「この図鑑について」の引用とAI利用（`geo.py pre`） |
| `typeset.py` | 見出しを文節で折り返す（`<wbr>`）。「主題：内容」の題を2行に分ける。点検の直前に実行 |
| `seo_audit.py` | 全ページの SEO 点検 → `seo-report.md`（エラー0件で公開） |
| `gsc_opportunities.py` | Search Console の書き出し（`tools/gsc/`）から、1ページ目に近い検索語・クリックされない検索語・答えるページがない検索語を `gsc-report.md` に一覧にする（月1回） |
| `seo.py` | 共通 CSS の外部ファイル化、本文が変わったページだけ更新日を今日（日本時間）にする |
| `extra_chars.txt` | 明朝体サブセットに含める追加の文字（スクリプトが更新する） |
| `font/` | Zen Old Mincho（SIL Open Font License 1.1、`OFL-LICENSE.txt`） |

## ページを追加するとき

- 部品・工程・設備: `products_data.py` にデータを足す（図は `drawings.py`）。
- 工作機械の実務情報・想定問答: `practice_data.py` / `qa_data.py`。
- ガイド: `guides.py`。用語: `glossary_data.py`。
- 共通の見た目や動きを変えるとき: `atlas.css` / `atlas.js`。そのうえで `CLAUDE.md` のルール表を更新する。
- 実行後は 1440px とスマホ幅で表示を確認してから、`main` に push する。

更新日（`dateModified`・表示の「更新」・sitemap の `lastmod`）は、直前のコミットと比べて本文が変わったページだけが今日の日付になる。
日付を指定したいときは `SITE_DATE=2026-12-01 bash tools/pipeline.sh` のように実行する。
