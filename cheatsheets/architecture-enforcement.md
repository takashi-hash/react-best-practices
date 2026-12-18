# アーキテクチャ自動検証

[目次](../README.md)

**目的:** 依存方向をCIで強制する。

**配置先:** `eslint.config.js, .dependency-cruiser.cjs`

## Best Practices

- shared→featuresを禁止
- 循環依存を禁止
- domainのReact依存を禁止
- 公開API境界を検証

## Anti-patterns

- READMEだけで強制したつもりになる
- 例外を無制限追加
- 型importの扱いを未定義

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```text
// dependency-cruiser rule excerpt
{ name: 'no-shared-to-features', severity: 'error', from: { path: '^src/shared/' }, to: { path: '^src/features/' } }
```

## Checklist

- [ ] shared→featuresを禁止
- [ ] 循環依存を禁止
- [ ] domainのReact依存を禁止
- [ ] 公開API境界を検証

## 参考資料

- https://github.com/sverweij/dependency-cruiser
- https://eslint.org/docs/latest/rules/no-restricted-imports
