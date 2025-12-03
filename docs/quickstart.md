# Quickstart
作問者がやることをまとめます。

指定がなければプロジェクトルート直下でのコマンド実行になります。

## 1. GitHub のリポジトリをクローンする
```sh
# このテンプレートリポジトリから新しいリポジトリを作成後、クローンしてください
git clone git@github.com:<YOUR_ORG>/<YOUR_REPO>.git
```
## 2. GitHub のブランチを切る
問題名 (例：a-plus-b) のブランチがない場合は、(GitHub/git branch コマンド)でブランチを作成します。

terminal でやる場合は以下のようにします。作成後branchの移動もしています
```sh
git branch a-plus-b
git checkout a-plus-b
```

## 3. rime の設定
詳しくは[こちら](rime.md)を参照してください。

```sh
rime add . problem a-plus-b
rime add a-plus-b solution cpp-AC
rime add a-plus-b solution python-AC # あとでもOK
rime add a-plus-b solution cpp-TLE   # あとでもOK
rime add a-plus-b testset tests
```

## 4. ss-manager の設定
```sh
ss-manager setup a-plus-b
```
1. `problem.toml` の `params_path` の下に `sample_path = "./rime-out/tests/"` を追記
   - すでにある問題を参考にしてください

## 5. テストケースを作成
[rime.md](rime.md) に従って、 generator, validator, テストケースを作成してください。
制約は `problem.toml` の `constraints` の下に書いてください。

```sh
rime clean
ss-manager run -c a-plus-b
rime test
```
を実行することで、テストケースを生成、制約や形式を満たしているか検証、想定解がACしているかなどを自動で確認できます。

## 6. 問題文を作成
 - markdown で書く
   -  `a-plus-b/statement/en/statement.md` を編集
   -  制約は `problem.toml` の `constraints` の下に 制約を書く (Pythonの変数の形式で)
   -  サンプルの説明は `tests/en/{サンプルケース名}.md` に書く
   -  詳しくは[こちら](statements-manager.md)を参照
-  html で書く
   -  `a-plus-b/statement` に `a-plus-b.html` を作成
   -  yukicoder に貼り付ける不完全なHTMLをココに貼り付ける


## 7. 通しで確認する
```sh
rime clean
ss-manager run -c a-plus-b
rime test a-plus-b
# 以下2つはmarkdown で問題文を書いた人だけ実行してください
ss-manager run a-plus-b -o md 
/root/app/yukicoder-md -i a-plus-b/ss-out/a-plus-b.md -o a-plus-b/ss-out/a-plus-b.html 
```

問題なければOKです。push して GitHub Actions が通るか確認してください。