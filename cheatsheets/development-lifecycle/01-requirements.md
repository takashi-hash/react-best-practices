# 仕様・受け入れ条件

[ライフサイクル目次](README.md) | [全体目次](../../README.md)

## 目的

利用者の目的と完了条件を合意する。

## 進め方・Best Practices

1. 利用者・操作・権限・異常系を列挙する。
2. Given/When/Then で観測可能な結果を定義する。
3. 性能・アクセシビリティ・セキュリティの条件を決める。

## 成果物と配置例

- Issue または仕様書（例: docs/specs/login.md）
- 受け入れ条件とテスト観点

配置は設計例であり、実装済みファイルを意味しない。

## ログイン機能を題材にした例

未認証で /users にアクセスするとログインへ遷移する。通信失敗時は再試行を表示する。

## 完了条件

- [ ] 利用者・操作・権限・異常系を列挙することを確認した。
- [ ] Given/When/Then で観測可能な結果を定義することを確認した。
- [ ] 性能・アクセシビリティ・セキュリティの条件を決めることを確認した。

## Anti-patterns

- 正常系だけで着手する
- 実装の CSS セレクタを仕様にする

## 技術別チートシート

- [behavior-driven-development](../behavior-driven-development.md)
- [security](../security.md)
- [accessibility](../accessibility.md)
