# ルート定義

**拡張例（この階層は配置ガイドのみ）**

配置先: `src/app/router/routes/` ｜ [全体目次](../../../../README.md)

## 何を何のために置くか

以下のファイル名は追加時の例であり、実装済みではない。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `publicRoutes.tsx` | 公開画面 |
| `protectedRoutes.tsx` | 保護画面 |

## 依存ルール

pages・layouts・guards。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. パスと対応ページを登録し、ネストとエラー境界を確認する。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- ページ内にルート定義を散在
- 同一データの loader と Query の二重取得

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [react-router](../../../../cheatsheets/react-router.md)
