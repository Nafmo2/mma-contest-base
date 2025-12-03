# MMA Contest 作問リポジトリテンプレート

このリポジトリは、yukicoderでの競技プログラミングコンテストの作問を効率化するためのテンプレートです。

## チュートリアル

- 作問者向け Quickstart => [docs/quickstart.md](./docs/quickstart.md)
- リポジトリを運用する人向け => [docs/admin.md](./docs/admin.md)
- Docker の使い方 => [docs/docker.md](./docs/docker.md)
- Rimeの使い方 => [docs/rime.md](./docs/rime.md)
- statements-managerの使い方 => [docs/statements-manager.md](./docs/statements-manager.md)
- Git/GitHubの使い方 => [docs/git.md](./docs/git.md)

## 対応していること
- Rime の自動実行
  - 入出力生成/検証・想定解/想定誤答の確認が可能
- Markdown で書かれた問題文に対する textlint で自動検知 & 修正
  - 半角全角の隣接にはスペースを開ける
  - 全角ピリオドカンマを使わない（、。に置き換える）
  - その他細かいルールは `.textlintrc` を参照
- 問題文に関する校閲・HTMLのLint
   - 一部対応しています
   - 「問題」「制約」「入力」「出力」の流れで書かれているか
   - タイトルのみで `<h2>` を使っているか
   - `<code></code>` や `\(\)` や `$$` の前後で空白を入れているか
- 入力のファイルが `*.in` であることの確認
   - `/\d+[_].*\.in/` しか許さないようにしました
      - つまり、`00_example.in` とか `01_sample_00.in` みたいにしないと怒られます

## 対応していないこと

- C/C++/Ruby/Python以外の言語でのジャッジ
   - 希望があれば追加できます（多分）
- Python3.6系サポート（なんかエラー言われたので3.8にしました）
- GitHub Actions をたっっっくさん実行する
   - Private リポジトリにするので、あまりに酷使すると使えなくなります
   - https://docs.github.com/ja/billing/managing-billing-for-github-actions/about-billing-for-github-actions
   - 一回のテストで5分消費するとしても400回は耐えるので、よほどのことが無い限り大丈夫だとは思います
   - 万が一超えた場合も勝手には課金されないらしいです

## References
このリポジトリは，東京農工大学マイクロコンピュータークラブが運営したコンテストのリポジトリをベースに作成しました．
- [tuatpc-2025-spring](https://github.com/tuatmcc/tuatpc-2025-spring)
- [sakumon-image](https://github.com/tuatmcc/sakumon-image)

以下のリポジトリを利用しています．
- [rime](https://github.com/icpc-jag/rime)
- [statements-manager](https://github.com/tsutaj/statements-manager)
- [testlib_for_yukicoder](https://github.com/riantkb/testlib_for_yukicoder)
- [yukicoder-md](https://github.com/koyumeishi/yukicoder-md/activity)


