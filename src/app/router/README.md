# ルーター

配置先: `src/app/router/` ｜ [全体目次](../../../README.md)

## 何を何のために置くか

以下の表は拡張時の配置例を含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| [AppRoutes.tsx](AppRoutes.tsx) | ルートツリー生成 |
| `routes/` | 拡張例。ルート数が増えたときに機能別に分割する |
| `guards/` | アクセス時の表示制御 |

## 依存ルール

pages・layouts・features の公開認証 API。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 公開・保護ルートを分け、Outlet とエラー画面を設定する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 画面の業務処理をルーターに置く
- 独自の遷移 state

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 下位階層

- [guards/](guards/README.md) — ページ保護
- [routes/](routes/README.md) — ルート定義

## 関連チートシート

- [react-router](../../../cheatsheets/react-router.md)

この階層の実装　[AppRoutes.tsx](AppRoutes.tsx)。
