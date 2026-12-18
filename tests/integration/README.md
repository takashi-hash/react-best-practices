# 結合テスト

**拡張例（この階層は配置ガイドのみ）**

配置先: `tests/integration/` ｜ [全体目次](../../README.md)

## 何を何のために置くか

以下のファイル名は追加時の例であり、実装済みではない。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `login.integration.test.tsx` | フォームと通信連携 |
| `users.integration.test.tsx` | 一覧取得とエラー |

## 依存ルール

Testing Library・MSW・製品公開 API。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 成功・失敗・待機をユーザー操作から検証する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 内部 state を直接検証
- 全依存をモック

## テスト

テストの独立性と失敗時の診断を確認する。

## 関連チートシート

- [testing](../../cheatsheets/testing.md)
