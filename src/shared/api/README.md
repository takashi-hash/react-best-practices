# HTTP 基盤

配置先: `src/shared/api/` ｜ [全体目次](../../../README.md)

## 何を何のために置くか

表には今後の拡張例も含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| [generated/directory.ts](generated/directory.ts) | 実装。通信関数と型 |
| `httpClient.ts` | 共通通信 |
| `HttpError.ts` | HTTP エラー型 |

## 依存ルール

外部通信 API と shared 型。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. base URL を注入し、非2xx と AbortSignal を扱う。機能別 endpoint は features に置く。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 全 endpoint を集約
- エラーを握りつぶす

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [error-handling](../../../cheatsheets/error-handling.md)

## API生成

- [generated/](generated/README.md): 契約から生成するコード。手編集しない。
