# Docker の使い方

詳しい人、追記してくれ！

## Docker のインストール

以下を参考に頑張ってインストールしてください。
- https://www.google.com/search?client=firefox-b-d&q=Docker+%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB
- Docker Desktop を入れるのが手っ取り早そう？(要出典)

## Docker イメージの作成

クローンしたこのリポジトリで以下のコマンドを実行してください。

```
docker compose up -d
```

これでイメージが作成され、コンテナが起動します。
この状態で VSCode の左下をクリックして、Docker コンテナを VSCode で開いてください。

![Docker](./screenshot/docker.png)

これで VSCode 上でいい感じに作業できます。
以降は VSCode のスタートページから起動すればいい感じに起動できると思います。

## Docker Image について
docker compose は `ghcr.io/nafmo2/sakumon-image:latest` を利用しています。
Dockerfile は [Nafmo2/sakumon-image](https://github.com/Nafmo2/sakumon-image/) から確認できます。