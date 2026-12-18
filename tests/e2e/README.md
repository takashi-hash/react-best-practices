# E2E

配置先: `tests/e2e/` ｜ [全体目次](../../README.md)

## 何を何のために置くか

表には今後の拡張例も含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| [users/directory.spec.ts](users/directory.spec.ts) | 認証・ユーザー管理・VRT・axe |
| `auth/login.spec.ts` | ログイン |
| `navigation/routes.spec.ts` | 遷移 |
| `forms/validation.spec.ts` | 入力検証 |

## 依存ルール

Playwright とテスト用データ。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. 独立したブラウザ context と web-first assertion を使う。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- 固定 sleep
- 実行順序依存

## テスト

テストの独立性と失敗時の診断を確認する。

## 下位階層

- [auth/](auth/README.md) — auth E2E
- [navigation/](navigation/README.md) — navigation E2E
- [forms/](forms/README.md) — forms E2E
- [users/](users/README.md) — users E2E

## 関連チートシート

- [playwright](../../cheatsheets/playwright.md)
