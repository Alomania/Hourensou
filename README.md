# Hourensou 開発ガイド

チーム開発向けに、開発環境の構築手順と Django 開発サーバーの起動方法をまとめています。

## 1. 前提条件

1. **Docker** と **Docker Compose**（v2 以降）をインストールしてください。
   - Windows / macOS: [Docker Desktop](https://www.docker.com/products/docker-desktop/)
   - Linux: ディストリビューションごとの公式ガイド（例: [Ubuntu 向け手順](https://docs.docker.com/engine/install/ubuntu/)）を参照し、インストール後に `sudo usermod -aG docker <your-user>` で Docker グループにユーザーを追加します。
2. **Visual Studio Code** と **Dev Containers 拡張機能**（旧 Remote - Containers）をインストールすると、devcontainer 設定をそのまま利用できます。
3. Git が利用可能なこと。

## 2. リポジトリの取得

```bash
git clone https://github.com/Alomania/Hourensou.git
cd Hourensou
```

## 3. Dev Container の起動

1. VS Code でリポジトリを開きます。
2. コマンドパレット（`Ctrl+Shift+P` / `Cmd+Shift+P`）で **"Dev Containers: Reopen in Container"** を実行します。
3. Dev Container が構築されると、開発用 Python 環境と MySQL コンテナが自動で立ち上がります。

> Dev Container 作成時に `pip install -r requirements.txt` と MySQL 用ライブラリのインストールが自動で走ります。

## 4. 初回セットアップ

コンテナ内ターミナルで以下を実行し、マイグレーションを適用します。

```bash
python manage.py migrate
```

必要に応じて管理ユーザーを作成します。

```bash
python manage.py createsuperuser
```

> MySQL 接続情報は `.devcontainer/compose.yml` に定義されており、既定値は `hourensou_dev / hourensou / hourensou`（ユーザー名 / パスワード / DB 名）です。必要に応じて `MYSQL_*` 環境変数を上書きしてください。

## 5. 開発サーバーの起動

コンテナ内で次のコマンドを実行します。

```bash
python manage.py runserver 0.0.0.0:8000
```

ローカルブラウザから [http://localhost:8000](http://localhost:8000) にアクセスし、アプリケーションの動作を確認してください。

## 6. よく使う Docker コマンド

- Dev Container を停止する: VS Code のコマンドパレットで **Dev Containers: Reopen Folder Locally** を選択します。
- MySQL コンテナのみを再起動したい場合:

  ```bash
  docker compose -f .devcontainer/compose.yml restart db
  ```

## 7. トラブルシューティング

- Docker が起動していない場合、コンテナの起動に失敗します。Docker Desktop または Docker サービスを開始してください。
- MySQL コンテナがヘルスチェックで止まる場合は、`docker compose -f .devcontainer/compose.yml logs db` でログを確認し、不要な既存ボリュームがあれば削除してください。

## 8. MySQL 接続テスト

アプリケーションから MySQL に接続できるか確認したい場合は、以下の管理コマンドを実行してください。

```bash
python manage.py test_mysql_connection
```

`settings.DATABASES` に複数のエイリアスを定義している場合は、`--alias` オプションで対象を指定できます。

```bash
python manage.py test_mysql_connection --alias reporting
```

接続に成功するとサーバーバージョンを含むメッセージが表示され、失敗した場合は原因が表示されます。
