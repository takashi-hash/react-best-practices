# Storybook

[目次](../README.md)

**目的:** UIの状態を独立再現しレビュー・操作検証する。

**配置先:** `.storybook, コンポーネントの隣`

## Best Practices

- CSFで状態を定義
- argsで入力を変える
- playで操作を検証
- Providerはdecoratorで供給

## Anti-patterns

- 実APIや本番認証に依存
- 正常状態だけ作る
- Storyに業務ロジックを書く

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```tsx
const meta = { component: Button } satisfies Meta<typeof Button>;
export default meta;
type Story = StoryObj<typeof meta>;
export const Disabled: Story = { args: { disabled: true } };
```

## Checklist

- [ ] CSFで状態を定義
- [ ] argsで入力を変える
- [ ] playで操作を検証
- [ ] Providerはdecoratorで供給

## 参考資料

- https://storybook.js.org/docs/writing-stories
- https://storybook.js.org/docs/writing-tests
