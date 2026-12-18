# Hooks / Custom Hooks

[目次](../README.md) | 配置: `src/features/*/hooks, shared/hooks`

## Best Practices / Anti-patterns

| 推奨 | 非推奨 |
| --- | --- |
| 通常の Hook はトップレベルで呼ぶ | 条件付き useState |
| Effect は外部との同期に使い、購読やタイマーは cleanup で解除 | 依存配列の警告を無効化 |
| イベント処理はイベントハンドラへ | 派生値を Effect で state にコピー |
| 純粋な計算は通常の関数にし、使う場所の近くに置く | 巨大な万能 Hook |

**理由:** 同期のライフサイクルを明示する。React の use API は条件・ループで呼べる例外だが try/catch 内では不可。

## Code Examples

以下は要点を示す抜粋。必要な import、周辺実装、設定は省略している。

```tsx
// NG: useEffect(() => setFullName(first + last), [first, last]);
const fullName = `${first} ${last}`;
useEffect(() => {
  const connection = connect(roomId);
  return () => connection.disconnect();
}, [roomId]);
```

## カスタム Hook で何を共有できるか

自作 Hook の中に書いた useState は、呼び出したコンポーネントごとに独立します。たとえば名簿の検索欄と一覧を別部品に切り出すとき、両方で同じ検索 Hook を呼んでも入力は連動しません。現在の [UsersPage](../src/pages/UsersPage.tsx) のように検索語の所有者を一つにして、値と変更用コールバックを渡します。このアプリの [useSession](../src/features/auth/hooks/useSession.ts) で認証状態を共有できるのは、モジュールで一度作った Zustand ストアを購読しているためです。[React 公式：カスタム Hook](https://react.dev/learn/reusing-logic-with-custom-hooks)

## Checklist

- [ ] 通常の Hook はトップレベルで呼ぶ
- [ ] Effect は外部との同期に使い、購読やタイマーは cleanup で解除
- [ ] イベント処理はイベントハンドラへ
- [ ] 純粋な計算は通常の関数にし、使う場所の近くに置く

## References

- https://react.dev/reference/rules
- https://react.dev/learn/you-might-not-need-an-effect
