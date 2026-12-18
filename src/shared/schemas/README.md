# 共通スキーマ

**拡張例（この階層は配置ガイドのみ）**

配置先: `src/shared/schemas/` ｜ [全体目次](../../../README.md)

## 何を何のために置くか

以下のファイル名は追加時の例であり、実装済みではない。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `paginationSchema.ts` | 共通ページ情報 |
| `errorResponseSchema.ts` | 共通エラー契約 |

## 依存ルール

Zod と shared。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 複数機能で同じ契約を使う場合だけ抽出する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 機能固有 schema を集約
- 型アサーションで検証を代替

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [zod](../../../cheatsheets/zod.md)
