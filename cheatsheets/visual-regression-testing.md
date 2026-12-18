# ビジュアルリグレッション

[目次](../README.md)

**目的:** 意図しない表示差分を検出する。

**配置先:** `tests/visual, Storybook`

## Best Practices

- ブラウザ・フォント・OSを固定
- 動的データを安定化
- 基準画像の更新をレビュー
- 操作テストと併用

## Anti-patterns

- 差分を無条件承認
- 固定sleepで安定化
- 全画面を無計画に撮影

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```text
await expect(page).toHaveScreenshot('login.png', { animations: 'disabled' });
```

## Checklist

- [ ] ブラウザ・フォント・OSを固定
- [ ] 動的データを安定化
- [ ] 基準画像の更新をレビュー
- [ ] 操作テストと併用

## 参考資料

- https://playwright.dev/docs/test-snapshots
- https://storybook.js.org/docs/writing-tests/visual-testing
