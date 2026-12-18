# 機能実装・統合

[ライフサイクル目次](README.md) | [全体目次](../../README.md)

## 目的

UI・状態・通信・ルーティングを接続する。

## 進め方・Best Practices

1. API 関数と Query を実装する。
2. フォームと Zod の検証を接続する。
3. 必要な Hook と純粋な業務ルールを追加する。
4. Page と Route を登録し認証・認可境界を確認する。

## 成果物と配置例

- src/features/*/{api,queries,components,schemas}/
- src/pages/
- src/app/router/

配置は設計例であり、実装済みファイルを意味しない。

## ログイン機能を題材にした例

LoginForm → mutation → auth API → セッション再取得 → 保護ページ。サーバーが認可を強制する。

## 完了条件

- [ ] API 関数と Query を実装することを確認した。
- [ ] フォームと Zod の検証を接続することを確認した。
- [ ] 必要な Hook と純粋な業務ルールを追加することを確認した。
- [ ] Page と Route を登録し認証・認可境界を確認することを確認した。

## Anti-patterns

- Query データを store に複製
- 不要な Hook ラッパー
- ページガードだけで認可

## 技術別チートシート

- [tanstack-query](../tanstack-query.md)
- [react-hook-form](../react-hook-form.md)
- [zod](../zod.md)
- [hooks](../hooks.md)
- [react-router](../react-router.md)
- [authentication](../authentication.md)
- [error-handling](../error-handling.md)
- [security](../security.md)
