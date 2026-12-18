# 汎用 UI

**拡張例（この階層は配置ガイドのみ）**

配置先: `src/shared/components/ui/` ｜ [全体目次](../../../../README.md)

## 何を何のために置くか

以下のファイル名は追加時の例であり、実装済みではない。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `Button.tsx` | 操作 |
| `Dialog.tsx` | モーダル表示 |

## 依存ルール

shared の型・スタイル。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. ネイティブ要素を優先し、props とアクセシビリティを定義する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- div でボタンを再実装
- 業務ルールを内蔵

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [accessibility](../../../../cheatsheets/accessibility.md)
