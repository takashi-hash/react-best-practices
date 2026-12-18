# ユーザー管理のapi

配置先: `src/features/users/api/` ｜ [全体目次](../../../../README.md)

## 何を何のために置くか

表には今後の拡張例も含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `usersApi.ts` | 機能固有 endpoint と応答検証 |

## 依存ルール

shared/api・機能内 schemas/types。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. HTTP 関数を定義し、unknown の応答を schema で検証する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- React Hook を呼ぶ
- キャッシュを直接管理

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [zod](../../../../cheatsheets/zod.md)

この階層の実装　[usersApi.ts](usersApi.ts)。
