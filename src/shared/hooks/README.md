# 汎用 Hook

**拡張例（この階層は配置ガイドのみ）**

配置先: `src/shared/hooks/` ｜ [全体目次](../../../README.md)

## 何を何のために置くか

以下のファイル名は追加時の例であり、実装済みではない。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `useMediaQuery.ts` | メディア条件の購読 |
| `useDebouncedValue.ts` | 遅延値 |

## 依存ルール

React と shared の純粋関数。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 外部購読には cleanup を設け、Hook を使わない関数は utils に置く。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 機能 API を呼ぶ
- 依存配列警告を無視

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [hooks](../../../cheatsheets/hooks.md)
