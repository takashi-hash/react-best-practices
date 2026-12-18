# デザインシステム

[目次](../README.md)

**目的:** UIの一貫性と再利用性を保つ。

**配置先:** `src/shared/components, shared/styles/tokens`

## Best Practices

- 意味に基づくvariantを定義
- 状態と操作の契約をStoryで確認
- アクセシビリティを共通部品で担保

## Anti-patterns

- ページごとに同じButtonを再実装
- 業務固有UIを汎用部品へ混入
- 見た目だけを標準化

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```text
<Button variant='primary'>保存</Button>
```

## Checklist

- [ ] 意味に基づくvariantを定義
- [ ] 状態と操作の契約をStoryで確認
- [ ] アクセシビリティを共通部品で担保

## 参考資料

- https://storybook.js.org/docs
