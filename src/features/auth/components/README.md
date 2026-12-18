# 認証のcomponents

配置先: `src/features/auth/components/` ｜ [全体目次](../../../../README.md)

## 何を何のために置くか

以下の表は拡張時の配置例を含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `LoginForm.tsx` | 機能固有 UI |
| `LoginForm.test.tsx` | 利用者操作の検証 |

## 依存ルール

shared UI・機能内 hooks/queries/schema。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. props と操作を定義し、通信は Query/Hook 経由にする。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 汎用 UI の重複
- HTTP 詳細を直接記述

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [rendering](../../../../cheatsheets/rendering.md)

この階層の実装　[LoginForm.stories.tsx](LoginForm.stories.tsx)、[LoginForm.test.tsx](LoginForm.test.tsx)、[LoginForm.tsx](LoginForm.tsx)。
