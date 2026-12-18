# 共通入力

**拡張例（この階層は配置ガイドのみ）**

配置先: `src/shared/components/forms/` ｜ [全体目次](../../../../README.md)

## 何を何のために置くか

以下のファイル名は追加時の例であり、実装済みではない。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `TextField.tsx` | ラベルと入力 |
| `FieldError.tsx` | エラー表示 |

## 依存ルール

shared UI と必要なフォームライブラリ。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. label とエラーを関連付け、フォーム固有 schema は feature に置く。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 全フォームの値を共通 store に保存
- register の二重適用

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [react-hook-form](../../../../cheatsheets/react-hook-form.md)
