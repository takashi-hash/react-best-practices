# ログイン付きユーザー管理SPA

## 提案と受け入れ条件

既存の[工程別チートシート](../cheatsheets/development-lifecycle/README.md)を、一つのユーザー管理画面でたどる。未認証で `/users` を開くとログイン画面へ移る。ログインすると名前とメールで一覧を検索でき、追加・編集結果が同じタブの再読み込み後にも残る。ログアウトすると画面とAPIの両方でアクセスが制限される。

## 工程とコードの読み順

|工程|実装と役割|
|---|---|
|契約|[OpenAPI](../contracts/openapi.json) がセッション取得・開始・終了と一覧・追加・編集を定義する。契約変更後は `npm run generate` で [fetchクライアント](../src/shared/api/generated/directory.ts) を再生成する。|
|モック|[MSW](../src/app/mocks/browser.ts) が同一オリジンのAPI通信を処理し、タブの sessionStorage にデモセッションと名簿を保存する。デモビルドにも同梱する。実サービスの認証にはサーバー側の認可とセッション管理が必要。|
|起動・ルート|[エントリー](../src/main.tsx) がMSWを起動してセッションを復元し、[AppProviders](../src/app/providers/AppProviders.tsx) でQueryとRouterを接続する。[ルート](../src/app/router/AppRoutes.tsx) が公開ページを定義し、保護ページの認証判定を [RequireAuth](../src/app/router/guards/RequireAuth.tsx) に委ねる。|
|画面・状態|[認証](../src/features/auth/hooks/useSession.ts) はAPI成功後のログイン状態をZustandで共有する。[一覧ページ](../src/pages/UsersPage.tsx) は[公開入口](../src/features/users/index.ts)から[取得](../src/features/users/queries/usersQueries.ts)・[更新](../src/features/users/queries/usersMutations.ts)を利用し、検索語を useState、編集中と切り替え待ちの相手を useReducer で管理する。[editorReducer.ts](../src/features/users/editorReducer.ts) は下書きがあるときに選択を保留する。入力そのものはフォームに残す。|
|フォーム・UI|[ログインフォーム](../src/features/auth/components/LoginForm.tsx) と[ユーザーフォーム](../src/features/users/components/UserForm.tsx) はRHFとZodで送信前に入力を検証する。ログインフォームの通常・失敗状態は隣のStoryで確認できる。|
|品質・リリース|[CI](../.github/workflows/quality.yml) は固定依存のインストール、契約再生成差分、静的検査、テスト、両ビルド、ブラウザ検証を行う。|
|観測|[reportWebVitals](../src/shared/observability/reportWebVitals.ts) でCLS・INP・LCPを購読する。ブラウザのコンソールでデバッグレベルを有効にして確認する。ビルド済みSPAで3指標のデバッグ出力を確認した。|

[認証API](../src/features/auth/api/authApi.ts) と[ユーザーAPI](../src/features/users/api/usersApi.ts) は生成クライアントのHTTPステータスと成功応答の形を検証する。ページ・ルーター・レイアウトは各featureの index.ts を通して利用する。

## 依存バージョンの判断（2026-12-11）

Node.js 26.8.1 / npm 11.19.0 で npm の安定版タグと peer dependencies を照合した。直接依存は [package.json](../package.json) に完全一致で、推移依存は [package-lock.json](../package-lock.json) に固定した。`npm outdated --json` で最新との差が出たのは TypeScript。最新の7.0.2に対し、typescript-eslint 8.75.0 の対応範囲が `>=4.8.4 <6.1.0` のため6.0.3を採用した。

## ローカル検証記録

|コマンド|確認結果|
|---|---|
|`npm ci`、`npm run generate`|固定依存をインストールしOrvalでクライアントを生成。|
|`npm run check`|型検査、ESLint、階層間依存・循環の検査、Knipを通過。|
|`npm test`|4件成功。RTLで不正入力の送信を、APIテストで不正なセッション・一覧・保存応答の受け入れを防ぐことを確認。|
|`npm run build`、`npm run build-storybook`|アプリとStorybookの静的ビルドが成功。両方で500 kBを超えるチャンクの警告あり。|
|`npx playwright install chromium`、`npm run e2e`|ビルドしたSPAを自動起動。保護ページ直アクセス、未認証APIの401、認証失敗・成功、検索、追加、編集、再読み込み、ログアウトと保存失敗後の再送信を確認。[編集の切り替え](../tests/e2e/users/editor-switch.spec.ts) で継続・破棄・元の値に戻す操作と新規作成中の切り替えも確認。計4件。|
|VRT・axe（E2E内）|macOSのログイン画面で基準画像を作成し、再実行で比較に成功。ログイン画面と初期一覧のaxe自動検査で違反0件。|

ローカル環境はmacOS 27.2.1。画像比較はOSとフォントに依存するため、CIにもmacOSを指定した。他ブラウザ、手動の支援技術検査、実バックエンド、本番トラフィックでの性能評価は今回の検証範囲外。

## ビルド済みSPAでのCLS・INP検証（2026-12-11）

対象はコミット `44add1f`。macOS 27.2.1、Playwright 1.66.0 のヘッドレスChromium 160.0.8195.19、表示領域960 × 720で実行した。各回で新しいブラウザコンテキストを開き、ログインからフォーム操作までを同じページで行った。

| 試行 | CLS（単位なし） | INP（ms） |
| --- | ---: | ---: |
| 1 | 0.000041630120924961416 | 8 |
| 2 | 0.000041630120924961416 | 16 |
| 3 | 0.000041630120924961416 | 16 |

### 再現手順

1. リポジトリ直下で `npm ci`、`npm run build`、`npm run preview -- --host 127.0.0.1 --port 38168 --strictPort` を順に実行する。
2. 新しいブラウザコンテキストで `http://127.0.0.1:38168/login` を開く。手動確認では開発者ツールのConsoleでVerbose（デバッグ出力）とPreserve log（ログを保持）を有効にする。
3. ログイン見出しの表示後に約600 ms待つ。メールに `demo@example.com`、パスワードに `demo1234` をキー入力し、「ログイン」をクリックする。
4. 一覧に「山田 花子」が表示されたら「ユーザー追加」をクリックする。名前欄に `Test` をキー入力して「キャンセル」をクリックする。
5. 約1.5秒待ってページを再読み込みする。直前のページが非表示になるときに、[SPAの計測処理](../src/shared/observability/reportWebVitals.ts) が出力した `CLS` と `INP` を読む。

### 再読み込み時のログの採取方法

この環境ではPlaywrightのコンソールイベントだけではページ離脱時の出力を取りこぼしたため、自動検証ではページを開く前に次のフックを登録した。元の `console.debug` を呼び、そこに渡された指標名と数値だけを同じタブの sessionStorage にも控える。アプリの計測コードや画面のレイアウトには変更を加えていない。

```js
await page.addInitScript(() => {
  const debug = console.debug.bind(console);
  console.debug = (name, value, ...rest) => {
    debug(name, value, ...rest);
    if (["CLS", "INP", "LCP"].includes(name) && Number.isFinite(value)) {
      const records = JSON.parse(sessionStorage.getItem("metricLog") ?? "{}");
      records[name] = value;
      sessionStorage.setItem("metricLog", JSON.stringify(records));
    }
  };
});
```

再読み込み後に約1秒待ち、`JSON.parse(sessionStorage.getItem("metricLog"))` のCLS・INPが両方とも有限の数値であることを確認した。表はこの操作シナリオの観測値であり、実ユーザーの端末や本番トラフィックでの分布は未計測。

## 教材から再現した完成版との照合（2026年12月12日）

統合HTMLの本編56ページ（41テーマを含む）と名簿分冊12ページを、Chromiumでそれぞれ別の空フォルダから通した。工程5の実装で下書きが消える操作を再現し、工程6で4ファイルの更新と1ファイルの追加後に、継続・破棄・初期値への復帰・検索語の保持を確認した。

両方で依存の導入、API生成、静的検査、Vitest 4件、SPAとStorybookのビルド、Playwright 4件、配布用ビルドの3指標の出力を確認。ビルド時には500 kBを超えるチャンクの警告が出た。演習用のpush先にはローカルの一時リポジトリを使い、GitHub Actionsは教材を管理するリポジトリへのpushで確認する。

比較対象はGit管理下のファイルからMarkdownと docs、scripts、cheatsheets 配下を除いた46件。両方の完成版でパスの集合と各ファイルのバイト列が一致した。生成されたAPI・MSWワーカー・ロックファイル・画像比較用のPNG・CI設定を含む。統合版では全78ページの幅320・390・940・1280pxで、ページ全体に横スクロールが生じないことも確認した。
