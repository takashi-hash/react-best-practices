# Provider

配置先: `src/app/providers/` ｜ [全体目次](../../../README.md)

## 何を何のために置くか

最小SPAで使用する実装と、規模に応じた拡張例を示す。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| [AppProviders.tsx](AppProviders.tsx) | QueryClient をマウント時に生成し、QueryClientProvider と BrowserRouter を合成 |
| `queryClient.ts` | 拡張例。キャッシュ設定を別ファイルで共有する場合 |

## 依存ルール

shared と外部ライブラリ。必要なら機能の公開 Provider。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. QueryClient を安定した寿命で生成し、Provider の順序を明示する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- render ごとに QueryClient を生成
- 不要な Context を増やす

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [tanstack-query](../../../cheatsheets/tanstack-query.md)
