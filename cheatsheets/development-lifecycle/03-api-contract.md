# API契約・モック

[ライフサイクル目次](README.md) | [全体目次](../../README.md)

## 目的

バックエンドとフロントエンドの契約を揃え並行開発を可能にする。

## 進め方・Best Practices

1. OpenAPI で入力・応答・エラー・認証を合意する。
2. 必要に応じ Orval 等で型・クライアント・モックを生成する。
3. MSW で成功・失敗・遅延を再現する。
4. 実行時検証と提供側契約検証を設計する。

## 成果物と配置例

- contracts/openapi.yaml
- orval.config.ts（任意）
- src/shared/api/generated/
- tests/mocks/handlers.ts

配置は設計例であり、実装済みファイルを意味しない。

## ログイン機能を題材にした例

GET /users の契約から型を生成し、401・403・500 のモックを用意する。

## 完了条件

- [ ] OpenAPI で入力・応答・エラー・認証を合意することを確認した。
- [ ] 必要に応じ Orval 等で型・クライアント・モックを生成することを確認した。
- [ ] MSW で成功・失敗・遅延を再現することを確認した。
- [ ] 実行時検証と提供側契約検証を設計することを確認した。

## Anti-patterns

- 生成コードを手編集
- 型だけで JSON を信用
- モック成功を実 API の証明にする

## 技術別チートシート

- [api-contract-first](../api-contract-first.md)
- [api-code-generation](../api-code-generation.md)
- [mock-driven-development](../mock-driven-development.md)
- [contract-testing](../contract-testing.md)
- [zod](../zod.md)
