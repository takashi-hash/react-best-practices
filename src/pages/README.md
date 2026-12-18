# ページ

配置先: `src/pages/` ｜ [全体目次](../../README.md)

## 何を何のために置くか

以下の表は拡張時の配置例を含む。

| ファイル・フォルダ | 用途・存在理由 |
| --- | --- |
| `LoginPage.tsx` | ログイン画面の構成 |
| `UsersPage.tsx` | 一覧画面の構成 |

## 依存ルール

features の公開 API と shared。

## 追加方法 / Best Practices

1. 上の配置例に照らし、責務がこの階層に属するか確認する。
2. ルート単位で機能を組み合わせ、[AppRoutes.tsx](../app/router/AppRoutes.tsx) に登録する。保護ページは RequireAuth の内側に置く。
3. 公開契約と呼び出し元を確認し、必要なテストを追加する。

## Anti-patterns

- HTTP 詳細を直接記述
- 汎用 Button をページに定義

## テスト

純粋関数は対象の隣の .test.ts、UI は .test.tsx。機能横断は tests/integration、重要な画面操作は tests/e2e で検証する。設定のみの場合は起動・CI で確認する。

## 関連チートシート

- [react-router](../../cheatsheets/react-router.md)

## 配置判断

Page はルートの入口として URL パラメータや機能を組み合わせる。画面専用の小さな部品はページの近くに置いてよい。独立した業務機能は features、複数ルートの枠は layouts、汎用 UI は shared。ページ追加時は URL、公開/保護区分、エラー表示、直リンクを確認する。

この階層の実装　[LoginPage.tsx](LoginPage.tsx)、[UsersPage.tsx](UsersPage.tsx)。
