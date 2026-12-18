# テスト・品質検証

[ライフサイクル目次](README.md) | [全体目次](../../README.md)

## 目的

仕様・設計・表示の退行を検出する。

## 進め方・Best Practices

1. 型・Lint・依存制約・未使用コードを検査する。
2. 単体・コンポーネント・結合を検証する。
3. 重要な操作を Playwright で検証する。
4. VRT・axe と手動確認を実施する。
5. 実 API 契約と認可を別途検証する。

## 成果物と配置例

- 対象の隣の .test.ts(x)
- tests/integration/
- tests/e2e/
- tests/visual/
- tests/contract/

配置は設計例であり、実装済みファイルを意味しない。

## ログイン機能を題材にした例

未認証遷移、ログイン、権限不足、API 失敗、狭幅表示をそれぞれ適切な粒度で検証する。

## 完了条件

- [ ] 型・Lint・依存制約・未使用コードを検査することを確認した。
- [ ] 単体・コンポーネント・結合を検証することを確認した。
- [ ] 重要な操作を Playwright で検証することを確認した。
- [ ] VRT・axe と手動確認を実施することを確認した。
- [ ] 実 API 契約と認可を別途検証することを確認した。

## Anti-patterns

- 固定 sleep
- 画像差分の無条件承認
- カバレッジだけを品質指標にする

## 技術別チートシート

- [testing](../testing.md)
- [playwright](../playwright.md)
- [visual-regression-testing](../visual-regression-testing.md)
- [contract-testing](../contract-testing.md)
- [architecture-enforcement](../architecture-enforcement.md)
- [dead-code-detection](../dead-code-detection.md)
- [accessibility](../accessibility.md)
- [test-driven-development](../test-driven-development.md)
- [performance](../performance.md)
