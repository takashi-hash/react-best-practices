# 通信モック

**拡張例（この階層は配置ガイドのみ）**

配置先: `tests/mocks/` ｜ [全体目次](../../README.md)

## 何を何のために置くか

以下の表は拡張時の配置例を含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `handlers.ts` | MSW endpoint 定義 |
| `server.ts` | Node 用 setupServer |

## 依存ルール

MSW とテスト fixture。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 未処理リクエストを検出し、テスト後に handler をリセットする。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 全通信を成功固定
- 実 API 認可の検証と混同

## テスト

テストの独立性と失敗時の診断を確認する。

## 関連チートシート

- [testing](../../cheatsheets/testing.md)

起動時に使うデモ用MSWは [src/app/mocks/browser.ts](../../src/app/mocks/browser.ts) に配置する。
