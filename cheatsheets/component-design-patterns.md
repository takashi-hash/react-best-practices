# コンポーネント設計パターン

[目次](../README.md)

**目的:** Compositionで責務を分離する。

**配置先:** `src/shared/components, features/*/components`

## Best Practices

- childrenやslot相当のpropsを活用
- 制御・非制御の契約を明示
- 状態は必要な共通祖先へ
- アクセシブルなネイティブ要素を優先

## Anti-patterns

- boolean propsの無制限増加
- propsをstateに無条件コピー
- 巨大な万能コンポーネント

## 追加手順

1. 適用対象と目的を決める。
2. 上記配置先に必要なファイルを追加し、既存の責務と重複しないことを確認する。
3. 以下の例を参考に設定・実装し、失敗ケースを含めて検証する。
4. 必要な品質ゲートをCIに追加する。

## 最小例

設定・import等を省略した説明用の抜粋。実行検証は未実施。

```tsx
function Panel({ children }: { children: React.ReactNode }) {
  return <section>{children}</section>;
}
```

## 名簿の編集フォームを分ける境界

[UserForm](../src/features/users/components/UserForm.tsx) は入力・検証を担当し、送信した値を onSave で親へ渡します。[UsersPage](../src/pages/UsersPage.tsx) は編集対象を選び、保存後にフォームを閉じます。新しい画面を作るときも、まず表示見本から部品を分け、次に「どの操作で何が変わるか」を洗い出すと、どの親が状態を持つか判断できます。[React 公式：Thinking in React](https://react.dev/learn/thinking-in-react)

**DOM を操作する場合。** たとえば保存をキャンセルした後、起点の編集ボタンへフォーカスを戻す仕様を追加するなら、ボタンの DOM を ref に保持して focus() を呼べます。検索語のように変更を表示へ反映したい値には state を使います。ref.current の変更だけでは再レンダーされません。[React 公式：ref で値を参照する](https://react.dev/learn/referencing-values-with-refs)

## Checklist

- [ ] childrenやslot相当のpropsを活用
- [ ] 制御・非制御の契約を明示
- [ ] 状態は必要な共通祖先へ
- [ ] アクセシブルなネイティブ要素を優先

## 参考資料

- https://react.dev/learn/passing-props-to-a-component
- https://react.dev/learn/sharing-state-between-components
