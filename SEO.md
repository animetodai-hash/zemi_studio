# アニガる！のSEO運用

正規URL: https://animetodai-hash.github.io/zemi_studio/animezemi/anigaru.html

## Google Search Console

既存のトップページの所有権確認metaと2つのGoogle確認用HTMLは維持しています。アカウント内の所有権や送信状態はコードからは確認できません。

1. https://search.google.com/search-console/ でURLプレフィックス `https://animetodai-hash.github.io/zemi_studio/` のプロパティを選択（未登録なら追加）。既存の確認方法で所有権を確認します。
2. 「サイトマップ」で `https://animetodai-hash.github.io/zemi_studio/sitemap.xml` を送信します。
3. 正規URLを「URL検査」→「公開URLをテスト」で確認し、インデックス登録をリクエストします。トップページも確認します。
4. https://search.google.com/test/rich-results でEventを確認します。会場は予定のため、未掲載の住所・開始時刻・出演者・販売状況は構造化データにも創作していません。住所など確定情報を本文に掲載したらJSON-LDにも反映してください。
5. 数日〜数週間後にページのインデックス登録状況と検索パフォーマンスを確認します。検索表示・順位・リッチリザルトは保証されません。

## クロールとサイトマップ

GitHub Pagesのプロジェクトサイトでは `/zemi_studio/robots.txt` はホスト直下ではないため、Googleのrobots.txtとして適用されません。対象は `https://animetodai-hash.github.io/robots.txt` です。ホスト側で管理する場合は別リポジトリ `animetodai-hash.github.io` に配置し、このサイトのSitemap行を追加してください。本リポジトリだけでホスト全体の設定は変更しません。robots.txtが404の場合は通常クロール可能です。

`python3 generate_sitemap.py` は実行ディレクトリに依存せず、Git管理下のHTMLのみを列挙します。空ページ、確認用HTML、noindex、他URLをcanonicalに指定したページは除外します。lastmodはページごとのGitコミット日時で、未コミット変更があるページは省略します。mainのActionsは履歴全体を取得して再生成します。生成だけで更新日時が変わることはありません。

## イベント更新時

日付・会場・参加費を変更したら、本文とEvent JSON-LDを同時更新してください。申込終了・中止・延期の際は本文、申込リンク、構造化データを実際の状態に合わせます。OGP画像は既存のメインビジュアルを使用しています。

参考:
- https://developers.google.com/search/docs/appearance/structured-data/event
- https://developers.google.com/crawling/docs/robots-txt/create-robots-txt
- https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap

## 検査で確認した既存事項

`nanafusa/work.html` は空ファイルです。内容を創作せずそのまま保持し、サイトマップから除外しました。作品一覧の内容は別途用意する必要があります。ホスト直下のrobots.txtは検査時HTTP 404で、クロール拒否はありません。Search Consoleは未ログインのため、送信・URL検査は未実施です。
