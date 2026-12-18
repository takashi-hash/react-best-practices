# 認証のschemas

配置先: `src/features/auth/schemas/` ｜ [全体目次](../../../../README.md)

## 何を何のために置くか

表には今後の拡張例も含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| [sessionSchema.ts](sessionSchema.ts) | セッション応答の検証 |

## 依存ルール

Zod と純粋な共通 schema。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 入力用と応答用を必要に応じ分け、型を推論する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- as で検証を省略
- サーバー検証を省略

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [zod](../../../../cheatsheets/zod.md)

この階層の実装　[sessionSchema.ts](sessionSchema.ts)。
