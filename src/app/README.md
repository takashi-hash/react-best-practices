# アプリ基盤

配置先: `src/app/` ｜ [全体目次](../../README.md)

## 何を何のために置くか

表には今後の拡張例も含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| [../main.tsx](../main.tsx) | React の起動 |
| [mocks/browser.ts](mocks/browser.ts) | デモAPIの初期化 |
| `providers/` | 依存の初期化 |
| `router/` | 画面遷移 |
| `config/` | 環境設定 |

## 依存ルール

pages・layouts・features・shared を組み立てる。逆方向は禁止。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 起動時に必要な設定だけ追加し、機能固有処理は features に移す。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- ログインフォームの実装
- 業務判定を App に集中

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 下位階層

- [providers/](providers/README.md) — Provider
- [router/](router/README.md) — ルーター
- [config/](config/README.md) — 環境設定

## 関連チートシート

- [architecture](../../cheatsheets/architecture.md)

## 起動と組み立ての境界

[src/main.tsx](../main.tsx) でMSWの起動とセッション復元を待ち、計測を開始してから [AppProviders](providers/AppProviders.tsx) と [AppRoutes](router/AppRoutes.tsx) を描画する。
