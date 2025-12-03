# statements-manager の使い方

## はじめに

Rime の使い方については理解しているものとします。

説明しきれていない部分が多々あります。[ss-manager公式ドキュメント](https://docs.tsutaj.com/statements-manager/stable/index.html) を参照してください。

## 概要

競プロの作問で起こる典型ミスとして

- 問題文に記載されている制約と Generator / Validator の制約が異なっていて、実際に用いられる入力で制約違反が起こってしまう
- 問題文と Generator で用いられているサンプル入出力が異なる

というものがあります。

これらのミスを防ぐために statements-manager を使います。このツールは競プロの問題文の管理の補助を行ってくれるツールで、問題ごとに `problem.toml` という設定ファイルを作り、`ss-manager run` を実行することで

- 設定ファイルに記載されている制約から `constraints.hpp` を自動生成する
- Markdown で記述された問題文を HTML や PDF にコンパイルする
- 設定ファイルに記載されている制約を問題文の指定した箇所に展開する
- 入出力例を問題文の指定した箇所に展開する

といったことを行ってくれます。

## 追加でやること
対象問題ディレクトリ名を `a-plus-b` として説明します。

### 1. `a-plus-b/problem.toml` を作成する
以下のコマンドを実行することで、設定ファイルと問題文のファイルを自動生成できます。
```sh
ss-manager setup a-plus-b
```
制約以外の設定項目として、`params_path` の下に `sample_path = "./rime-out/tests/"` を追記してください。

よくわからなければ、他の問題の `problem.toml` をコピペして、制約だけ書き換えてください。

制約を変更するたびに以下のコマンドを実行して、`constraints.hpp` を更新してください。
```sh
ss-manager run -c a-plus-b
```

### 2. `a-plus-b/statement/en/statement.md`  に問題文を記載 
#### Markdown で書く場合
問題文中に以下のパラメータを埋め込むことができます。

 - `{@constraints.<CONSTRAINT_NAME>}`
   - `{@constraints.MIN_N} \leq N \leq {@constraints.MAX_N}` のように書く
   - `problem.toml` に定義された制約が展開される
 - `{@sample.all}`
   - サンプルに関するファイル群を辞書順に展開します
   - 入力に関する拡張子は `.in`、出力に関する拡張子は `.out`/`.diff` としてください
   - サンプルを格納する場所は `a-plus-b/tests` の中にしてください
     - `rime test` を実行すると、`a-plus-b/tests` の中にある `*.in` ファイルがすべて `rime-out` にコピーされ、想定解法により `*.diff` ファイルが生成される仕組みです

記法は他の問題や公式ドキュメントを参考にしてください。

パラメータに制約やサンプルを埋め込んだものを作成する際には
```sh
ss-manager run a-plus-b -o md 
```
を実行してください。

また、textlintを採用しているため、Markdownで問題文を書く場合は、以下のコマンドを実行してLintをかけることを推奨します。
```sh
textlint a-plus-b/statement/en/statement.md
```

VSCodeの `textlint` 拡張機能を使うことで、プログラムのエラー検知と同じような使用感でLintをかけることもできます。

#### yukicoder 上で HTML を直接編集する場合
yukicoder の問題文を `a-plus-b/statement/a-plus-b.html` にコピー(作成)すれば大丈夫です。

この場合、制約やサンプルを自動で埋め込むことはできません。そのための行う手順 (`ss-manager` 関連) はスキップしてください。

### 3. サンプル入出力の説明を `a-plus-b/tests/en/{サンプルケース名}.md` に記載
同様に、`rime test` でのコピーを考慮して testsに入れています。更新したら `rime clear && rime test` をするか、手動で `./rime-out/` の対応する位置にコピーしてください

こちらも更新するたび `ss-manager run a-plus-b -o md` を実行してください。

### 4. プロジェクトルートで `./run.sh a-plus-b` として実行
Markdown で書いた人向けに シェルスクリプトを用意しました。書いていない方は、最初の3行だけで大丈夫です。
  ```bash
  # run.sh
  rime clean
  ss-manager run -c $1
  rime test $1
  # 以下 2 つのコマンドはMarkdown で問題文を書いた人だけ実行してください
  ss-manager run $1 -o md
  /root/app/yukicoder-md -i $1/ss-out/$1.md -o $1/ss-out/$1.html
  ```
これにより、制約とサンプルが埋め込まれた問題文が `a-plus-b/ss-out/a-plus-b.md` に生成されます。そのMarkdownファイルを、yukicoder-md によってHTMLに変換し、`a-plus-b/ss-out/a-plus-b.html` に生成します。この HTML ファイルを yukicoder に貼り付けてください。


## インストール

```
pip install statements-manager
```

作問用 Docker イメージにはすでにインストールされているので、特に作業を行う必要はありません。

---
以下、書きかけ。

---

## ディレクトリ構成

Rime 単体でのディレクトリ構成は以下のようなものでした。

```
TUATPC
├── PROJECT
├── A/
│   ├── PROBLEM
│   ├── tests/
│   │   ├── TESTSET
│   │   ├── generator.cpp
│   │   └── validator-kobaryo222.cpp
│   ├── AC-kobaryo222/
│   ├── WA-kobaryo222/
│   │    ...
├── B/
│   ├── PROBLEM
│   ├── AC-kobaryo222/
│   │    ...
```

statements-manager を使うためには以下のようにします。

```
TUATPC
├── ++ problemset.toml (ss-manager の問題セット全体についての設定のファイル)
├── PROJECT
├── A/
│   ├── ++ problem.toml (ss-manager の A 問題についての設定のファイル)
│   ├── PROBLEM
│   ├── tests/
│   │   ├── ++ 00_sample_01.in (入力例 1)
│   │   ├── ++ 00_sample_01.out (出力例 1)
│   │   ├── ++ 00_sample_02.in (入力例 2)
│   │   ├── ...
│   │   ├── ++ constraints.hpp (制約が含まれたヘッダーファイル・ss-manager で自動生成される)
│   │   ├── TESTSET
│   │   ├── generator.cpp
│   │   └── validator-kobaryo222.cpp
│   ├── ++ statement/ (問題文用のディレクトリ)
│   │   ├── ++ statement.md (問題文)
│   │   └── ++ figure1.png (問題文中の図等・あれば)
│   ├── AC-kobaryo222/
│   ├── WA-kobaryo222/
│   │    ...
├── B/
│   ├── ++ problem.toml (ss-manager の B 問題についての設定のファイル)
│   ├── PROBLEM
│   ├── tests/
│   ├── ++ statement/
│   ├── AC-kobaryo222/
│   │    ...
```
