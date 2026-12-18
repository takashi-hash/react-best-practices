# レンダリング

[目次](../README.md) | 配置: `src/features/*/components`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| render を純粋にする | render 中の通信 |
| 安定したデータ ID を key にする | 配列 index を並べ替え可能な一覧の key にする |
| 状態を不変更新する | props の直接変更 |
| StrictMode で副作用の不備を検出 | 再レンダリングと DOM 更新を同一視 |

**理由:** render は再実行・中断され得る。commit と区別する。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
// NG: items.sort() で props を変更
const sorted = [...items].sort((a, b) => a.name.localeCompare(b.name));
return sorted.map(item => <Row key={item.id} item={item} />);
```

## 編集する人が変わったら、下書きも切り替える

[UsersPage](../src/pages/UsersPage.tsx) には目的の違う二つの key があります。一覧の `key={row.id}` は、絞り込み後も同じ人の行を識別します。フォームの `key={editorKey(editor)}` は、別の人を選んだときにフォームを作り直すためのものです。Aさんの名前を書き換えてBさんを選ぶと、確認中はAさんのキーを保ちます。「編集を続ける」なら下書きが残り、「破棄して切り替える」を選ぶとBさんのキーでフォームが作り直されます。

また、UserForm のコンポーネント定義を UsersPage の関数内に移すと、親のレンダーごとに別のコンポーネント型が生まれ、意図せず入力が消え得ます。現在のようにモジュールのトップレベルで定義します。[React 公式：state の保持とリセット](https://react.dev/learn/preserving-and-resetting-state)

## Checklist

- [ ] render を純粋にする
- [ ] 安定したデータ ID を key にする
- [ ] 状態を不変更新する
- [ ] StrictMode で副作用の不備を検出

## References

- https://react.dev/learn/render-and-commit
