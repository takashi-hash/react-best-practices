# デザイントークン

[目次](../README.md)

**目的:** 色・余白・文字などの設計値を一元化する。

**配置先:** `src/shared/styles/tokens`

## Best Practices

- 基礎値と意味的tokenを分離
- テーマは意味的tokenを切り替える
- CSS変数で利用

## Anti-patterns

- 色コードを各画面に直書き
- token名を画面名に依存
- 色だけで状態を伝える

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```css
:root { --color-blue-600: #2563eb; --color-action: var(--color-blue-600); }
.button { background: var(--color-action); }
```

## Checklist

- [ ] 基礎値と意味的tokenを分離
- [ ] テーマは意味的tokenを切り替える
- [ ] CSS変数で利用

## 参考資料

- https://www.designtokens.org/
- https://developer.mozilla.org/en-US/docs/Web/CSS/Using_CSS_custom_properties
