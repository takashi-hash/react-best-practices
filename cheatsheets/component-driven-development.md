# コンポーネント駆動開発

[目次](../README.md)

**目的:** UIを状態別に独立開発し、組み合わせて画面を作る。

**配置先:** `src/shared/components, src/features/*/components`

## Best Practices

- 正常・空・失敗・待機・無効状態を先に定義
- 小さい部品から複合UIへ組み立てる
- ページで通信やルーティングと接続

## Anti-patterns

- 全状態を本番APIでしか確認できない
- すべての部品を無理に共通化
- StoryだけでE2Eを代替

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```text
Button → LoginForm → LoginPage
```

## Checklist

- [ ] 正常・空・失敗・待機・無効状態を先に定義
- [ ] 小さい部品から複合UIへ組み立てる
- [ ] ページで通信やルーティングと接続

## 参考資料

- https://storybook.js.org/tutorials/intro-to-storybook/react/en/composite-component/
