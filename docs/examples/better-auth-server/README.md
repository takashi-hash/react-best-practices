# Better Authで名簿APIを保護する

名簿SPAのMSW演習に対応する、独立したローカルAPIサーバーです。Better Authがメールアドレス・パスワードによる登録、ログイン、Cookieセッションを担当します。名簿APIはリクエストごとにセッションを確認し、ログイン済みの利用者にサンプルの名簿を返します。

## 試し方

Node.js 26.8.1以降とcurlを使用します。このディレクトリで起動します。

```sh
npm ci
npm start
```

別のターミナルで同じディレクトリに移動し、次を実行します。

```sh
sh demo.sh
```

最初の名簿取得は401、ログイン後は200になります。最後にログアウト前のCookieを再送し、サーバーが401を返すところまで確認します。スクリプトは毎回新しいテストユーザーを作り、Cookieを一時ディレクトリに保存して終了時に削除します。

サーバーは127.0.0.1:4317で待ち受けます。停止はCtrl+Cです。ユーザーとセッションはメモリ上のSQLiteに保存されるため、停止時に消えます。既存のReact画面はMSWを使い、この演習はcurlから実行します。

[Better Authのセッション管理](https://better-auth.com/docs/basic-usage) · [SQLiteの設定](https://better-auth.com/docs/adapters/sqlite)
