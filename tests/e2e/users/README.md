# users E2E

配置先: `tests/e2e/users/` ｜ [全体目次](../../../README.md)

## 何を何のために置くか

以下の表は拡張時の配置例を含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| [directory.spec.ts](directory.spec.ts) | 認証・検索・追加・編集・ログアウトと保存失敗後の再送（2件） |
| [editor-switch.spec.ts](editor-switch.spec.ts) | 編集の継続・破棄と初期値への復帰・新規下書きの保護（2件） |

## 依存ルール

Playwright fixtures とテスト環境。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 独立した初期データを用意し、画面操作と結果を assertion で確認する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 固定待機
- モックだけで実バックエンドの安全性を保証

## テスト

テストの独立性と失敗時の診断を確認する。

## 関連チートシート

- [playwright](../../../cheatsheets/playwright.md)

`npm run build` の後に `npm run e2e` を実行し、4 passed を確認します。
